#!/usr/bin/env python3
"""Wave 2 generator framework. MIT, original code, no dependencies."""
import html, json, os

ROOT = os.path.join(os.path.dirname(__file__), "..")
APPS_DIR = os.path.join(ROOT, "apps")

# (bg, surface, ink, muted, accent, on_accent, line)
THEMES = [
 ("#f7f3ea","#fffdf7","#23201a","#6b6355","#9a3b26","#ffffff","#e3dac8"),
 ("#101418","#1a2129","#eef2f5","#a7b3bd","#ffb454","#1a1206","#2c3742"),
 ("#eef4f1","#ffffff","#17352b","#5c7268","#0e7c61","#ffffff","#d3e2da"),
 ("#fdf0f3","#ffffff","#3d1d2b","#7d5a6a","#c2185b","#ffffff","#f3d3de"),
 ("#eef1fb","#ffffff","#1c2340","#5b648a","#3b4fd8","#ffffff","#d5dbf2"),
 ("#171321","#241c38","#f1ecff","#b3a8d6","#8b7cf6","#171321","#3a2f5c"),
 ("#fff8e6","#fffdf5","#3a2c07","#7a6a3d","#b7791f","#241a02","#efe0b8"),
 ("#e8f4f8","#ffffff","#10333f","#52707c","#0277bd","#ffffff","#c8e2ec"),
 ("#f3efe9","#ffffff","#2b2118","#75665a","#6d4c2f","#ffffff","#e0d5c8"),
 ("#0f1f1a","#18302a","#e6f4ee","#9dbfb2","#34d399","#06231a","#27493f"),
 ("#fafafa","#ffffff","#171717","#5f5f5f","#111111","#ffffff","#e2e2e2"),
 ("#fff1e6","#fffaf5","#40220d","#85624c","#e65100","#2b1400","#f5d9c2"),
 ("#e9f7ee","#ffffff","#14351f","#58755f","#1b8a43","#ffffff","#cde8d4"),
 ("#1c1917","#292524","#fafaf9","#b8aea6","#f59e0b","#1c1206","#44403c"),
 ("#f0f7ff","#ffffff","#12283f","#55708c","#1565d8","#ffffff","#cfdff2"),
 ("#fdf4ff","#ffffff","#3b103f","#7c5a80","#a21caf","#ffffff","#eed3f2"),
 ("#f7fee7","#ffffff","#26330c","#66744a","#4d7c0f","#ffffff","#e0ecc2"),
 ("#111827","#1f2937","#f9fafb","#aab4c2","#38bdf8","#082f49","#374151"),
 ("#fff7ed","#ffffff","#431407","#8a5a44","#a93a0a","#ffffff","#fed7aa"),
 ("#ecfeff","#ffffff","#083344","#4d7282","#0e7490","#ffffff","#c3e8ef"),
]
FONTS = [
 "Georgia,'Times New Roman',serif",
 "system-ui,-apple-system,'Segoe UI',sans-serif",
 "'Trebuchet MS',system-ui,sans-serif",
 "Verdana,system-ui,sans-serif",
 "'Palatino Linotype',Palatino,Georgia,serif",
 "ui-monospace,'SF Mono',Menlo,Consolas,monospace",
 "'Avenir Next',system-ui,sans-serif",
 "Charter,Georgia,serif",
]
LAYOUTS = ["top","side","center","rail"]

