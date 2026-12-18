/* CUDA adaptation of Astropy's fast BLS phase binning and box scoring.

Copyright (c) 2011-2026, Astropy Developers

All rights reserved.

Redistribution and use in source and binary forms, with or without modification,
are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this
  list of conditions and the following disclaimer.
* Redistributions in binary form must reproduce the above copyright notice, this
  list of conditions and the following disclaimer in the documentation and/or
  other materials provided with the distribution.
* Neither the name of the Astropy Team nor the names of its contributors may be
  used to endorse or promote products derived from this software without
  specific prior written permission.

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS" AND
ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED
WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE
DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE FOR
ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES
(INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES;
LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON
ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT
(INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS
SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
*/
// FP64 box least squares on Astropy's phase grid. Each 32-thread warp owns one trial period
// with zero inter-warp barriers. Ordered intra-warp bin updates, coalesced register-shuffle
// prefix sums and deterministic tie keys preserve Astropy's exact FP64 summation and tie order.
#include <cuda_runtime.h>
#include <cfloat>
#include <algorithm>
#include <climits>
#include <cmath>

struct Fit {
    double power, duration, epoch, depth;
};

template<bool LIKELIHOOD>
__global__ __launch_bounds__(128, 8)
void fit_periods(const double * __restrict__ t,
                            const double * __restrict__ wy,
                            const double * __restrict__ w,
                            int samples,
                            const double * __restrict__ periods,
                            int count,
                            const int * __restrict__ widths,
                            int durations,
                            int oversample,
                            double step,
                            double total_y,
                            double total_w,
                            double2 *workspace,
                            int stride,
                            Fit *out) {
    extern __shared__ double2 local_hist[];
    const int warp = threadIdx.x >> 5;
    const int lane = threadIdx.x & 31;
    const int pid = int(blockIdx.x) * int(blockDim.x >> 5) + warp;
    if (pid >= count) return;

    const double period = periods[pid];
    const double inv_period = 1.0 / period;
    const double inv_step = 1.0 / step;
    const double eps_p = 1e-7 * period;
    const double hi_p = period - eps_p;
    const int bins = int(ceil(period / step)) + oversample;
    double2 *hist = workspace ? workspace + size_t(pid) * stride : local_hist + size_t(warp) * stride;
    for (int i = lane; i <= bins; i += 32) hist[i] = {0.0, 0.0};
    __syncwarp();

    // A warp folds 32 successive cadences. Reciprocal multiplication with an exact
    // boundary guard avoids two FP64 divisions on >99.999% of warps while guaranteeing
    // bit-identical bin indices to `1 + int((time - period * floor(time / period)) / step)`.
    for (int base = 0; base < samples; base += 32) {
        int i = base + lane;
        double time = i < samples ? t[i] : 0.5 * step;
        double x = time * inv_period;
        double q = floor(x);
        double rem = time - period * q;
        double y = rem * inv_step;
        double fy = floor(y);
        double frac = y - fy;
        int bin;
        if (x > 1e8 || rem < eps_p || rem > hi_p || frac < 1e-7 || frac > 1.0 - 1e-7) {
            bin = 1 + int((time - period * floor(time / period)) / step);
        } else {
            bin = 1 + int(fy);
        }
        unsigned peers = __match_any_sync(0xffffffff, bin);
        double flux = i < samples ? wy[i] : 0.0;
        double weight = i < samples ? w[i] : 0.0;
        const unsigned group = peers;
        int first = __ffs(peers) - 1;
        double2 sum = {};
        if (lane == first) sum = hist[bin];
        while (peers) {
            int next = __ffs(peers) - 1;
            sum.x += __shfl_sync(group, flux, next);
            sum.y += __shfl_sync(group, weight, next);
            peers &= peers - 1;
        }
        if (lane == first) hist[bin] = sum;
        __syncwarp();
    }

    for (int i = 1 + lane; i <= oversample; i += 32) {
        hist[bins - oversample + i - 1] = hist[i];
    }
    __syncwarp();

    // Coalesced 32-wide warp loads/stores with exact left-to-right IEEE summation order.
    double2 sum = {0.0, 0.0};
    for (int base = 1; base <= bins; base += 32) {
        int idx = base + lane;
        double2 v = (idx <= bins) ? hist[idx] : double2{0.0, 0.0};
        double2 prefix = {0.0, 0.0};
        for (int k = 0; k < 32; ++k) {
            double vx = __shfl_sync(0xffffffff, v.x, k);
            double vy = __shfl_sync(0xffffffff, v.y, k);
            if (base + k <= bins) {
                sum.x += vx;
                sum.y += vy;
            }
            if (lane == k) prefix = sum;
        }
        if (idx <= bins) hist[idx] = prefix;
    }
    __syncwarp();

    double best_power = -INFINITY, best_depth = 0.0;
    int best_k = 0, best_phase = 0;
    long long order = LLONG_MAX;
    for (int k = 0; k < durations; ++k) {
        int width = widths[k];
        for (int phase = lane; phase <= bins - width; phase += 32) {
            double2 lo = hist[phase], hi = hist[phase + width];
            double win = hi.y - lo.y, wout = total_w - win;
            if (win < DBL_EPSILON || wout < DBL_EPSILON) continue;
            double yin = hi.x - lo.x;
            double depth = (total_y - yin) / wout - yin / win;
            if (depth < 0.0) continue;
            double score = LIKELIHOOD ? 0.5 * win * depth * depth : depth / sqrt(1.0 / win + 1.0 / wout);
            if (score > best_power) {
                best_power = score;
                best_depth = depth;
                best_k = k;
                best_phase = phase;
                order = (long long)k * stride + phase;
            }
        }
    }

    #pragma unroll
    for (int off = 16; off > 0; off >>= 1) {
        double op = __shfl_down_sync(0xffffffff, best_power, off);
        double od = __shfl_down_sync(0xffffffff, best_depth, off);
        int ok = __shfl_down_sync(0xffffffff, best_k, off);
        int oph = __shfl_down_sync(0xffffffff, best_phase, off);
        long long oord = __shfl_down_sync(0xffffffff, order, off);
        if (op > best_power || (op == best_power && oord < order)) {
            best_power = op;
            best_depth = od;
            best_k = ok;
            best_phase = oph;
            order = oord;
        }
    }

    if (!lane) {
        if (order < LLONG_MAX) {
            double duration = widths[best_k] * step;
            out[pid] = {best_power, duration, fmod(best_phase * step + 0.5 * duration, period), best_depth};
        } else {
            out[pid] = {-INFINITY, 0.0, 0.0, 0.0};
        }
    }
}

