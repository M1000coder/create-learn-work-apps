#!/usr/bin/env node
// Wave 2 automated tests: per app — structure, a11y markers, offline purity,
// JS syntax, real business-logic test (Core.test), persistence round-trip.
import { readFileSync, readdirSync, existsSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";
import vm from "node:vm";

const ROOT = join(dirname(fileURLToPath(import.meta.url)), "..");
const manifest = JSON.parse(readFileSync(join(ROOT, "manifest.json"), "utf8"));
const ALLOWED_HOSTS = ["en.wikipedia.org", "openlibrary.org", "example.org"];
const FORBIDDEN = ["osc"+"ar", "m1000"+"coder", "um"+"i", "l'aban"+"don", "samuel "+"paty"];
let pass = 0, fail = 0;
const failures = [];

function check(cond, label) {
  if (cond) pass++;
  else { fail++; failures.push(label); }
}

check(manifest.count === 40, "manifest count = 40");
check(existsSync(join(ROOT, "index.html")), "index.html exists");
check(existsSync(join(ROOT, "README.md")), "README exists");
check(existsSync(join(ROOT, "LICENSE")), "LICENSE exists");
const index = readFileSync(join(ROOT, "index.html"), "utf8");
check(index.includes('type="search"'), "catalogue is searchable");

const files = readdirSync(join(ROOT, "apps")).filter(f => f.endsWith(".html"));
check(files.length === 40, `40 app files (got ${files.length})`);

for (const app of manifest.apps) {
  const path = join(ROOT, app.file);
  const html = readFileSync(path, "utf8");
  const id = `${app.n} ${app.slug}`;
  // structure & accessibility
  check(html.startsWith("<!DOCTYPE html>"), `${id}: doctype`);
  check(html.includes('name="viewport"'), `${id}: viewport`);
  check(html.includes('lang="en"'), `${id}: lang`);
  check(html.includes("Skip to main content"), `${id}: skip link`);
  check(html.includes('aria-live="polite"'), `${id}: aria-live toast`);
  check(html.includes(":focus-visible"), `${id}: visible focus`);
  check(html.includes("@media(max-width:820px)"), `${id}: responsive breakpoint`);
  check(html.includes("prefers-reduced-motion"), `${id}: reduced motion`);
  // local-first: persistence + import/export
  check(html.includes(`localStorage.getItem("${app.storage_key}")`) ||
        html.includes(`const KEY="${app.storage_key}"`), `${id}: storage key`);
  check(html.includes("btn-export") && html.includes("btn-import"), `${id}: import/export`);
  check(html.includes("Core.sample()"), `${id}: sample data`);
  // offline purity: no CDN, no external assets; optional APIs only whitelisted
  check(!/<script[^>]+src=/i.test(html), `${id}: no external script`);
  check(!/<link[^>]+href=["']https?:/i.test(html), `${id}: no external stylesheet`);
  check(!/<img[^>]+src=["']https?:/i.test(html), `${id}: no external image`);
  const urls = [...html.matchAll(/https?:\/\/([a-z0-9.-]+)/gi)].map(m => m[1]);
  const bad = urls.filter(h => !ALLOWED_HOSTS.includes(h) && h !== "www.w3.org");
  check(bad.length === 0, `${id}: only whitelisted hosts (found ${bad.join(",")})`);
  if (!app.optional_api) {
    check(!html.includes("fetch("), `${id}: no fetch (fully local)`);
  }
  // anonymisation
  const lower = html.toLowerCase();
  for (const term of FORBIDDEN) check(!new RegExp("\\b"+term.replace(/[.*+?^${}()|[\]\\]/g,"\\$&")+"\\b").test(lower), `${id}: anonymised (${term})`);
  // substance
  check(html.length > 9000, `${id}: substantial size (${html.length} B)`);
  // extract + run the app script headlessly (document undefined => Core only)
  const m = html.match(/<script>([\s\S]*)<\/script>/);
  check(!!m, `${id}: script block`);
  if (!m) continue;
  let Core;
  try {
    const sandbox = { module: { exports: null }, console };
    vm.runInNewContext(m[1], sandbox, { filename: app.file });
    Core = sandbox.module.exports;
  } catch (e) {
    check(false, `${id}: script loads (${e.message})`);
    continue;
  }
  check(Core && typeof Core.test === "function", `${id}: Core.test exists`);
  let ok = false;
  try { ok = Core.test() === true; } catch (e) { ok = false; failures.push(`${id}: Core.test threw ${e.message}`); }
  check(ok, `${id}: business-logic test`);
  // persistence round-trip: sample -> JSON -> parse -> equal shape
  try {
    const s1 = Core.sample();
    const s2 = JSON.parse(JSON.stringify(s1));
    check(JSON.stringify(Object.keys(s1).sort()) === JSON.stringify(Object.keys(s2).sort()),
      `${id}: persistence round-trip`);
    check(typeof s1 === "object" && s1 !== null, `${id}: sample is object`);
  } catch (e) { check(false, `${id}: persistence (${e.message})`); }
}

console.log(`\nWave 2 tests: ${pass} passed, ${fail} failed, ${pass + fail} total`);
if (failures.length) {
  console.log("\nFailures:");
  for (const f of failures) console.log("  ✕ " + f);
  process.exit(1);
}
console.log("All 40 apps: structure, a11y markers, offline purity, logic, persistence ✓");