CSS = """
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font-family:var(--font);line-height:1.5}
a{color:var(--accent)}button,input,select,textarea{font:inherit;color:inherit}
:focus-visible{outline:3px solid var(--accent);outline-offset:2px;border-radius:4px}
.skip{position:absolute;left:-999px}.skip:focus{left:12px;top:12px;background:var(--surface);padding:8px 14px;z-index:9}
.shell{max-width:1180px;margin:0 auto;padding:20px 16px 48px}
header.top{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between;padding:18px 0 14px;border-bottom:2px solid var(--line)}
.brand{display:flex;gap:14px;align-items:center;min-width:0}
.mark{width:52px;height:52px;flex:0 0 52px;background:var(--accent);color:var(--on);display:grid;place-items:center;font-weight:800;font-size:22px;border-radius:var(--radius)}
.mark.diamond{transform:rotate(45deg);border-radius:10px}.mark.diamond span{transform:rotate(-45deg)}
.mark.circle{border-radius:50%}.mark.square{border-radius:4px}
h1{font-size:clamp(26px,4.5vw,40px);line-height:1.05;margin:0;letter-spacing:-.02em}
.tag{color:var(--muted);margin:4px 0 0;max-width:56ch}
.cat{font-size:12px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--accent)}
.toolbar{display:flex;flex-wrap:wrap;gap:8px}
.btn{background:var(--accent);color:var(--on);border:2px solid var(--accent);border-radius:var(--radius);padding:9px 15px;font-weight:700;cursor:pointer;min-height:44px}
.btn:hover{filter:brightness(1.08)}.btn.ghost{background:transparent;color:var(--ink);border-color:var(--line)}
.btn.small{padding:6px 11px;min-height:38px;font-size:14px}.btn.danger{background:transparent;color:#c62828;border-color:#e5b4b4}
main{padding-top:20px}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(270px,1fr));gap:16px}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:16px}.grid-side{display:grid;grid-template-columns:340px 1fr;gap:16px;align-items:start}
@media(max-width:820px){.grid2,.grid-side{grid-template-columns:1fr}}
.card{background:var(--surface);border:1px solid var(--line);border-radius:var(--radius);padding:18px;box-shadow:0 1px 3px rgba(0,0,0,.06)}
.card h2{margin:0 0 10px;font-size:19px}.card h3{margin:16px 0 8px;font-size:16px}
label{display:block;font-weight:650;font-size:14px;margin:12px 0 5px}
input[type=text],input[type=number],input[type=date],input[type=email],input[type=search],input[type=time],select,textarea{width:100%;background:var(--bg);border:1px solid var(--line);border-radius:calc(var(--radius)*.7);padding:10px 12px;min-height:44px}
textarea{min-height:110px;resize:vertical}.row{display:flex;gap:8px;flex-wrap:wrap;align-items:center}
.row>*{flex:1}.row>.btn{flex:0 0 auto}
.stat{font-size:30px;font-weight:800;line-height:1.1}.muted{color:var(--muted)}.small{font-size:13px}
.pill{display:inline-block;padding:2px 10px;border:1px solid var(--line);border-radius:999px;font-size:12px;font-weight:700}
table{width:100%;border-collapse:collapse;font-size:14px}th,td{text-align:left;padding:8px 6px;border-bottom:1px solid var(--line);vertical-align:top}
ul.clean{list-style:none;padding:0;margin:0}ul.clean li{padding:9px 0;border-bottom:1px solid var(--line)}
.bar{height:12px;background:var(--bg);border:1px solid var(--line);border-radius:999px;overflow:hidden}
.bar i{display:block;height:100%;background:var(--accent)}
canvas.stage{width:100%;height:auto;background:var(--surface);border:1px solid var(--line);border-radius:var(--radius)}
pre.out{background:var(--bg);border:1px solid var(--line);border-radius:calc(var(--radius)*.7);padding:12px;overflow:auto;white-space:pre-wrap;word-break:break-word;font-size:13px}
footer{margin-top:28px;color:var(--muted);font-size:13px;border-top:1px solid var(--line);padding-top:14px}
.toast{position:fixed;left:50%;bottom:22px;transform:translateX(-50%) translateY(80px);background:var(--ink);color:var(--bg);padding:11px 18px;border-radius:999px;font-weight:700;transition:transform .25s;z-index:20;max-width:92vw;text-align:center}
.toast.show{transform:translateX(-50%)}
body.layout-side .shell{max-width:1240px}body.layout-center .shell{max-width:880px}
body.layout-center header.top{flex-direction:column;text-align:center;justify-content:center}
body.layout-center .brand{flex-direction:column;text-align:center}
@media print{.toolbar,.no-print{display:none!important}body{background:#fff}.card{box-shadow:none;break-inside:avoid}}
@media(prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}}
"""

HELPERS = r"""
const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
const esc=s=>String(s??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const uid=()=>Date.now().toString(36)+Math.random().toString(36).slice(2,7);
const fmt=(n,d=2)=>Number(n||0).toLocaleString(undefined,{maximumFractionDigits:d});
let S; try{S=JSON.parse(localStorage.getItem(KEY))||Core.sample()}catch(e){S=Core.sample()}
if(!S||typeof S!=="object")S=Core.sample();
function save(){try{localStorage.setItem(KEY,JSON.stringify(S))}catch(e){toast("Storage full — export your data")}}
function toast(m){const t=$("#toast");t.textContent=m;t.classList.add("show");clearTimeout(t._h);t._h=setTimeout(()=>t.classList.remove("show"),2600)}
function download(name,text,type="application/json"){const a=document.createElement("a");a.href=URL.createObjectURL(new Blob([text],{type}));a.download=name;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),800)}
$("#btn-export").onclick=()=>download(KEY+".json",JSON.stringify(S,null,2));
$("#btn-import").onclick=()=>$("#file-import").click();
$("#file-import").onchange=e=>{const f=e.target.files[0];if(!f)return;f.text().then(t=>{try{const d=JSON.parse(t);if(!d||typeof d!=="object")throw 0;S=d;save();render();toast("Imported ✓")}catch(_){toast("Invalid JSON file")}})};
$("#btn-reset").onclick=()=>{if(confirm("Reset this app to its sample data?")){S=Core.sample();save();render();toast("Reset done")}};
document.addEventListener("keydown",e=>{if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==="s"){e.preventDefault();save();toast("Saved locally ✓")}});
"""