template<typename T> struct Buffer {
    T *ptr = nullptr;
    ~Buffer() { if (ptr) cudaFree(ptr); }
    cudaError_t alloc(size_t count) { return cudaMalloc(&ptr, count * sizeof(T)); }
    cudaError_t upload(const T *host, size_t count) {
        cudaError_t e = alloc(count);
        return e == cudaSuccess ? cudaMemcpy(ptr, host, count * sizeof(T), cudaMemcpyHostToDevice) : e;
    }
};
#define CHECK(call) do { cudaError_t e = (call); if (e != cudaSuccess) return cudaGetErrorString(e); } while (0)

static cudaError_t max_dynamic_shared(size_t *sm_shared_out, size_t *block_shared_out) {
    int dev = 0;
    cudaError_t e = cudaGetDevice(&dev);
    if (e != cudaSuccess) return e;
    int sm_max = 0, optin = 0;
    e = cudaDeviceGetAttribute(&sm_max, cudaDevAttrMaxSharedMemoryPerMultiprocessor, dev);
    if (e != cudaSuccess) return e;
    e = cudaDeviceGetAttribute(&optin, cudaDevAttrMaxSharedMemoryPerBlockOptin, dev);
    if (e != cudaSuccess || optin <= 0) {
        e = cudaDeviceGetAttribute(&optin, cudaDevAttrMaxSharedMemoryPerBlock, dev);
        if (e != cudaSuccess) return e;
    }
    cudaFuncAttributes a1, a0;
    e = cudaFuncGetAttributes(&a1, fit_periods<true>);
    if (e != cudaSuccess) return e;
    e = cudaFuncGetAttributes(&a0, fit_periods<false>);
    if (e != cudaSuccess) return e;
    if (cudaFuncSetAttribute(fit_periods<true>, cudaFuncAttributeMaxDynamicSharedMemorySize, optin) != cudaSuccess
        || cudaFuncSetAttribute(fit_periods<false>, cudaFuncAttributeMaxDynamicSharedMemorySize, optin) != cudaSuccess) {
        cudaGetLastError();
        e = cudaDeviceGetAttribute(&optin, cudaDevAttrMaxSharedMemoryPerBlock, dev);
        if (e != cudaSuccess) return e;
    }
    *sm_shared_out = size_t(sm_max);
    *block_shared_out = size_t(optin);
    return cudaSuccess;
}

