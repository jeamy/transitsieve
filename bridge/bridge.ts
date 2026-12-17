// The bridge between transitsieve's Python side and a phi-space (implementation plan T11; pilot plan, "Storage on a
// single host"): a companion process that speaks newline-delimited JSON-RPC on stdin and stdout and holds one
// `RemoteSpace` connection to a phi-spaces standalone service.
//
//   node --experimental-strip-types bridge/bridge.ts serve --space unix:/path/learning.sock
//   node --experimental-strip-types bridge/bridge.ts provision --store FILE [--max-space-mib N] [--max-doc-mib N]
//
// `serve`: one request a line, `{"id": n, "method": m, "params": {...}}`, one answer a line, `{"id": n, "result": r}`
// or `{"id": n, "error": {"code", "message"}}`, in the order asked. Methods:
//   hello                                        the service's hello (its Space and principal)
//   write  {type, fields, unique?, txn?}         an entry that never expires; `unique` names its key fields
//   read   {template, waitMs?, txn?}             the entry, or null
//   take   {template, waitMs?, txn?}             the entry taken, or null
//   page   {template, after?, maxBytes?, limit?, txn?}  one page: {items, next}; limit caps the whole listing, not the page
//   batch  {ops: [{op: write|read, ...}]}       several steps in one commit, all or none
//   count  {template, txn?}                      how many match
//   begin  {leaseMs}  commit {txn}  abort {txn}  a transaction
//   limits                                       the Space's stats (bytes, entries) and its effective limits
// `RemoteSpace` gives each mutation a request id and repeats it with the same identity on a lost answer, so a retry
// inside one bridge never writes twice; across restarts the records' unique keys do the same (records/spaces.py).
//
// `provision`: sets a store file's limits host-side, with its server stopped (the service has no setLimits method):
// `maxSpaceBytes` and `maxDocBytes` raised for the records; `claimResultMs` cut to 10 minutes and `maxClaimBytes`
// raised, because every request keeps its claim with its result (a read's whole entry) for `claimResultMs` (24 hours
// by default), which a bulk import fills within an hour; `maxSnapshotBytes` raised, since reading a type page by page
// holds a snapshot of its entries (64 MiB by default, less than the learning Space's signals). The bridge never repeats a request minutes later. It prints
// the limits it left.
import { createInterface } from "node:readline";
import { BACKGROUND_CONTEXT, connectSpace, FOREVER, PhiSpaces } from "phi-spaces";
import { openSqliteHost } from "phi-spaces/store/sqlite";

type Json = null | boolean | number | string | Json[] | { [k: string]: Json };

const arg = (name: string): string | undefined => {
	const i = process.argv.indexOf(name);
	return i >= 0 ? process.argv[i + 1] : undefined;
};

async function provision(): Promise<void> {
	const store = arg("--store");
	if (!store) throw new Error("provision needs --store FILE");
	const mib = (name: string, dflt: number) => Math.floor(Number(arg(name) ?? dflt) * 1024 * 1024);
	const host = await openSqliteHost(store);
	try {
		const space = new PhiSpaces(host, BACKGROUND_CONTEXT);
		const l = await space.setLimits({
			maxSpaceBytes: mib("--max-space-mib", 512),
			maxDocBytes: mib("--max-doc-mib", 640),
			maxClaimBytes: mib("--max-claim-mib", 256),
			maxSnapshotBytes: mib("--max-snapshot-mib", 512),
			claimResultMs: Math.floor(Number(arg("--claim-result-s") ?? 600) * 1000),
		});
		process.stdout.write(JSON.stringify({ store, maxSpaceBytes: l.maxSpaceBytes, maxDocBytes: l.maxDocBytes, maxClaimBytes: l.maxClaimBytes, claimResultMs: l.claimResultMs, maxSnapshotBytes: l.maxSnapshotBytes, maxEntryBytes: l.maxEntryBytes, maxCommitBytes: l.maxCommitBytes }) + "\n");
	} finally {
		await host.close(BACKGROUND_CONTEXT);
	}
}

async function serve(): Promise<void> {
	const spec = arg("--space");
	if (!spec) throw new Error("serve needs --space unix:/path|tcp:host:port");
	const { space, close } = connectSpace(spec, { callTimeoutMs: 60_000 });
	const out = (o: unknown) => process.stdout.write(JSON.stringify(o) + "\n");
	const methods: Record<string, (p: any) => Promise<unknown>> = {
		hello: async () => space.info(),
		write: async (p) => {
			const lease = await space.write({ type: String(p.type), fields: p.fields as never }, p.txn ?? null, FOREVER, p.unique ? { unique: p.unique } as never : {});
			return { id: lease.id };
		},
		read: async (p) => (await space.read(p.template ?? null, Number(p.waitMs ?? 0), { txn: p.txn ?? null } as never)) ?? null,
		take: async (p) => (await space.take(p.template ?? null, Number(p.waitMs ?? 0), { txn: p.txn ?? null } as never)) ?? null,
		page: async (p) => {
			const pg = await space.readPage(p.template ?? null, { after: p.after ?? null, txn: p.txn ?? null, ...(p.limit ? { limit: Number(p.limit) } : {}), ...(p.maxBytes ? { maxBytes: Number(p.maxBytes) } : {}) });
			return { items: pg.items, next: pg.next };
		},
		// several steps in one commit, all or none (PhiSpaces.batch): {ops: [{op: "write", type, fields, unique?} |
		// {op: "read", template}]}; a write's lease is FOREVER
		batch: async (p) => {
			const ops = (p.ops as Array<Record<string, Json>>).map((x) => x.op === "write"
				? { op: "write" as const, entry: { type: String(x.type), fields: x.fields as never }, lease: FOREVER, ...(x.unique ? { unique: x.unique as string[] } : {}) }
				: { op: "read" as const, template: x.template as never });
			return (await space.batch(ops as never)) as unknown as Json;
		},
		count: async (p) => space.count(p.template ?? null, p.txn ?? null),
		begin: async (p) => (await space.createTransaction(Number(p.leaseMs ?? 60_000))).id,
		commit: async (p) => { await space.commit(String(p.txn)); return true; },
		abort: async (p) => { await space.abort(String(p.txn)); return true; },
		limits: async () => space.stats(),
	};
	const rl = createInterface({ input: process.stdin, crlfDelay: Infinity });
	// one request after the other: the Python side waits for each answer, and order keeps a transaction's steps in line
	for await (const line of rl) {
		if (!line.trim()) continue;
		let id: Json = null;
		try {
			const req = JSON.parse(line) as { id: Json; method: string; params?: unknown };
			id = req.id;
			const fn = methods[req.method];
			if (!fn) throw Object.assign(new Error(`no method ${req.method}`), { code: "NoMethod" });
			out({ id, result: (await fn(req.params ?? {})) ?? null });
		} catch (e) {
			// a RemoteError carries the service's code; the classes it rebuilds (UniqueConflict, …) carry their name
			const err = e as { code?: string; message?: string; constructor?: { name?: string } };
			out({ id, error: { code: err.code ?? err.constructor?.name ?? "Error", message: String(err.message ?? e) } });
		}
	}
	close();
}

const cmd = process.argv[2];
(cmd === "provision" ? provision() : cmd === "serve" ? serve() : Promise.reject(new Error("usage: bridge.ts serve --space SPEC | provision --store FILE")))
	.catch((e) => { process.stderr.write(`[bridge] ${(e as Error).message}\n`); process.exit(1); });
