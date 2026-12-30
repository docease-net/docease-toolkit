// Browser glue (own code, AGPL-3.0-only) around the third-party
// MIT-licensed rwv/caj2pdf-rust WASM build. The WASM/JS engine is not
// vendored here; install it from https://github.com/rwv/caj2pdf-rust
// and point baseUrl at your copy. No font pack is bundled.
export async function cajToPdf(file, { baseUrl = "/caj2pdf/" } = {}) {
  const m = await import(baseUrl + "browser.mjs");
  const wasm = await m.loadModule(baseUrl + "caj2pdf_wasm.wasm");
  const chunks = []; let total = 0;
  const sink = { writeChunk(bytes) { const c = bytes.slice(); chunks.push(c); total += c.length; return bytes.length; }, flush() {} };
  const report = await m.convert(wasm, file, sink, { hnc8: { fonts: false } });
  const out = new Uint8Array(total); let off = 0;
  for (const c of chunks) { out.set(c, off); off += c.length; }
  return { bytes: out, report: report || null };
}