extern "C" const char *bls_check() {
    size_t sm_s = 0, blk_s = 0;
    CHECK(max_dynamic_shared(&sm_s, &blk_s));
    return nullptr;
}

static const char *bls_span(const double *d_times, const double *d_flux, const double *d_weights, int samples,
                            const double *h_periods, const double *d_periods, int count,
                            const int *d_widths, int durations, int oversample, double step,
                            double total_y, double total_w, int likelihood, Fit *out,
                            size_t avail_mem, int max_batch, size_t sm_shared, size_t blk_shared,
                            cudaEvent_t begin, cudaEvent_t end, double *stats) {
    double max_period = *std::max_element(h_periods, h_periods + count);
    int stride = int(ceil(max_period / step)) + oversample + 1;
    size_t per_hist = size_t(stride) * sizeof(double2);
    int warps = 4;
    size_t shared = 0;
    if (4 * per_hist <= blk_shared && 8 * per_hist <= sm_shared) {
        warps = 4;
        shared = 4 * per_hist;
    }
    size_t per = sizeof(Fit) + (shared ? 0 : per_hist);
    if (avail_mem < per) return "insufficient GPU memory for one trial period";
    int batch = int(std::min(size_t(std::min(count, max_batch)), avail_mem / per));
    Buffer<double2> hist;
    Buffer<Fit> result;
    while (true) {
        cudaError_t err = result.alloc(batch);
        if (err == cudaSuccess && !shared) err = hist.alloc(size_t(stride) * batch);
        if (err == cudaSuccess) break;
        if (err != cudaErrorMemoryAllocation || batch == 1) return cudaGetErrorString(err);
        if (result.ptr) { CHECK(cudaFree(result.ptr)); result.ptr = nullptr; }
        cudaGetLastError();
        batch = std::max(1, batch / 2);
        stats[1]++;
    }
    stats[2] = std::max(stats[2], double(per * batch));
    for (int start = 0; start < count; start += batch) {
        int n = std::min(batch, count - start);
        int local_stride = stride;
        if (!shared) {
            double local_max = *std::max_element(h_periods + start, h_periods + start + n);
            local_stride = int(ceil(local_max / step)) + oversample + 1;
        }
        int grid = (n + warps - 1) / warps;
        CHECK(cudaEventRecord(begin));
        if (likelihood) {
            fit_periods<true><<<grid, warps * 32, shared>>>(d_times, d_flux, d_weights, samples,
                                                            d_periods + start, n, d_widths, durations,
                                                            oversample, step, total_y, total_w,
                                                            shared ? nullptr : hist.ptr, local_stride, result.ptr);
        } else {
            fit_periods<false><<<grid, warps * 32, shared>>>(d_times, d_flux, d_weights, samples,
                                                             d_periods + start, n, d_widths, durations,
                                                             oversample, step, total_y, total_w,
                                                             shared ? nullptr : hist.ptr, local_stride, result.ptr);
        }
        CHECK(cudaGetLastError());
        CHECK(cudaEventRecord(end));
        CHECK(cudaEventSynchronize(end));
        float ms = 0;
        CHECK(cudaEventElapsedTime(&ms, begin, end));
        stats[0] += ms / 1000.;
        CHECK(cudaMemcpy(out + start, result.ptr, n * sizeof(Fit), cudaMemcpyDeviceToHost));
    }
    return nullptr;
}

