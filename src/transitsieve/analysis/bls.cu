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
// FP64 box least squares on Astropy's phase grid. One block owns one trial period.
// Ordered bin updates, prefix sums and ties keep repeated runs reproducible.
#include <cuda_runtime.h>
#include <cfloat>
#include <algorithm>
#include <climits>
#include <cmath>

struct Fit {
    double power, duration, epoch, depth;
};

__global__ void fit_periods(const double *t, const double *wy, const double *w, int samples,
                            const double *periods, const int *widths, int durations, int oversample,
                            double step, double total_y, double total_w, bool likelihood,
                            double2 *workspace, int stride, Fit *out) {
    const int lane = threadIdx.x;
    const double period = periods[blockIdx.x];
    const int bins = int(ceil(period / step)) + oversample;
    extern __shared__ double2 local_hist[];
    double2 *hist = workspace ? workspace + size_t(blockIdx.x) * stride : local_hist;
    for (int i = lane; i <= bins; i += blockDim.x) hist[i] = {0, 0};
    __syncthreads();

    // A warp folds 32 successive cadences. Where bins coincide the earliest
    // pending cadence writes first, preserving the CPU's summation order.
    if (lane < 32) {
        for (int base = 0; base < samples; base += 32) {
            int i = base + lane;
            double time = i < samples ? t[i] : 0;
            int bin = 1 + int((time - period * floor(time / period)) / step);
            unsigned peers = __match_any_sync(0xffffffff, bin);
            double flux = i < samples ? wy[i] : 0;
            double weight = i < samples ? w[i] : 0;
            const unsigned group = peers;
            // Each distinct bin has one writer. Gather peers' contributions in order.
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
    }
    __syncthreads();
    if (!lane) {
        for (int i = 1; i <= oversample; ++i) hist[bins - oversample + i - 1] = hist[i];
        double2 sum = {};
        for (int i = 1; i <= bins; ++i) {
            sum.x += hist[i].x;
            sum.y += hist[i].y;
            hist[i] = sum;
        }
    }
    __syncthreads();

    Fit best = {-INFINITY, 0, 0, 0};
    long long order = LLONG_MAX;
    for (int k = 0; k < durations; ++k) {
        int width = widths[k];
        for (int phase = lane; phase <= bins - width; phase += blockDim.x) {
            double2 lo = hist[phase], hi = hist[phase + width];
            double win = hi.y - lo.y, wout = total_w - win;
            if (win < DBL_EPSILON || wout < DBL_EPSILON) continue;
            double yin = hi.x - lo.x;
            double depth = (total_y - yin) / wout - yin / win;
            double score = likelihood ? 0.5 * win * depth * depth : depth / sqrt(1 / win + 1 / wout);
            if (depth >= 0 && score > best.power) {
                double duration = width * step;
                best = {score, duration, fmod(phase * step + 0.5 * duration, period), depth};
                order = (long long)k * stride + phase;
            }
        }
    }
    __shared__ Fit fits[64];
    __shared__ long long orders[64];
    fits[lane] = best;
    orders[lane] = order;
    __syncthreads();
    if (!lane) {
        for (int i = 1; i < blockDim.x; ++i) {
            if (fits[i].power > best.power || (fits[i].power == best.power && orders[i] < order)) {
                best = fits[i];
                order = orders[i];
            }
        }
        out[blockIdx.x] = best;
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

extern "C" const char *bls_check() {
    cudaFuncAttributes attributes;
    CHECK(cudaFuncGetAttributes(&attributes, fit_periods));
    return nullptr;
}

extern "C" const char *bls_v2(const double *t, const double *wy, const double *w, int samples,
                           const double *periods, int count, const int *widths, int durations,
                           int oversample, double step, double total_y, double total_w,
                           int likelihood, Fit *out, int limit_mib, int max_batch, double *stats) {
    Buffer<double> times, flux, weights, trials;
    Buffer<int> widths_gpu;
    Buffer<double2> hist;
    Buffer<Fit> result;
    double max_period = *std::max_element(periods, periods + count);
    int stride = int(ceil(max_period / step)) + oversample + 1;
    size_t shared = size_t(stride) * sizeof(double2);
    if (shared > 24 * 1024) shared = 0;
    size_t free_bytes, total_bytes;
    CHECK(cudaMemGetInfo(&free_bytes, &total_bytes));
    size_t budget = std::min(free_bytes / 2, size_t(limit_mib) << 20);
    size_t fixed = 3 * sizeof(double) * samples + sizeof(double) * count + sizeof(int) * durations;
    size_t per = sizeof(Fit) + (shared ? 0 : sizeof(double2) * size_t(stride));
    if (fixed >= budget || budget - fixed < per) return "insufficient GPU memory for one trial period";
    int batch = std::min(size_t(std::min(count, max_batch)), (budget - fixed) / per);
    CHECK(times.upload(t, samples));
    CHECK(flux.upload(wy, samples));
    CHECK(weights.upload(w, samples));
    CHECK(trials.upload(periods, count));
    CHECK(widths_gpu.upload(widths, durations));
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
    stats[2] = fixed + per * batch;
    struct Event {
        cudaEvent_t value = nullptr;
        ~Event() { if (value) cudaEventDestroy(value); }
    } begin, end;
    CHECK(cudaEventCreate(&begin.value));
    CHECK(cudaEventCreate(&end.value));
    for (int start = 0; start < count; start += batch) {
        int n = std::min(batch, count - start);
        CHECK(cudaEventRecord(begin.value));
        fit_periods<<<n, 64, shared>>>(times.ptr, flux.ptr, weights.ptr, samples, trials.ptr + start,
                                widths_gpu.ptr, durations, oversample, step, total_y, total_w,
                                likelihood, hist.ptr, stride, result.ptr);
        CHECK(cudaGetLastError());
        CHECK(cudaEventRecord(end.value));
        CHECK(cudaEventSynchronize(end.value));
        float ms = 0;
        CHECK(cudaEventElapsedTime(&ms, begin.value, end.value));
        stats[0] += ms / 1000.;
        CHECK(cudaMemcpy(out + start, result.ptr, n * sizeof(Fit), cudaMemcpyDeviceToHost));
    }
    return nullptr;
}
