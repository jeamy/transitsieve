// Arm B's model calls through pi-ai (implementation plan T7), driven by `transitsieve.arms.pi`.
//
//   node bridge.mjs serve --credentials FILE        one JSON request per line on stdin, one answer per line on stdout
//   node bridge.mjs login --credentials FILE PROVIDER [oauth|api_key]   sign in, in the person's own terminal
//   node bridge.mjs logout --credentials FILE PROVIDER
//
// The credentials are in a file of transitsieve's own (pi-ai's CredentialStore as JSON, mode 600, in a directory of
// mode 700): never the pi CLI's auth.json, never FORUM's store, and no key from the environment (ambient sources off),
// so what arm B runs on is what the person signed in with here. Requests:
//
//   {"id": 1, "op": "describe", "provider": "anthropic", "model": "<id>"}
//   {"id": 2, "op": "complete", "provider": ..., "model": ..., "system": "...", "max_tokens": 4000,
//    "parts": [{"text": "..."}, {"jpeg_b64": "..."}], "timeout_ms": 300000}
//
// Answers carry the same id, and either the result or {"error": "...", "sent": true|false}: `sent` says whether the
// request may have reached the provider (and so may have been billed).
import { chmodSync, existsSync, mkdirSync, readFileSync, renameSync, statSync, writeFileSync } from "node:fs";
import { dirname } from "node:path";
import { randomBytes } from "node:crypto";
import { createInterface } from "node:readline";
import { PI_AI_VERSION } from "@earendil-works/pi-ai";
import { builtinModels } from "@earendil-works/pi-ai/providers/all";

function credentialStore(path) {
	const dir = dirname(path);
	if (!existsSync(dir)) mkdirSync(dir, { recursive: true, mode: 0o700 });
	let data = {};
	if (existsSync(path)) {
		data = JSON.parse(readFileSync(path, "utf8"));
		if ((statSync(path).mode & 0o077) !== 0) chmodSync(path, 0o600);
	}
	const save = () => {
		const tmp = `${path}.${randomBytes(6).toString("hex")}.tmp`;
		writeFileSync(tmp, JSON.stringify(data, null, 2) + "\n", { mode: 0o600 });
		chmodSync(tmp, 0o600);
		renameSync(tmp, path);
	};
	const chains = new Map();
	const serial = (id, fn) => {
		const run = (chains.get(id) ?? Promise.resolve()).then(fn, fn);
		chains.set(id, run.catch(() => {}));
		return run;
	};
	return {
		read: async (id) => data[id],
		list: async () => Object.entries(data).map(([providerId, c]) => ({ providerId, type: c?.type })),
		modify: (id, fn) => serial(id, async () => {
			const next = await fn(data[id]);
			if (next !== undefined) { data = { ...data, [id]: next }; save(); }
			return data[id];
		}),
		delete: (id) => serial(id, async () => { if (id in data) { const { [id]: _gone, ...rest } = data; data = rest; save(); } }),
	};
}

function modelsOn(file) {
	return builtinModels({
		credentials: credentialStore(file),
		authContext: { env: async () => undefined, fileExists: async () => false },
		identity: { userAgent: "short", attribution: null },
	});
}

async function describe(models, provider, id) {
	const model = models.getModel(provider, id);
	if (!model) return { found: false, piVersion: PI_AI_VERSION };
	let auth = null;
	try { auth = (await models.checkAuth(provider)) ?? null; } catch (e) { auth = { error: String(e?.message ?? e) }; }
	const p = models.getProviders().find((x) => x.id === provider);
	const subscription = !!(p?.auth?.oauth?.isSubscription && auth?.type === "oauth");
	const images = model.inputLimits?.images ?? {};
	return {
		found: true, piVersion: PI_AI_VERSION, name: model.name, api: model.api, vision: model.input.includes("image"),
		reasoning: !!model.reasoning, contextWindow: model.contextWindow, maxTokens: model.maxTokens,
		cost: { input: model.cost.input, output: model.cost.output, cacheRead: model.cost.cacheRead, cacheWrite: model.cost.cacheWrite },
		imagesMaxPerRequest: images.maxPerRequest ?? null, imagesMaxPerMessage: images.maxPerMessage ?? null,
		auth: auth ? { type: auth.type ?? null, source: auth.source ?? null, ...(auth.error ? { error: auth.error } : {}) } : null,
		subscription,
	};
}