extern "C" const char *bls_v2(const double *t, const double *wy, const double *w, int samples,
                              const double *periods, int count, const int *widths, int durations,
                              int oversample, double step, double total_y, double total_w,
                              int likelihood, Fit *out, int limit_mib, int max_batch, double *stats) {
    Buffer<double> times, flux, weights, trials;
    Buffer<int> widths_gpu;

    size_t sm_shared = 0, blk_shared = 0;
    CHECK(max_dynamic_shared(&sm_shared, &blk_shared));

    size_t free_bytes, total_bytes;
    CHECK(cudaMemGetInfo(&free_bytes, &total_bytes));
    size_t budget = std::min(free_bytes / 2, size_t(limit_mib) << 20);
    size_t fixed = 3 * sizeof(double) * samples + sizeof(double) * count + sizeof(int) * durations;
    if (fixed >= budget) return "insufficient GPU memory for input series";
    size_t avail_mem = budget - fixed;

    CHECK(times.upload(t, samples));
    CHECK(flux.upload(wy, samples));
    CHECK(weights.upload(w, samples));
    CHECK(trials.upload(periods, count));
    CHECK(widths_gpu.upload(widths, durations));

    struct Event {
        cudaEvent_t value = nullptr;
        ~Event() { if (value) cudaEventDestroy(value); }
    } begin, end;
    CHECK(cudaEventCreate(&begin.value));
    CHECK(cudaEventCreate(&end.value));

    double sub_stats[3] = {0, 0, 0};
    if (std::is_sorted(periods, periods + count)) {
        // Split once at the 8-warps/SM shared-memory boundary so short periods stay in shared memory
        // without starving SM occupancy on medium and long periods.
        const size_t tiers[] = {
            std::min(blk_shared / (4 * sizeof(double2)), sm_shared / (8 * sizeof(double2))),
        };
        int cursor = 0;
        for (size_t max_stride : tiers) {
            if (cursor >= count || max_stride <= size_t(oversample + 1)) continue;
            double max_p = double(max_stride - oversample - 1) * step;
            int next = int(std::upper_bound(periods + cursor, periods + count, max_p) - periods);
            if (next > cursor) {
                const char *err = bls_span(times.ptr, flux.ptr, weights.ptr, samples,
                                           periods + cursor, trials.ptr + cursor, next - cursor,
                                           widths_gpu.ptr, durations, oversample, step, total_y, total_w,
                                           likelihood, out + cursor, avail_mem, max_batch, sm_shared, blk_shared,
                                           begin.value, end.value, sub_stats);
                if (err) return err;
                cursor = next;
            }
        }
        if (cursor < count) {
            const char *err = bls_span(times.ptr, flux.ptr, weights.ptr, samples,
                                       periods + cursor, trials.ptr + cursor, count - cursor,
                                       widths_gpu.ptr, durations, oversample, step, total_y, total_w,
                                       likelihood, out + cursor, avail_mem, max_batch, sm_shared, blk_shared,
                                       begin.value, end.value, sub_stats);
            if (err) return err;
        }
    } else {
        const char *err = bls_span(times.ptr, flux.ptr, weights.ptr, samples,
                                   periods, trials.ptr, count,
                                   widths_gpu.ptr, durations, oversample, step, total_y, total_w,
                                   likelihood, out, avail_mem, max_batch, sm_shared, blk_shared,
                                   begin.value, end.value, sub_stats);
        if (err) return err;
    }
    stats[0] += sub_stats[0];
    stats[1] += sub_stats[1];
    stats[2] = double(fixed) + sub_stats[2];
    return nullptr;
}