def render_app(app, idx):
    bg, surface, ink, muted, accent, on, line = THEMES[idx % len(THEMES)]
    font = FONTS[idx % len(FONTS)]
    radius = [18, 6, 26, 10, 14, 4][idx % 6]
    layout = LAYOUTS[idx % len(LAYOUTS)]
    mark_cls = ["", "circle", "square", "diamond"][idx % 4]
    initials = "".join(w[0] for w in app["name"].split()[:2]).upper()
    feats = "".join(f"<li>{html.escape(f)}</li>" for f in app["features"])
    doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{html.escape(app['tagline'])}">
<title>{html.escape(app['name'])} — free, offline, local-first</title>
<style>:root{{--bg:{bg};--surface:{surface};--ink:{ink};--muted:{muted};--accent:{accent};--on:{on};--line:{line};--font:{font};--radius:{radius}px}}{CSS}{app.get('css','')}</style>
</head>
<body class="layout-{layout}">
<a class="skip" href="#main">Skip to main content</a>
<div class="shell">
<header class="top">
  <div class="brand">
    <div class="mark {mark_cls}" aria-hidden="true"><span>{initials}</span></div>
    <div><div class="cat">{html.escape(app['category'])} · Wave 2</div>
    <h1>{html.escape(app['name'])}</h1><p class="tag">{html.escape(app['tagline'])}</p></div>
  </div>
  <nav class="toolbar" aria-label="Data tools">
    <button class="btn ghost" id="btn-export" type="button">Export JSON</button>
    <button class="btn ghost" id="btn-import" type="button">Import</button>
    <input type="file" id="file-import" accept="application/json" hidden aria-label="Import JSON file">
    <button class="btn ghost" id="btn-reset" type="button">Reset</button>
  </nav>
</header>
<main id="main">
{app['body']}
<section class="card" style="margin-top:16px" aria-labelledby="about-h">
  <h2 id="about-h">What this app really does</h2>
  <div class="grid2"><ul class="clean">{feats}</ul>
  <div><p class="muted">{html.escape(app['limits'])}</p>
  <p class="small muted">Free &amp; open source (MIT). Works offline from a single file (<code>file://</code>).
  Your data never leaves this browser: it is kept in <code>localStorage</code> under
  <code>{app['slug']}-v1</code>. Export regularly — clearing browser data erases it. Press Ctrl/Cmd+S to save.</p></div></div>
</section>
</main>
<footer>{html.escape(app['name'])} · single-file local-first app · no account, no tracking, no paid tier.</footer>
</div>
<div class="toast" id="toast" role="status" aria-live="polite"></div>
<script>
"use strict";
const KEY="{app['slug']}-v1";
const Core=(()=>{{
{app['core']}
}})();
if(typeof module!=="undefined")module.exports=Core;
if(typeof document!=="undefined"){{
{HELPERS}
{app['init']}
render();
}}
</script>
</body>
</html>
"""
    return doc

def build(apps):
    os.makedirs(APPS_DIR, exist_ok=True)
    manifest = []
    for i, app in enumerate(apps):
        doc = render_app(app, i)
        fname = f"{i+1:02d}-{app['slug']}.html"
        with open(os.path.join(APPS_DIR, fname), "w", encoding="utf-8") as f:
            f.write(doc)
        manifest.append({
            "n": i+1, "slug": app["slug"], "name": app["name"], "category": app["category"],
            "tagline": app["tagline"], "features": app["features"], "limits": app["limits"],
            "file": "apps/" + fname, "bytes": len(doc.encode()),
            "storage_key": app["slug"] + "-v1",
            "optional_api": app.get("api"),
        })
    with open(os.path.join(ROOT, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump({"wave": 2, "theme": "Create · Learn · Work", "license": "MIT",
                   "count": len(manifest), "apps": manifest}, f, indent=2, ensure_ascii=False)
    return manifest