async function complete(models, r) {
	const model = models.getModel(r.provider, r.model);
	if (!model) return { error: `no model ${r.provider}/${r.model} in pi-ai ${PI_AI_VERSION}`, sent: false };
	const content = r.parts.map((p) => (p.text !== undefined ? { type: "text", text: p.text } : { type: "image", data: p.jpeg_b64, mimeType: "image/jpeg" }));
	const msg = await models.complete(model, { systemPrompt: r.system, messages: [{ role: "user", content, timestamp: Date.now() }] },
		{ maxTokens: r.max_tokens, maxRetries: 0, ...(r.timeout_ms ? { timeoutMs: r.timeout_ms } : {}) });
	const u = msg.usage ?? {};
	const usage = { input: u.input ?? 0, output: u.output ?? 0, cacheRead: u.cacheRead ?? 0, cacheWrite: u.cacheWrite ?? 0, ...(u.reasoning !== undefined ? { reasoning: u.reasoning } : {}) };
	const cost = { total: u.cost?.total ?? 0, fromProvider: u.cost?.totalFromProvider === true };
	if (msg.stopReason === "error" || msg.stopReason === "aborted") {
		// a request that started may have been billed; one that failed on its auth never left this process
		const sent = !(usage.input || usage.output) ? !/auth|credential|api key|not configured/i.test(msg.errorMessage ?? "") : true;
		return { error: msg.errorMessage ?? msg.stopReason, sent, usage, cost };
	}
	const text = msg.content.filter((b) => b.type === "text").map((b) => b.text).join("");
	return { text, stop: msg.stopReason, responseId: msg.responseId ?? "", usage, cost };
}

async function serve(file) {
	const models = modelsOn(file);
	const out = (o) => process.stdout.write(JSON.stringify(o) + "\n");
	const rl = createInterface({ input: process.stdin, crlfDelay: Infinity });
	for await (const line of rl) {
		if (!line.trim()) continue;
		let r;
		try { r = JSON.parse(line); } catch { out({ id: null, error: "not JSON", sent: false }); continue; }
		try {
			if (r.op === "describe") out({ id: r.id, ...(await describe(models, r.provider, r.model)) });
			else if (r.op === "complete") out({ id: r.id, ...(await complete(models, r)) });
			else out({ id: r.id, error: `unknown op ${r.op}`, sent: false });
		} catch (e) {
			out({ id: r.id, error: String(e?.message ?? e), sent: r.op === "complete" });
		}
	}
}

async function login(file, provider, type) {
	const models = modelsOn(file);
	const rl = createInterface({ input: process.stdin, output: process.stderr });
	const ask = (q) => new Promise((res) => rl.question(q, res));
	await models.login(provider, type, {
		prompt: async (p) => ask(`${p.message}${p.type === "select" && p.options ? "\n" + p.options.map((o, i) => `  ${i + 1}. ${o.label ?? o.value}`).join("\n") : ""}\n> `)
			.then((a) => (p.type === "select" && p.options && /^\d+$/.test(a.trim()) ? p.options[Number(a.trim()) - 1].value : a.trim())),
		notify: (e) => {
			if (e.type === "auth_url") console.error(`Open in the browser: ${e.url}`);
			else if (e.type === "device_code") console.error(`Code ${e.userCode} at ${e.verificationUri}`);
			else if (e.message) console.error(e.message);
		},
	});
	rl.close();
	const p = models.getProviders().find((x) => x.id === provider);
	const sub = type === "oauth" && p?.auth?.oauth?.isSubscription;
	console.error(`Signed in to ${provider} (${type}${sub ? ", a subscription" : ""}); the credential is in ${file}.`);
}

const [cmd, ...rest] = process.argv.slice(2);
const at = rest.indexOf("--credentials");
const file = at >= 0 ? rest[at + 1] : null;
const args = rest.filter((_, i) => i !== at && i !== at + 1);
if (!file) { console.error("--credentials FILE is required"); process.exit(2); }
if (cmd === "serve") await serve(file);
else if (cmd === "login") await login(file, args[0], args[1] ?? "oauth");
else if (cmd === "logout") { await modelsOn(file).logout(args[0]); console.error(`Signed out of ${args[0]}.`); }
else { console.error("serve | login PROVIDER [oauth|api_key] | logout PROVIDER"); process.exit(2); }
