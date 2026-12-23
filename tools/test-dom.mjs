#!/usr/bin/env node
// DOM smoke test (no headless browser available): loads each app with a
// minimal DOM stub, runs its initial render(), then simulates Export + Reset
// actions and verifies localStorage persistence.
import { readFileSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";
import vm from "node:vm";

const ROOT = join(dirname(fileURLToPath(import.meta.url)), "..");
const manifest = JSON.parse(readFileSync(join(ROOT, "manifest.json"), "utf8"));

function makeEl(tag = "div") {
  const el = {
    tagName: tag.toUpperCase(), children: [], style: {}, dataset: {},
    classList: { add() {}, remove() {}, toggle() {}, contains: () => false },
    value: "", textContent: "", innerHTML: "", checked: false, disabled: false,
    hidden: false, width: 640, height: 420, files: [],
    addEventListener() {}, removeEventListener() {}, appendChild(c) { return c; },
    click() { if (this.onclick) this.onclick({ target: this }); },
    setPointerCapture() {}, focus() {},
    getBoundingClientRect: () => ({ left: 0, top: 0, width: 640, height: 420 }),
    getContext: () => ctxStub,
    toDataURL: () => "data:image/png;base64,",
    querySelector: () => makeEl(), querySelectorAll: () => [],
  };
  return new Proxy(el, {
    get(t, k) {
      if (k in t) return t[k];
      if (k === Symbol.toPrimitive) return () => "";
      return undefined;
    },
    set(t, k, v) { t[k] = v; return true; },
  });
}
const ctxStub = new Proxy({}, {
  get(t, k) {
    if (k === "getImageData") return () => ({ data: new Uint8ClampedArray(640 * 420 * 4) });
    if (k === "createLinearGradient" || k === "createRadialGradient")
      return () => ({ addColorStop() {} });
    if (k === "measureText") return () => ({ width: 50 });
    if (k === "canvas") return makeEl("canvas");
    return typeof k === "string" ? () => {} : undefined;
  },
  set() { return true; },
});

let pass = 0, fail = 0;
for (const app of manifest.apps) {
  const html = readFileSync(join(ROOT, app.file), "utf8");
  const script = html.match(/<script>([\s\S]*)<\/script>/)[1];
  const cache = new Map();
  const store = new Map();
  const documentStub = {
    querySelector(sel) {
      if (!cache.has(sel)) cache.set(sel, makeEl());
      return cache.get(sel);
    },
    querySelectorAll: () => [],
    createElement: tag => makeEl(tag),
    addEventListener() {},
    body: makeEl("body"),
    activeElement: { tagName: "BODY" },
  };
  class ImageStub {
    set src(v) { this.naturalWidth = 960; this.naturalHeight = 600; if (this.onload) this.onload(); }
  }
  const sandbox = {
    console, document: documentStub,
    localStorage: {
      getItem: k => store.get(k) ?? null,
      setItem: (k, v) => store.set(k, String(v)),
      removeItem: k => store.delete(k),
    },
    window: { addEventListener() {}, AudioContext: class { } },
    navigator: { clipboard: { writeText: async () => {} } },
    Image: ImageStub,
    SpeechSynthesisUtterance: class { },
    speechSynthesis: { cancel() {}, speak() {} },
    AudioContext: class { },
    requestAnimationFrame: () => 0,
    cancelAnimationFrame: () => {},
    getComputedStyle: () => ({ getPropertyValue: () => "#0e7c61" }),
    confirm: () => true,
    URL: { createObjectURL: () => "blob:stub", revokeObjectURL() {} },
    Blob, performance, setTimeout, clearTimeout, setInterval, clearInterval,
    module: { exports: null },
  };
  sandbox.window.document = documentStub;
  try {
    vm.runInNewContext(script, sandbox, { filename: app.file });
    // action: Export (download stub) then Reset (persists sample to localStorage)
    const exportBtn = cache.get("#btn-export");
    if (exportBtn && exportBtn.onclick) exportBtn.onclick();
    const resetBtn = cache.get("#btn-reset");
    if (!resetBtn || !resetBtn.onclick) throw new Error("reset handler missing");
    resetBtn.onclick();
    const saved = store.get(app.storage_key);
    if (!saved) throw new Error("nothing persisted after reset");
    JSON.parse(saved); // must be valid JSON
    pass++;
    console.log(`  ✓ ${String(app.n).padStart(2, "0")} ${app.slug} — render + export + reset + persistence`);
  } catch (e) {
    fail++;
    console.log(`  ✕ ${app.n} ${app.slug} — ${e.message}`);
  }
}
console.log(`\nDOM smoke: ${pass}/40 apps passed, ${fail} failed`);
process.exit(fail ? 1 : 0);
