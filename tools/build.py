#!/usr/bin/env python3
"""Build Wave 2: 40 single-file apps + searchable catalogue + README. MIT."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from framework import build, ROOT
import apps_create1, apps_create2, apps_learn2, apps_work

APPS = apps_create1.APPS + apps_create2.APPS + apps_learn2.APPS + apps_work.APPS
assert len(APPS) == 40, len(APPS)
assert len({a["slug"] for a in APPS}) == 40, "duplicate slug"
manifest = build(APPS)

cards = "\n".join(
    f'''<article class="card" data-search="{(m['name']+' '+m['category']+' '+m['tagline']+' '+' '.join(m['features'])).lower()}">
<div class="cat">{m['category']}</div><h2>{m['n']:02d}. {m['name']}</h2><p>{m['tagline']}</p>
<ul>{''.join('<li>'+f+'</li>' for f in m['features'][:3])}</ul>
<p class="meta">{m['bytes']//1024} KB · single HTML file · offline · localStorage</p>
<a class="btn" href="{m['file']}">Open app →</a></article>'''
    for m in manifest)

cats = sorted({m["category"].split(" · ")[0] for m in manifest})
index = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Wave 2 — Create · Learn · Work (40 free local-first apps)</title>
<style>
*{{box-sizing:border-box}}body{{margin:0;font-family:system-ui,-apple-system,'Segoe UI',sans-serif;background:#f4f1ea;color:#211d16;line-height:1.55}}
.wrap{{max-width:1180px;margin:0 auto;padding:28px 16px 56px}}
h1{{font-size:clamp(30px,5vw,48px);line-height:1.05;margin:6px 0}}
.sub{{color:#6b6355;max-width:70ch;font-size:18px}}
.bar{{display:flex;gap:10px;flex-wrap:wrap;margin:22px 0;position:sticky;top:0;background:#f4f1ea;padding:12px 0;z-index:5}}
input[type=search]{{flex:2;min-width:220px;padding:13px 16px;border:2px solid #ddd3bf;border-radius:14px;font-size:16px;background:#fff}}
select{{padding:13px;border:2px solid #ddd3bf;border-radius:14px;background:#fff;font-size:16px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:16px}}
.card{{background:#fffdf7;border:1px solid #e3dac8;border-radius:18px;padding:20px;display:flex;flex-direction:column}}
.card h2{{margin:4px 0 6px;font-size:21px}}.card p{{margin:4px 0;color:#4c463c}}
.card ul{{margin:8px 0;padding-left:18px;color:#4c463c;font-size:14px;flex:1}}
.cat{{font-size:12px;font-weight:800;letter-spacing:.13em;text-transform:uppercase;color:#9a3b26}}
.meta{{font-size:13px;color:#8a8172}}
.btn{{display:inline-block;background:#9a3b26;color:#fff;text-decoration:none;font-weight:750;padding:11px 18px;border-radius:12px;text-align:center}}
.btn:focus-visible,input:focus-visible,select:focus-visible{{outline:3px solid #9a3b26;outline-offset:2px}}
footer{{margin-top:36px;color:#6b6355;font-size:14px}}
</style></head><body><div class="wrap">
<div class="cat">Wave 2 · Free · MIT · No account · Works offline</div>
<h1>Create · Learn · Work</h1>
<p class="sub">40 standalone apps, each in a single HTML file. Open one from disk
(<code>file://</code>), use it offline, keep your data in your own browser.
Export/import JSON in every app. Two apps offer an optional online lookup
(Wikipedia / Open Library) that only runs when you click — everything else is 100% local.</p>
<div class="bar">
<input type="search" id="q" placeholder="Search 40 apps… (e.g. invoice, flashcards, photo)" aria-label="Search apps">
<select id="cat" aria-label="Filter by category"><option value="">All</option>
{''.join(f'<option>{c}</option>' for c in cats)}</select>
<span id="count" role="status" aria-live="polite" style="align-self:center;font-weight:700"></span>
</div>
<main class="grid" id="grid">
{cards}
</main>
<footer>MIT licensed, original code, anonymised. Data lives in each browser's
localStorage — export regularly. See README.md for honest limits per app.</footer>
</div>
<script>
const q=document.getElementById('q'),cat=document.getElementById('cat'),
cards=[...document.querySelectorAll('.card')],count=document.getElementById('count');
function filter(){{const needle=q.value.toLowerCase(),c=cat.value.toLowerCase();let n=0;
 for(const card of cards){{const show=(!needle||card.dataset.search.includes(needle))
  &&(!c||card.dataset.search.includes(c));
  card.style.display=show?'':'none';if(show)n++}}
 count.textContent=n+' / 40 apps'}}
q.addEventListener('input',filter);cat.addEventListener('change',filter);filter();
</script></body></html>
"""
with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as f:
    f.write(index)

rows = "\n".join(
    f"| {m['n']} | [{m['name']}]({m['file']}) | {m['category']} | {m['tagline']} |"
    for m in manifest)
limits = "\n".join(f"- **{m['name']}** — {m['limits']}" for m in manifest)
readme = f"""# Wave 2 — Create · Learn · Work

40 free, MIT-licensed, anonymised single-file web apps. Each app is one
self-contained HTML file: no build step, no CDN, no account, no tracking.
Open `index.html` for the searchable catalogue, or open any file in `apps/`
directly from disk (`file://`) — everything works offline.

## How to use

1. Download this folder (or a single app file).
2. Open `index.html` in any modern browser and click an app.
3. Your data is stored in that browser's `localStorage` (one key per app).
   Use **Export JSON** inside each app to back up or move data; **Import**
   restores it. Clearing browser data erases local data — export first.

Every app is responsive (phone-first), keyboard accessible (visible focus,
labels, skip link, 44px touch targets), and includes sample data so the core
flow can be tried immediately.

## Optional online features (off by default, click-to-run)

Only two apps can touch the network, only when you press their lookup
button, and each degrades gracefully offline:

- **GeoAtlas** — Wikipedia API (free, no key, CORS via
  `origin=*`).
- **ReadingShelf** — Open Library search (free, no key; please keep it to
  occasional searches, ~1 request/second polite use).

Open-Meteo was evaluated and deliberately **not** bundled: its free tier is
non-commercial only, which would restrict reuse of this MIT pack. REST
Countries was skipped in favour of a built-in offline dataset.

## The 40 apps

| # | App | Category | What it does |
|---|-----|----------|--------------|
{rows}

## Honest limits

These are local-first tools, not cloud services: no sync, no accounts, no
multi-user collaboration, no payments. Per app:

{limits}

## Development

Apps are generated from original modules in `tools/` (shared shell +
one distinct business-logic module per app):

```bash
python3 tools/build.py   # regenerate apps/, index.html, manifest.json, README.md
node tools/test.mjs      # logic/structure/offline tests (1083 checks)
node tools/test-dom.mjs  # DOM smoke: render + action + persistence, 40/40
```

## Licence

MIT. Use, copy, modify and redistribute freely, including commercially
(the optional third-party APIs keep their own terms, noted above).
"""
with open(os.path.join(ROOT, "README.md"), "w", encoding="utf-8") as f:
    f.write(readme)
with open(os.path.join(ROOT, "LICENSE"), "w", encoding="utf-8") as f:
    f.write("""MIT License

Copyright (c) 2026 Wave 2 contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
""")
total = sum(m["bytes"] for m in manifest)
print(f"Built {len(manifest)} apps, total {total//1024} KB, "
      f"avg {total//len(manifest)//1024} KB/app")
for m in manifest:
    print(f"{m['n']:02d} {m['slug']:24s} {m['bytes']//1024:3d} KB")
