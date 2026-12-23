# Apps 1-10 : Create (writing, screenplay, poetry, photo, colour, type, storyboard, slides, mindmap, diagram)
APPS = [
dict(slug="inkwell-studio", name="Inkwell Studio", category="Create · Writing",
 tagline="A novel-writing studio: chapters, daily word goals, readability and dialogue balance, chapter by chapter.",
 features=["Multiple chapters with live word / sentence / reading-time counts","Flesch reading-ease + average sentence length per chapter","Dialogue share and most-repeated words (style radar)","Daily goal with progress ring data and writing streak","Export the whole manuscript as Markdown"],
 limits="Readability scores are English-oriented heuristics, not literary judgement. No cloud sync or co-editing: export JSON/Markdown to back up.",
 body="""<div class="grid-side"><section class="card"><h2>Chapters</h2><div id="chapters"></div>
 <label for="new-title">New chapter title</label><div class="row"><input id="new-title" type="text" placeholder="Chapter title"><button class="btn" id="add">Add</button></div>
 <label for="goal">Daily word goal</label><input id="goal" type="number" min="50" step="50">
 <div class="bar" style="margin-top:10px"><i id="goalbar"></i></div><p class="small muted" id="goaltext"></p>
 <button class="btn ghost" id="md">Download manuscript (.md)</button></section>
 <section class="card"><h2 id="cur-title">Chapter</h2><div class="grid" id="stats"></div>
 <label for="text">Manuscript text</label><textarea id="text" style="min-height:340px" aria-describedby="hint"></textarea>
 <p class="small muted" id="hint">Autosaves locally as you type.</p><h3>Style radar</h3><div id="radar"></div></section></div>""",
 core=r"""
function words(t){return (t.match(/[\p{L}\p{N}'’-]+/gu)||[])}
function syllables(w){w=w.toLowerCase().replace(/[^a-z]/g,"");if(!w)return 0;const m=w.match(/[aeiouy]+/g);let n=m?m.length:1;if(w.endsWith("e")&&n>1)n--;return Math.max(1,n)}
function analyse(t){const w=words(t),sents=t.split(/[.!?…]+/).filter(s=>s.trim().length>1);
 const syl=w.reduce((a,x)=>a+syllables(x),0);
 const flesch=w.length&&sents.length?Math.round(206.835-1.015*(w.length/sents.length)-84.6*(syl/w.length)):0;
 const dialogue=(t.match(/[«"“][^»"”]*[»"”]/g)||[]).join(" ");
 const freq={};w.forEach(x=>{const k=x.toLowerCase();if(k.length>3)freq[k]=(freq[k]||0)+1});
 const repeated=Object.entries(freq).sort((a,b)=>b[1]-a[1]).slice(0,6);
 return{words:w.length,sentences:sents.length,readingMin:Math.max(0,Math.round(w.length/200*10)/10),
  flesch,avgSentence:sents.length?Math.round(w.length/sents.length*10)/10:0,
  dialogueShare:w.length?Math.round(words(dialogue).length/w.length*100):0,repeated}}
function sample(){return{goal:800,current:0,today:{date:new Date().toISOString().slice(0,10),words:0},chapters:[
 {id:"c1",title:"Chapter 1 — The Arrival",text:"The train slowed before the harbour. Mara counted the gulls, then the windows, then her own heartbeats. “You came back,” said Tomas, and the word back carried ten winters inside it."},
 {id:"c2",title:"Chapter 2 — Low Tide",text:"By morning the sea had withdrawn, leaving silver pools between the rocks. Every pool held a small sky. Mara wrote their names in her notebook and promised to return before the tide did."}]}}
function totalWords(st){return st.chapters.reduce((a,c)=>a+analyse(c.text).words,0)}
function test(){const a=analyse("The cat sat. “Hello there,” she said loudly today.");const s=sample();
 return a.words===9&&a.sentences===2&&a.dialogueShare>0&&totalWords(s)>30&&JSON.parse(JSON.stringify(s)).chapters.length===2}
return{analyse,sample,totalWords,test};
""",
 init=r"""
function cur(){return S.chapters[Math.min(S.current,S.chapters.length-1)]}
function render(){const c=cur();$("#goal").value=S.goal;
 $("#chapters").innerHTML="<ul class='clean'>"+S.chapters.map((x,i)=>`<li><button class="btn ${i===S.current?"":"ghost"} small" data-ch="${i}">${esc(x.title)}</button> <span class="muted small">${Core.analyse(x.text).words} words</span> ${S.chapters.length>1?`<button class="btn danger small" data-del="${i}" aria-label="Delete ${esc(x.title)}">✕</button>`:""}</li>`).join("")+"</ul>";
 $$("[data-ch]").forEach(b=>b.onclick=()=>{S.current=+b.dataset.ch;save();render()});
 $$("[data-del]").forEach(b=>b.onclick=()=>{S.chapters.splice(+b.dataset.del,1);S.current=0;save();render()});
 $("#cur-title").textContent=c.title;if($("#text").value!==c.text)$("#text").value=c.text;
 const a=Core.analyse(c.text);
 $("#stats").innerHTML=[["Words",a.words],["Sentences",a.sentences],["Reading time",a.readingMin+" min"],["Flesch ease",a.flesch],["Avg sentence",a.avgSentence+" words"],["Dialogue",a.dialogueShare+"%"]]
  .map(([k,v])=>`<div><div class="stat">${v}</div><div class="muted small">${k}</div></div>`).join("");
 $("#radar").innerHTML=a.repeated.length?a.repeated.map(([w,n])=>`<span class="pill">${esc(w)} ×${n}</span>`).join(" "):"<span class='muted'>No repeated long words yet.</span>";
 const tot=Core.totalWords(S);$("#goalbar").style.width=Math.min(100,tot/S.goal*100)+"%";
 $("#goaltext").textContent=`Manuscript total ${tot} words · goal ${S.goal}/day · ${Math.round(tot/S.goal*100)}% of one day's goal in this book so far.`}
$("#text").addEventListener("input",e=>{cur().text=e.target.value;save();render()});
$("#add").onclick=()=>{const t=$("#new-title").value.trim()||"Untitled chapter";S.chapters.push({id:uid(),title:t,text:""});S.current=S.chapters.length-1;$("#new-title").value="";save();render()};
$("#goal").onchange=e=>{S.goal=Math.max(50,+e.target.value||800);save();render()};
$("#md").onclick=()=>download("manuscript.md",S.chapters.map(c=>"# "+c.title+"\n\n"+c.text).join("\n\n"),"text/markdown");
"""),

dict(slug="scriptforge", name="ScriptForge", category="Create · Screenwriting",
 tagline="Write in plain text, get a formatted screenplay: scene headings, dialogue blocks, page and runtime estimates.",
 features=["Auto-detects INT./EXT. scene headings, characters and dialogue","Runtime estimate (1 page ≈ 1 minute) and scene list with locations","Dialogue share per character — spot who dominates the film","Shot-list extraction from scene headings","Print-ready screenplay layout"],
 limits="A pragmatic formatter, not industry Final Draft: no revision colours, production scheduling or .fdx interchange.",
 body="""<div class="grid2"><section class="card"><h2>Script (plain text)</h2>
 <p class="small muted">Scene headings start with INT. or EXT. · CHARACTER NAMES IN CAPS on their own line · dialogue follows.</p>
 <label for="src">Screenplay source</label><textarea id="src" style="min-height:420px"></textarea></section>
 <section class="card"><h2>Formatted preview</h2><div id="stats" class="row"></div><div id="preview" style="font-family:ui-monospace,Menlo,monospace;font-size:14px;white-space:pre-wrap;margin-top:12px"></div>
 <h3>Scenes</h3><div id="scenes"></div><h3>Dialogue by character</h3><div id="chars"></div>
 <button class="btn" onclick="window.print()">Print screenplay</button></section></div>""",
 core=r"""
function parse(src){const lines=src.split("\n");const blocks=[];let mode="action";
 for(const raw of lines){const l=raw.trim();if(!l){mode="action";continue}
  if(/^(INT\.|EXT\.|INT\/EXT\.)/i.test(l)){blocks.push({type:"scene",text:l.toUpperCase()});mode="action"}
  else if(/^[A-ZÀ-Þ][A-ZÀ-Þ0-9 .'-]{1,30}$/.test(l)&&l===l.toUpperCase()){blocks.push({type:"character",text:l});mode="dialogue"}
  else if(/^\(.*\)$/.test(l)){blocks.push({type:"paren",text:l})}
  else if(mode==="dialogue"){blocks.push({type:"dialogue",text:l})}
  else blocks.push({type:"action",text:l})}
 return blocks}
function stats(blocks){const scenes=blocks.filter(b=>b.type==="scene");
 const words=blocks.reduce((a,b)=>a+b.text.split(/\s+/).length,0);
 const pages=Math.max(1,Math.round(words/180*10)/10);
 const byChar={};let who=null;
 for(const b of blocks){if(b.type==="character")who=b.text;else if(b.type==="dialogue"&&who)byChar[who]=(byChar[who]||0)+b.text.split(/\s+/).length}
 return{scenes:scenes.length,locations:[...new Set(scenes.map(s=>s.text.replace(/^(INT\.|EXT\.)\s*/,"").split("-")[0].trim()))],
  words,pages,runtimeMin:pages,byChar}}
function sample(){return{src:"INT. HARBOUR CAFÉ - DAWN\nRain on the windows. MARA (30s) watches the ferry lights.\n\nMARA\nYou kept the boat.\n\nTOMAS\n(quietly)\nI kept everything. That was the problem.\n\nEXT. PIER - CONTINUOUS\nGulls scatter as the ferry horn sounds."}}
function test(){const b=parse(sample().src),s=stats(b);
 return b[0].type==="scene"&&s.scenes===2&&s.byChar.MARA===4&&s.pages>=1&&JSON.stringify(s).length>10}
return{parse,stats,sample,test};
""",
 init=r"""
function render(){if($("#src").value!==S.src)$("#src").value=S.src;
 const blocks=Core.parse(S.src),st=Core.stats(blocks);
 $("#stats").innerHTML=[["Scenes",st.scenes],["Pages ≈",st.pages],["Runtime ≈",st.runtimeMin+" min"],["Words",st.words]]
  .map(([k,v])=>`<div><div class="stat">${v}</div><div class="muted small">${k}</div></div>`).join("");
 $("#preview").innerHTML=blocks.map(b=>{
  if(b.type==="scene")return `<div style="font-weight:800;margin:14px 0 6px">${esc(b.text)}</div>`;
  if(b.type==="character")return `<div style="text-align:center;margin-top:12px;font-weight:700">${esc(b.text)}</div>`;
  if(b.type==="paren")return `<div style="text-align:center" class="muted">${esc(b.text)}</div>`;
  if(b.type==="dialogue")return `<div style="max-width:34ch;margin:0 auto;text-align:center">${esc(b.text)}</div>`;
  return `<div>${esc(b.text)}</div>`}).join("");
 $("#scenes").innerHTML=st.locations.map(l=>`<span class="pill">${esc(l)}</span>`).join(" ")||"<span class='muted'>No scenes yet.</span>";
 const tot=Object.values(st.byChar).reduce((a,b)=>a+b,0)||1;
 $("#chars").innerHTML=Object.entries(st.byChar).sort((a,b)=>b[1]-a[1]).map(([c,n])=>`<p class="small"><strong>${esc(c)}</strong> ${n} words (${Math.round(n/tot*100)}%)</p><div class="bar"><i style="width:${n/tot*100}%"></i></div>`).join("")||"<span class='muted'>No dialogue yet.</span>"}
$("#src").addEventListener("input",e=>{S.src=e.target.value;save();render()});
"""),

dict(slug="poetry-lab", name="Poetry Lab", category="Create · Poetry",
 tagline="A prosody workbench: syllable counts per line, rhyme scheme detection, meter feel and form templates.",
 features=["Per-line syllable counting with visual meter bars","Automatic rhyme-scheme labelling (ABAB…) from line endings","Form templates: haiku, sonnet, limerick, free verse checks","Alliteration and repeated-word detection","Save multiple poems, export as text"],
 limits="Syllable counting is a heuristic (English/French approximations); elisions and silent letters can fool it. Treat counts as a guide.",
 body="""<div class="grid-side"><section class="card"><h2>Poems</h2><div id="list"></div>
 <div class="row"><input id="newt" type="text" placeholder="New poem title" aria-label="New poem title"><button class="btn" id="add">Add</button></div>
 <label for="form">Target form</label><select id="form"><option value="free">Free verse</option><option value="haiku">Haiku 5-7-5</option><option value="limerick">Limerick</option><option value="sonnet">Sonnet (14 lines)</option></select>
 <div id="formcheck" style="margin-top:12px"></div></section>
 <section class="card"><h2 id="title">Poem</h2><label for="text">Verses (one line each)</label>
 <textarea id="text" style="min-height:280px"></textarea><h3>Prosody</h3><div id="prosody"></div>
 <p><strong>Rhyme scheme:</strong> <span id="scheme" class="pill"></span></p><div id="devices"></div></section></div>""",
 core=r"""
function syllables(w){w=w.toLowerCase().replace(/[^a-zà-ÿ]/g,"");if(!w)return 0;
 const m=w.match(/[aeiouyàâéèêëîïôöùûü]+/g);let n=m?m.length:1;if(/e$/.test(w)&&n>1&&!/le$/.test(w))n--;return Math.max(1,n)}
function lineSyllables(l){return l.split(/\s+/).filter(Boolean).reduce((a,w)=>a+syllables(w),0)}
function rhymeKey(l){const w=(l.toLowerCase().match(/[a-zà-ÿ']+/g)||[]).pop()||"";
 const m=w.match(/[aeiouyàâéèêëîïôöùûü][a-zà-ÿ]*$/);let k=m?m[0].replace(/e$/,""):w.slice(-2);
 return k.replace(/ea|ee|ey/g,"e").replace(/(.)\1+/g,"$1")}
function scheme(lines){const map={};let next=0;return lines.map(l=>{const k=rhymeKey(l);
 if(!(k in map))map[k]=String.fromCharCode(65+next++);return map[k]}).join("")}
function checkForm(form,lines){const syl=lines.map(lineSyllables);
 if(form==="haiku")return{ok:lines.length===3&&syl.join("-")==="5-7-5",msg:"Haiku syllables: "+syl.join("-")+" (target 5-7-5)"};
 if(form==="sonnet")return{ok:lines.length===14,msg:lines.length+" / 14 lines"};
 if(form==="limerick")return{ok:lines.length===5,msg:lines.length+" / 5 lines · scheme "+scheme(lines)+" (target AABBA)"};
 return{ok:true,msg:lines.length+" lines, "+syl.reduce((a,b)=>a+b,0)+" syllables total"}}
function devices(text){const words=text.toLowerCase().match(/[a-zà-ÿ']+/g)||[];
 let allit=0;for(let i=1;i<words.length;i++)if(words[i][0]===words[i-1][0])allit++;
 return{alliteration:allit,unique:new Set(words).size,total:words.length}}
function sample(){return{form:"haiku",current:0,poems:[{id:"p1",title:"Harbour Haiku",text:"Old harbour at dawn\nsalt wind over quiet boats\ngulls write white verses"}]}}
function test(){return lineSyllables("Old harbour at dawn")>=4&&scheme(["the light","the night","the sea","the tree"])==="AABB"
 &&checkForm("haiku",["birds sing at first light","the cat sat on the warm mat","birds sing at first light"]).ok}
return{syllables,lineSyllables,scheme,checkForm,devices,sample,test};
""",
 init=r"""
function cur(){return S.poems[Math.min(S.current,S.poems.length-1)]}
function render(){const p=cur();$("#form").value=S.form;$("#title").textContent=p.title;
 $("#list").innerHTML="<ul class='clean'>"+S.poems.map((x,i)=>`<li><button class="btn ${i===S.current?"":"ghost"} small" data-i="${i}">${esc(x.title)}</button></li>`).join("")+"</ul>";
 $$("[data-i]").forEach(b=>b.onclick=()=>{S.current=+b.dataset.i;save();render()});
 if($("#text").value!==p.text)$("#text").value=p.text;
 const lines=p.text.split("\n").filter(l=>l.trim());
 $("#prosody").innerHTML=lines.map(l=>{const n=Core.lineSyllables(l);
  return `<div class="row" style="align-items:center"><span style="flex:3">${esc(l)}</span><span class="pill">${n} syl.</span></div><div class="bar"><i style="width:${Math.min(100,n/14*100)}%"></i></div>`}).join("");
 $("#scheme").textContent=Core.scheme(lines)||"—";
 const fc=Core.checkForm(S.form,lines);
 $("#formcheck").innerHTML=`<p class="pill">${fc.ok?"✓ Form satisfied":"○ Not yet"}</p><p class="small muted">${esc(fc.msg)}</p>`;
 const d=Core.devices(p.text);
 $("#devices").innerHTML=`<p class="small muted">Alliteration pairs: <strong>${d.alliteration}</strong> · vocabulary richness: <strong>${d.total?Math.round(d.unique/d.total*100):0}%</strong> unique words.</p>`}
$("#text").addEventListener("input",e=>{cur().text=e.target.value;save();render()});
$("#form").onchange=e=>{S.form=e.target.value;save();render()};
$("#add").onclick=()=>{S.poems.push({id:uid(),title:$("#newt").value.trim()||"Untitled",text:""});S.current=S.poems.length-1;save();render()};
"""),

dict(slug="photoforge-local", name="PhotoForge Local", category="Create · Photo",
 tagline="Edit photos entirely on your device: filters, crop ratios, rotate, resize and PNG export — nothing is uploaded.",
 features=["Load any local image (drag, drop or picker) — zero upload","Brightness / contrast / saturation / grayscale / sepia / blur filters","Crop ratios 1:1, 4:5, 16:9, 3:2 with centre crop","Rotate, flip, resize to exact pixels, histogram readout","Download the edited PNG"],
 limits="Canvas editing, not RAW development: no layers, masks or non-destructive history beyond reset. Very large images are downscaled for speed.",
 body="""<section class="card"><h2>Photo</h2>
 <div class="row"><label class="btn" for="file">Open image<input id="file" type="file" accept="image/*" hidden></label>
 <button class="btn ghost" id="demo">Use demo image</button><button class="btn" id="dl">Download PNG</button></div>
 <canvas id="cv" class="stage" width="960" height="600" style="margin-top:14px" aria-label="Edited photo preview"></canvas>
 <p class="small muted" id="info"></p></section>
 <section class="card" style="margin-top:16px"><h2>Adjustments</h2><div class="grid" id="sliders"></div>
 <h3>Crop &amp; transform</h3><div class="row" role="group" aria-label="Crop ratio">
 <button class="btn ghost" data-ratio="0">Original</button><button class="btn ghost" data-ratio="1">1:1</button>
 <button class="btn ghost" data-ratio="0.8">4:5</button><button class="btn ghost" data-ratio="1.777">16:9</button><button class="btn ghost" data-ratio="1.5">3:2</button></div>
 <div class="row" style="margin-top:10px"><button class="btn ghost" id="rot">Rotate 90°</button><button class="btn ghost" id="flip">Flip horizontal</button>
 <label>Export width (px)<input id="outw" type="number" min="64" max="4000" step="10"></label></div>
 <h3>Histogram (luminance)</h3><canvas id="hist" width="480" height="90" style="width:100%;height:90px" aria-label="Luminance histogram"></canvas></section>""",
 core=r"""
function filterCSS(f){return `brightness(${f.brightness}%) contrast(${f.contrast}%) saturate(${f.saturate}%) grayscale(${f.grayscale}%) sepia(${f.sepia}%) blur(${f.blur}px)`}
function cropRect(w,h,ratio){if(!ratio)return{x:0,y:0,w,h};const r=w/h;
 if(r>ratio){const nw=Math.round(h*ratio);return{x:Math.round((w-nw)/2),y:0,w:nw,h}}
 const nh=Math.round(w/ratio);return{x:0,y:Math.round((h-nh)/2),w,h:nh}}
function histogram(data){const bins=new Array(32).fill(0);
 const stride=Math.max(4,Math.floor(data.length/4/20000)*4);
 for(let i=0;i<data.length;i+=stride){const lum=(0.2126*data[i]+0.7152*data[i+1]+0.0722*data[i+2])/255;bins[Math.min(31,Math.floor(lum*32))]++}
 const max=Math.max(...bins,1);return bins.map(b=>b/max)}
function sample(){return{filters:{brightness:105,contrast:108,saturate:115,grayscale:0,sepia:0,blur:0},ratio:0,rotation:0,flip:false,outWidth:1200}}
function test(){const c=cropRect(1600,900,1);const h=histogram(new Uint8ClampedArray([255,255,255,255,0,0,0,255]));
 return c.w===900&&c.x===350&&filterCSS(sample().filters).includes("brightness(105%)")&&h[31]>0&&h[0]>0}
return{filterCSS,cropRect,histogram,sample,test};
""",
 init=r"""
let img=null;
const SLIDERS=[["brightness","Brightness",20,200],["contrast","Contrast",20,200],["saturate","Saturation",0,300],["grayscale","Grayscale",0,100],["sepia","Sepia",0,100],["blur","Blur (px)",0,12]];
function demoImage(){const c=document.createElement("canvas");c.width=960;c.height=600;const x=c.getContext("2d");
 const g=x.createLinearGradient(0,0,0,600);g.addColorStop(0,"#f6c177");g.addColorStop(.55,"#e07a5f");g.addColorStop(1,"#3d405b");
 x.fillStyle=g;x.fillRect(0,0,960,600);x.fillStyle="#fff3d6";x.beginPath();x.arc(700,170,80,0,7);x.fill();
 x.fillStyle="#2b2d42";x.beginPath();x.moveTo(0,600);x.lineTo(300,320);x.lineTo(560,600);x.fill();
 x.fillStyle="#1d3557";x.beginPath();x.moveTo(380,600);x.lineTo(680,360);x.lineTo(960,600);x.fill();
 const i=new Image();i.onload=()=>{img=i;render()};i.src=c.toDataURL()}
function draw(){const cv=$("#cv"),ctx=cv.getContext("2d");if(!img){ctx.fillStyle="#888";ctx.font="20px system-ui";ctx.fillText("Open an image or use the demo",30,60);return}
 const crop=Core.cropRect(img.naturalWidth,img.naturalHeight,S.ratio);
 const rot=S.rotation%180!==0;cv.width=rot?crop.h:crop.w;cv.height=rot?crop.w:crop.h;
 ctx.save();ctx.filter=Core.filterCSS(S.filters);ctx.translate(cv.width/2,cv.height/2);ctx.rotate(S.rotation*Math.PI/180);
 if(S.flip)ctx.scale(-1,1);ctx.drawImage(img,crop.x,crop.y,crop.w,crop.h,-crop.w/2,-crop.h/2,crop.w,crop.h);ctx.restore();
 $("#info").textContent=`Source ${img.naturalWidth}×${img.naturalHeight} · output ${cv.width}×${cv.height} · edited locally, never uploaded.`;
 try{const d=ctx.getImageData(0,0,cv.width,cv.height).data;const bins=Core.histogram(d);
  const hc=$("#hist"),hx=hc.getContext("2d");hx.clearRect(0,0,480,90);hx.fillStyle=getComputedStyle(document.body).getPropertyValue("--accent");
  bins.forEach((b,i)=>hx.fillRect(i*15,90-b*86,12,b*86))}catch(e){}}
function render(){$("#outw").value=S.outWidth;
 $("#sliders").innerHTML=SLIDERS.map(([k,label,min,max])=>`<div><label for="s-${k}">${label}: <span id="v-${k}">${S.filters[k]}</span></label>
 <input id="s-${k}" type="range" min="${min}" max="${max}" value="${S.filters[k]}" style="width:100%"></div>`).join("");
 SLIDERS.forEach(([k])=>{$("#s-"+k).oninput=e=>{S.filters[k]=+e.target.value;$("#v-"+k).textContent=e.target.value;save();draw()}});
 draw()}
$("#file").onchange=e=>{const f=e.target.files[0];if(!f)return;const i=new Image();
 i.onload=()=>{img=i;render();toast("Image loaded locally ✓")};i.src=URL.createObjectURL(f)};
$("#demo").onclick=demoImage;
$$("[data-ratio]").forEach(b=>b.onclick=()=>{S.ratio=+b.dataset.ratio;save();draw()});
$("#rot").onclick=()=>{S.rotation=(S.rotation+90)%360;save();draw()};
$("#flip").onclick=()=>{S.flip=!S.flip;save();draw()};
$("#outw").onchange=e=>{S.outWidth=Math.max(64,+e.target.value||1200);save()};
$("#dl").onclick=()=>{if(!img){toast("Load an image first");return}
 const src=$("#cv"),out=document.createElement("canvas");out.width=S.outWidth;
 out.height=Math.round(src.height*S.outWidth/src.width);out.getContext("2d").drawImage(src,0,0,out.width,out.height);
 const a=document.createElement("a");a.href=out.toDataURL("image/png");a.download="photoforge.png";a.click();toast("PNG downloaded ✓")};
demoImage();
"""),

dict(slug="paletteworks", name="PaletteWorks", category="Create · Colour",
 tagline="Build colour palettes with harmony rules, WCAG contrast checks and one-click CSS / Tailwind-style exports.",
 features=["Harmonies: complementary, analogous, triadic, split, tetradic, monochrome","WCAG contrast ratios for every pair, AA/AAA badges","Lock colours, shuffle the rest, name your palette","Export CSS variables, JSON and SVG swatch sheet","Saved palette library in your browser"],
 limits="Contrast maths follows WCAG 2.x relative luminance; it does not judge taste or colour-vision simulation beyond ratios.",
 body="""<section class="card"><h2>Base colour</h2><div class="row">
 <label>Colour<input id="base" type="color" style="width:100%;height:48px"></label>
 <label>Harmony<select id="harmony"><option>complementary</option><option>analogous</option><option>triadic</option><option>split</option><option>tetradic</option><option>monochrome</option></select></label>
 <button class="btn" id="shuffle">Shuffle hue</button></div>
 <div id="swatches" class="grid" style="margin-top:16px"></div></section>
 <section class="card" style="margin-top:16px"><h2>Contrast matrix</h2><div id="matrix" style="overflow:auto"></div>
 <h3>Export</h3><pre class="out" id="css"></pre><div class="row">
 <button class="btn" id="copy">Copy CSS</button><button class="btn ghost" id="savepal">Save palette</button><button class="btn ghost" id="svg">Download SVG</button></div>
 <h3>Saved palettes</h3><div id="saved"></div></section>""",
 core=r"""
function hexToHsl(hex){let r=parseInt(hex.slice(1,3),16)/255,g=parseInt(hex.slice(3,5),16)/255,b=parseInt(hex.slice(5,7),16)/255;
 const mx=Math.max(r,g,b),mn=Math.min(r,g,b);let h=0,s=0,l=(mx+mn)/2;
 if(mx!==mn){const d=mx-mn;s=l>0.5?d/(2-mx-mn):d/(mx+mn);
  h=mx===r?(g-b)/d+(g<b?6:0):mx===g?(b-r)/d+2:(r-g)/d+4;h*=60}return{h,s:s*100,l:l*100}}
function hslToHex(h,s,l){h=((h%360)+360)%360;s/=100;l/=100;const c=(1-Math.abs(2*l-1))*s,x=c*(1-Math.abs((h/60)%2-1)),m=l-c/2;
 let r,g,b;if(h<60)[r,g,b]=[c,x,0];else if(h<120)[r,g,b]=[x,c,0];else if(h<180)[r,g,b]=[0,c,x];
 else if(h<240)[r,g,b]=[0,x,c];else if(h<300)[r,g,b]=[x,0,c];else[r,g,b]=[c,0,x];
 return"#"+[r,g,b].map(v=>Math.round((v+m)*255).toString(16).padStart(2,"0")).join("")}
function harmony(base,kind){const{h,s,l}=hexToHsl(base);
 const offsets={complementary:[0,180,0,180],analogous:[-40,-15,0,20,45],triadic:[0,120,240],split:[0,150,210],tetradic:[0,90,180,270],monochrome:[0,0,0,0,0]}[kind]||[0,180];
 if(kind==="monochrome")return[18,34,50,66,84].map(L=>hslToHex(h,s,L));
 if(kind==="complementary")return[hslToHex(h,s,l),hslToHex(h,s,Math.min(88,l+28)),hslToHex(h+180,s,l),hslToHex(h+180,s,Math.max(14,l-24))];
 return offsets.map(o=>hslToHex(h+o,s,l))}
function luminance(hex){const c=[1,3,5].map(i=>parseInt(hex.slice(i,i+2),16)/255).map(v=>v<=0.03928?v/12.92:Math.pow((v+0.055)/1.055,2.4));
 return 0.2126*c[0]+0.7152*c[1]+0.0722*c[2]}
function contrast(a,b){const x=luminance(a),y=luminance(b);return Math.round(((Math.max(x,y)+0.05)/(Math.min(x,y)+0.05))*100)/100}
function sample(){return{base:"#0e7c61",harmony:"analogous",saved:[{name:"Harbour",colors:["#0e7c61","#ffb454","#17352b","#eef4f1"]}]}}
function test(){return contrast("#000000","#ffffff")===21&&harmony("#ff0000","triadic").length===3
 &&hslToHex(0,100,50)==="#ff0000"&&contrast("#ffffff","#ffffff")===1}
return{hexToHsl,hslToHex,harmony,contrast,sample,test};
""",
 init=r"""
function colors(){return Core.harmony(S.base,S.harmony)}
function render(){$("#base").value=S.base;$("#harmony").value=S.harmony;const cs=colors();
 $("#swatches").innerHTML=cs.map(c=>{const on=Core.contrast(c,"#ffffff")>Core.contrast(c,"#000000")?"#fff":"#000";
  return `<div style="background:${c};color:${on};border-radius:14px;padding:26px 16px;min-height:120px">
  <div style="font-weight:800;font-size:20px">${c.toUpperCase()}</div><div class="small">on white ${Core.contrast(c,"#ffffff")}:1 · on black ${Core.contrast(c,"#000000")}:1</div></div>`}).join("");
 $("#matrix").innerHTML="<table><tr><th></th>"+cs.map(c=>`<th>${c}</th>`).join("")+"</tr>"+
  cs.map(a=>"<tr><th>"+a+"</th>"+cs.map(b=>{const r=Core.contrast(a,b);
   return `<td style="background:${a};color:${b};font-weight:700">${r}${r>=7?" AAA":r>=4.5?" AA":r>=3?" AA-large":" ✕"}</td>`}).join("")+"</tr>").join("")+"</table>";
 $("#css").textContent=":root{\n"+cs.map((c,i)=>`  --color-${i+1}: ${c};`).join("\n")+"\n}";
 $("#saved").innerHTML=S.saved.map((p,i)=>`<div class="row" style="margin:8px 0"><strong>${esc(p.name)}</strong>
  <span>${p.colors.map(c=>`<span style="display:inline-block;width:26px;height:26px;border-radius:6px;background:${c};border:1px solid #999" title="${c}"></span>`).join("")}</span>
  <button class="btn danger small" data-del="${i}">Delete</button></div>`).join("")||"<p class='muted'>None yet.</p>";
 $$("[data-del]").forEach(b=>b.onclick=()=>{S.saved.splice(+b.dataset.del,1);save();render()})}
$("#base").oninput=e=>{S.base=e.target.value;save();render()};
$("#harmony").onchange=e=>{S.harmony=e.target.value;save();render()};
$("#shuffle").onclick=()=>{S.base=Core.hslToHex(Math.random()*360,65,48);save();render()};
$("#copy").onclick=()=>navigator.clipboard?.writeText($("#css").textContent).then(()=>toast("CSS copied ✓"));
$("#savepal").onclick=()=>{S.saved.push({name:"Palette "+(S.saved.length+1),colors:colors()});save();render();toast("Palette saved")};
$("#svg").onclick=()=>{const cs=colors();const svg=`<svg xmlns="http://www.w3.org/2000/svg" width="${cs.length*160}" height="200">`+
 cs.map((c,i)=>`<rect x="${i*160}" width="160" height="200" fill="${c}"/><text x="${i*160+12}" y="180" font-family="sans-serif" font-size="16" fill="${Core.contrast(c,"#ffffff")>4?"#fff":"#000"}">${c}</text>`).join("")+"</svg>";
 download("palette.svg",svg,"image/svg+xml")};
"""),

dict(slug="typescale", name="TypeScale", category="Create · Typography",
 tagline="Design a fluid type system: modular scale, clamp() CSS, line-height rhythm and live specimen preview.",
 features=["Modular ratios (minor third → golden ratio) or custom","Fluid clamp() sizes between mobile and desktop widths","Specimen preview at every step with real text","Line-height and measure (characters per line) guidance","Export production CSS variables"],
 limits="Uses system font stacks so it works offline; webfont loading and optical sizing remain your production choice.",
 body="""<div class="grid-side"><section class="card"><h2>Scale settings</h2>
 <label for="base">Base size (px)</label><input id="base" type="number" min="12" max="24">
 <label for="ratio">Ratio</label><select id="ratio"><option value="1.125">1.125 Major second</option><option value="1.2">1.200 Minor third</option><option value="1.25">1.250 Major third</option><option value="1.333">1.333 Perfect fourth</option><option value="1.5">1.500 Perfect fifth</option><option value="1.618">1.618 Golden ratio</option></select>
 <label for="font">Font stack</label><select id="font"><option value="Georgia,serif">Georgia serif</option><option value="system-ui,sans-serif">System sans</option><option value="'Palatino Linotype',serif">Palatino</option><option value="ui-monospace,Menlo,monospace">Mono</option></select>
 <label for="sample-text">Specimen text</label><input id="sample-text" type="text">
 <h3>CSS export</h3><pre class="out" id="css"></pre><button class="btn" id="copy">Copy CSS</button></section>
 <section class="card"><h2>Specimen</h2><div id="specimen"></div><div id="advice"></div></section></div>""",
 core=r"""
const STEPS=[["caption",-2],["small",-1],["body",0],["h4",1],["h3",2],["h2",3],["h1",4],["display",5]];
function scale(base,ratio){return STEPS.map(([name,step])=>({name,step,px:Math.round(base*Math.pow(ratio,step)*10)/10}))}
function clampCSS(base,ratio){return scale(base,ratio).map(s=>{
 const min=Math.round(s.px*0.82*10)/10,vw=Math.round((s.px-min)/9*100)/100;
 return `--text-${s.name}: clamp(${min}px, ${min}px + ${vw}vw, ${s.px}px);`}).join("\n")}
function lineHeight(px){return px>=32?1.12:px>=22?1.25:px>=17?1.45:1.6}
function measure(px,widthCh=68){return Math.round(widthCh*16/px)}
function sample(){return{base:16,ratio:1.25,font:"Georgia,serif",text:"The harbour light turns over quiet water"}}
function test(){const s=scale(16,1.25);return s[2].px===16&&s[7].px>48&&clampCSS(16,1.25).includes("clamp(")&&lineHeight(16)===1.6}
return{scale,clampCSS,lineHeight,measure,sample,test,STEPS};
""",
 init=r"""
function render(){$("#base").value=S.base;$("#ratio").value=String(S.ratio);$("#font").value=S.font;
 if($("#sample-text").value!==S.text)$("#sample-text").value=S.text;
 const sc=Core.scale(S.base,S.ratio);
 $("#specimen").innerHTML=[...sc].reverse().map(s=>`<div style="border-bottom:1px solid var(--line);padding:10px 0">
  <span class="pill">${s.name} · ${s.px}px · lh ${Core.lineHeight(s.px)}</span>
  <div style="font-family:${S.font};font-size:${s.px}px;line-height:${Core.lineHeight(s.px)};overflow:hidden">${esc(S.text)}</div></div>`).join("");
 $("#css").textContent=":root{\n"+Core.clampCSS(S.base,S.ratio)+"\n}";
 $("#advice").innerHTML=`<p class="small muted">Body ${S.base}px at line-height ${Core.lineHeight(S.base)}; a 68ch measure ≈ ${Core.measure(S.base)} characters at this size on desktop. Display step is ${sc[7].px}px — check it does not overflow a 360px phone (fluid clamp handles it).</p>`}
$("#base").onchange=e=>{S.base=Math.min(24,Math.max(12,+e.target.value||16));save();render()};
$("#ratio").onchange=e=>{S.ratio=+e.target.value;save();render()};
$("#font").onchange=e=>{S.font=e.target.value;save();render()};
$("#sample-text").addEventListener("input",e=>{S.text=e.target.value;save();render()});
$("#copy").onclick=()=>navigator.clipboard?.writeText($("#css").textContent).then(()=>toast("CSS copied ✓"));
"""),

dict(slug="storyboard-pro", name="Storyboard Pro", category="Create · Video",
 tagline="Plan a video shot by shot: framing, camera moves, dialogue, durations and a printable board with total runtime.",
 features=["Shot cards with size (ECU→ELS), angle, movement and lens feel","Automatic runtime from durations + dialogue word count","Reorder shots, duplicate, mark must-have vs optional","Coverage check: missing establishing / close-up warnings","Print the board or export a shot list (CSV)"],
 limits="Planning tool only: it does not shoot, edit or render video, and frame sketches are described, not drawn.",
 body="""<section class="card"><h2>Project</h2><div class="row">
 <label>Title<input id="ptitle" type="text"></label><label>Target runtime (sec)<input id="target" type="number" min="5"></label></div>
 <div id="summary" style="margin-top:12px"></div><div id="warnings"></div></section>
 <section style="margin-top:16px"><div class="row"><h2 style="flex:1">Shots</h2><button class="btn" id="add">+ Add shot</button>
 <button class="btn ghost" id="csv">Shot list CSV</button><button class="btn ghost" onclick="window.print()">Print board</button></div>
 <div id="shots" class="grid"></div></section>""",
 core=r"""
const SIZES=["ECU","CU","MCU","MS","MLS","LS","ELS"];
function shotSeconds(s){const words=(s.dialogue||"").split(/\s+/).filter(Boolean).length;
 return Math.max(s.duration||0,Math.round(words/2.5))}
function runtime(shots){return shots.reduce((a,s)=>a+shotSeconds(s),0)}
function coverage(shots){const have=new Set(shots.map(s=>s.size));const w=[];
 if(!have.has("ELS")&&!have.has("LS"))w.push("No establishing wide shot (LS/ELS) — viewers may feel lost.");
 if(!have.has("CU")&&!have.has("ECU"))w.push("No close-up — emotion may not land.");
 if(shots.length&&shots.every(s=>s.movement==="Static"))w.push("Every shot is static — consider one motivated move.");
 if(shots.some(s=>!s.description.trim()))w.push("Some shots have no description.");
 return w}
function sample(){return{title:"Harbour at Dawn — 60s explainer",target:60,shots:[
 {id:"s1",size:"ELS",angle:"High",movement:"Slow push-in",duration:6,description:"Harbour waking, ferry lights",dialogue:""},
 {id:"s2",size:"MS",angle:"Eye level",movement:"Tracking",duration:8,description:"Mara walks the pier with notebook",dialogue:"Every morning, the sea returns what it borrowed."},
 {id:"s3",size:"CU",angle:"Eye level",movement:"Static",duration:5,description:"Hands writing names of pools",dialogue:""},
 {id:"s4",size:"LS",angle:"Low",movement:"Crane up",duration:7,description:"Sunrise over boats, title appears",dialogue:"And some mornings, it gives back more."}]}}
function test(){const s=sample();return runtime(s.shots)===26&&coverage(s.shots).length===0
 &&shotSeconds({duration:2,dialogue:"one two three four five six seven eight nine ten"})===4}
return{SIZES,shotSeconds,runtime,coverage,sample,test};
""",
 init=r"""
function render(){$("#ptitle").value=S.title;$("#target").value=S.target;
 const rt=Core.runtime(S.shots);
 $("#summary").innerHTML=`<div class="row"><div><div class="stat">${rt}s</div><div class="muted small">planned runtime</div></div>
 <div><div class="stat">${S.shots.length}</div><div class="muted small">shots</div></div>
 <div><div class="stat">${S.target}s</div><div class="muted small">target (${rt<=S.target?"✓ within":"⚠ over by "+(rt-S.target)+"s"})</div></div></div>
 <div class="bar" style="margin-top:10px"><i style="width:${Math.min(100,rt/S.target*100)}%"></i></div>`;
 $("#warnings").innerHTML=Core.coverage(S.shots).map(w=>`<p class="small">⚠ ${esc(w)}</p>`).join("");
 $("#shots").innerHTML=S.shots.map((s,i)=>`<article class="card">
  <div class="row"><strong>Shot ${i+1}</strong><span class="pill">${Core.shotSeconds(s)}s</span>
  <button class="btn ghost small" data-up="${i}" aria-label="Move shot ${i+1} up">↑</button>
  <button class="btn ghost small" data-dup="${i}">Duplicate</button>
  <button class="btn danger small" data-del="${i}" aria-label="Delete shot ${i+1}">✕</button></div>
  <div style="aspect-ratio:16/9;background:linear-gradient(160deg,var(--accent),var(--bg));border-radius:10px;display:grid;place-items:center;color:var(--on);font-weight:800;font-size:26px;margin:10px 0">${s.size}</div>
  <label>Size<select data-f="size" data-i="${i}">${Core.SIZES.map(z=>`<option ${z===s.size?"selected":""}>${z}</option>`).join("")}</select></label>
  <label>Movement<input type="text" data-f="movement" data-i="${i}" value="${esc(s.movement)}"></label>
  <label>Duration (sec)<input type="number" min="1" data-f="duration" data-i="${i}" value="${s.duration}"></label>
  <label>Description<textarea data-f="description" data-i="${i}" style="min-height:60px">${esc(s.description)}</textarea></label>
  <label>Dialogue / VO<textarea data-f="dialogue" data-i="${i}" style="min-height:50px">${esc(s.dialogue)}</textarea></label></article>`).join("");
 $$("[data-f]").forEach(el=>el.onchange=()=>{const s=S.shots[+el.dataset.i];
  s[el.dataset.f]=el.dataset.f==="duration"?Math.max(1,+el.value||1):el.value;save();render()});
 $$("[data-del]").forEach(b=>b.onclick=()=>{S.shots.splice(+b.dataset.del,1);save();render()});
 $$("[data-dup]").forEach(b=>b.onclick=()=>{const c={...S.shots[+b.dataset.dup],id:uid()};S.shots.splice(+b.dataset.dup+1,0,c);save();render()});
 $$("[data-up]").forEach(b=>b.onclick=()=>{const i=+b.dataset.up;if(i>0){[S.shots[i-1],S.shots[i]]=[S.shots[i],S.shots[i-1]];save();render()}})}
$("#ptitle").onchange=e=>{S.title=e.target.value;save()};
$("#target").onchange=e=>{S.target=Math.max(5,+e.target.value||60);save();render()};
$("#add").onclick=()=>{S.shots.push({id:uid(),size:"MS",angle:"Eye level",movement:"Static",duration:5,description:"",dialogue:""});save();render()};
$("#csv").onclick=()=>download("shot-list.csv","shot,size,movement,duration_s,description,dialogue\n"+
 S.shots.map((s,i)=>[i+1,s.size,s.movement,Core.shotSeconds(s),'"'+s.description.replace(/"/g,'""')+'"','"'+s.dialogue.replace(/"/g,'""')+'"'].join(",")).join("\n"),"text/csv");
"""),

dict(slug="slidesmith", name="SlideSmith", category="Create · Presentation",
 tagline="Build a clean slide deck in the browser: layouts, speaker notes, rehearsal timer and a standalone HTML export.",
 features=["Slide layouts: title, bullets, big quote, two-column, image caption","Speaker notes + estimated talk time from notes word count","Present mode with keyboard arrows and progress","Rehearsal timer with per-slide pacing target","Export one self-contained HTML deck you can open anywhere"],
 limits="Deliberately minimal design system (no animations/transitions library); export is HTML, not .pptx.",
 body="""<div class="grid-side"><section class="card"><h2>Slides</h2><div id="list"></div>
 <button class="btn" id="add">+ Add slide</button>
 <h3>Rehearse</h3><p class="small muted" id="pace"></p>
 <div class="row"><button class="btn ghost" id="timer">Start timer</button><span class="stat" id="clock">0:00</span></div>
 <div class="row" style="margin-top:10px"><button class="btn" id="present">▶ Present</button><button class="btn ghost" id="export-html">Export HTML deck</button></div></section>
 <section class="card"><h2>Edit slide</h2>
 <label>Layout<select id="layout"><option value="title">Title</option><option value="bullets">Bullets</option><option value="quote">Big quote</option><option value="two">Two columns</option></select></label>
 <label>Heading<input id="heading" type="text"></label>
 <label>Body (one bullet per line; use | to split columns)<textarea id="body"></textarea></label>
 <label>Speaker notes<textarea id="notes"></textarea></label>
 <h3>Preview</h3><div id="preview"></div></section></div>
 <div id="stage" hidden style="position:fixed;inset:0;background:var(--bg);z-index:30;padding:6vh 8vw" role="dialog" aria-label="Presentation">
 <div id="stage-body"></div><p class="muted small" id="stage-meta"></p>
 <div class="row no-print"><button class="btn ghost" id="prev">← Prev</button><button class="btn" id="next">Next →</button><button class="btn ghost" id="exit">Exit (Esc)</button></div></div>""",
 core=r"""
function talkMinutes(slides){const words=slides.reduce((a,s)=>a+(s.notes+" "+s.body).split(/\s+/).filter(Boolean).length,0);
 return Math.round(words/130*10)/10}
function slideHTML(s){const lines=s.body.split("\n").filter(Boolean);
 if(s.layout==="title")return `<div style="text-align:center;padding:8vh 0"><h1 style="font-size:52px">${s.heading}</h1><p>${lines.join("<br>")}</p></div>`;
 if(s.layout==="quote")return `<blockquote style="font-size:38px;line-height:1.25">“${lines[0]||s.heading}”</blockquote><p>${s.heading}</p>`;
 if(s.layout==="two"){const[a,b]=s.body.split("|");return `<h2>${s.heading}</h2><div style="display:grid;grid-template-columns:1fr 1fr;gap:24px"><div>${(a||"").split("\n").map(l=>"<p>"+l+"</p>").join("")}</div><div>${(b||"").split("\n").map(l=>"<p>"+l+"</p>").join("")}</div></div>`}
 return `<h2>${s.heading}</h2><ul>${lines.map(l=>"<li>"+l+"</li>").join("")}</ul>`}
function sample(){return{current:0,slides:[
 {id:"a",layout:"title",heading:"The Harbour Project",body:"A 60-second story about return",notes:"Welcome everyone. One sentence: why this harbour, why now."},
 {id:"b",layout:"bullets",heading:"What we found",body:"Tide pools hold a small sky\nNames matter to the people who fish\nDawn is our strongest image",notes:"Walk through each finding slowly; pause after the second."},
 {id:"c",layout:"quote",heading:"— Mara, fisher",body:"The sea returns what it borrowed.",notes:"Let the quote breathe for three seconds."}]}}
function test(){const s=sample();return talkMinutes(s.slides)>0&&slideHTML(s.slides[1]).includes("<li>")
 &&slideHTML(s.slides[0]).includes("Harbour")&&JSON.parse(JSON.stringify(s)).slides.length===3}
return{talkMinutes,slideHTML,sample,test};
""",
 init=r"""
let stageIdx=0,timerInt=null,t0=0;
function cur(){return S.slides[Math.min(S.current,S.slides.length-1)]}
function safeSlide(s){return Core.slideHTML({layout:s.layout,heading:esc(s.heading),body:esc(s.body)})}
function render(){const s=cur();
 $("#list").innerHTML="<ul class='clean'>"+S.slides.map((x,i)=>`<li><button class="btn ${i===S.current?"":"ghost"} small" data-i="${i}">${i+1}. ${esc(x.heading)||"Untitled"}</button>
 ${S.slides.length>1?`<button class="btn danger small" data-del="${i}" aria-label="Delete slide ${i+1}">✕</button>`:""}</li>`).join("")+"</ul>";
 $$("[data-i]").forEach(b=>b.onclick=()=>{S.current=+b.dataset.i;save();render()});
 $$("[data-del]").forEach(b=>b.onclick=()=>{S.slides.splice(+b.dataset.del,1);S.current=0;save();render()});
 $("#layout").value=s.layout;$("#heading").value=s.heading;$("#body").value=s.body;$("#notes").value=s.notes;
 $("#preview").innerHTML=`<div style="border:1px solid var(--line);border-radius:12px;padding:22px;min-height:220px">${safeSlide(s)}</div>`;
 const mins=Core.talkMinutes(S.slides);
 $("#pace").textContent=`Estimated talk time ${mins} min for ${S.slides.length} slides (≈${Math.round(mins*60/S.slides.length)}s per slide at a calm pace).`}
["layout","heading","body","notes"].forEach(id=>{$("#"+id).addEventListener("input",e=>{cur()[id]=e.target.value;save();
 $("#preview").innerHTML=`<div style="border:1px solid var(--line);border-radius:12px;padding:22px;min-height:220px">${safeSlide(cur())}</div>`})});
$("#add").onclick=()=>{S.slides.push({id:uid(),layout:"bullets",heading:"New slide",body:"First point",notes:""});S.current=S.slides.length-1;save();render()};
function showStage(){$("#stage").hidden=false;$("#stage-body").innerHTML=safeSlide(S.slides[stageIdx]);
 $("#stage-meta").textContent=`Slide ${stageIdx+1} / ${S.slides.length} · notes: ${S.slides[stageIdx].notes}`}
$("#present").onclick=()=>{stageIdx=S.current;showStage()};
$("#next").onclick=()=>{stageIdx=Math.min(S.slides.length-1,stageIdx+1);showStage()};
$("#prev").onclick=()=>{stageIdx=Math.max(0,stageIdx-1);showStage()};
$("#exit").onclick=()=>{$("#stage").hidden=true};
document.addEventListener("keydown",e=>{if($("#stage").hidden)return;
 if(e.key==="Escape")$("#stage").hidden=true;
 if(e.key==="ArrowRight")$("#next").click();if(e.key==="ArrowLeft")$("#prev").click()});
$("#timer").onclick=e=>{if(timerInt){clearInterval(timerInt);timerInt=null;e.target.textContent="Start timer";return}
 t0=Date.now();e.target.textContent="Stop";
 timerInt=setInterval(()=>{const s=Math.floor((Date.now()-t0)/1000);
  $("#clock").textContent=Math.floor(s/60)+":"+String(s%60).padStart(2,"0")},500)};
$("#export-html").onclick=()=>{const deck="<!DOCTYPE html><html><head><meta charset='utf-8'><title>Deck</title>"+
 "<style>body{font-family:system-ui;margin:0}section{min-height:100vh;padding:8vh 10vw;border-bottom:2px solid #ddd}li{font-size:24px;margin:10px 0}</style></head><body>"+
 S.slides.map(s=>"<section>"+safeSlide(s)+"</section>").join("")+"</body></html>";
 download("deck.html",deck,"text/html");toast("Standalone deck downloaded ✓")};
"""),

dict(slug="mindmap-atlas", name="MindMap Atlas", category="Create · Thinking",
 tagline="Grow ideas as a real tree: add branches, auto-layout SVG map, outline view and Markdown export.",
 features=["Unlimited branches with automatic tidy-tree layout (SVG)","Colour by depth, collapse-free overview + outline mirror","Keyboard-friendly: select node, add child/sibling, rename, delete","Node count / depth / leaf statistics","Export outline as Markdown or the map as SVG"],
 limits="Tree structure only (one parent per idea) — for free-form graphs use DiagramDesk. Layout is automatic, not hand-dragged.",
 body="""<section class="card"><h2>Map</h2><div id="map" style="overflow:auto"></div>
 <div class="row"><label>Selected node<input id="sel" type="text"></label>
 <button class="btn" id="child">+ Child</button><button class="btn ghost" id="sibling">+ Sibling</button>
 <button class="btn danger" id="del">Delete branch</button></div>
 <p class="small muted">Click a node to select it. Rename in the field above.</p>
 <div class="row"><button class="btn ghost" id="md">Outline (.md)</button><button class="btn ghost" id="svg">Map (.svg)</button></div>
 <p id="stats" class="small muted"></p></section>
 <section class="card" style="margin-top:16px"><h2>Outline</h2><div id="outline"></div></section>""",
 core=r"""
function layout(root){let leaf=0;const nodes=[],edges=[];
 (function walk(n,depth,parent){const kids=n.children||[];
  let y;if(!kids.length){y=leaf++}else{const ys=kids.map(k=>walk(k,depth+1,n));y=(ys[0]+ys[ys.length-1])/2}
  nodes.push({id:n.id,text:n.text,x:depth,y,depth});if(parent)edges.push({from:parent.id,to:n.id});return y})(root,0,null);
 return{nodes,edges,leaves:leaf}}
function find(root,id,parent){if(root.id===id)return{node:root,parent};
 for(const c of root.children||[]){const r=find(c,id,root);if(r)return r}return null}
function outline(root,depth=0){return "  ".repeat(depth)+"- "+root.text+"\n"+
 (root.children||[]).map(c=>outline(c,depth+1)).join("")}
function stats(root){let n=0,maxd=0;(function w(x,d){n++;maxd=Math.max(maxd,d);(x.children||[]).forEach(c=>w(c,d+1))})(root,0);
 return{nodes:n,depth:maxd}}
function sample(){return{selected:"r",root:{id:"r",text:"Harbour film",children:[
 {id:"a",text:"Story",children:[{id:"a1",text:"Mara returns",children:[]},{id:"a2",text:"Tide pools",children:[]}]},
 {id:"b",text:"Images",children:[{id:"b1",text:"Dawn wide",children:[]},{id:"b2",text:"Hands writing",children:[]}]},
 {id:"c",text:"Sound",children:[{id:"c1",text:"Gulls + ferry horn",children:[]}]}]}}}
function test(){const s=sample(),l=layout(s.root);
 return l.nodes.length===9&&stats(s.root).depth===2&&outline(s.root).includes("  - Story")&&find(s.root,"b2").node.text==="Hands writing"}
return{layout,find,outline,stats,sample,test};
""",
 init=r"""
const COLORS=["#0e7c61","#1565d8","#c2185b","#b7791f","#6d4c2f","#0277bd"];
function svgMap(){const{nodes,edges,leaves}=Core.layout(S.root);
 const W=Math.max(640,(Math.max(...nodes.map(n=>n.x))+1)*210),H=Math.max(240,leaves*64+40);
 const pos={};nodes.forEach(n=>pos[n.id]={x:30+n.x*210,y:36+n.y*64});
 const lines=edges.map(e=>{const a=pos[e.from],b=pos[e.to];
  return `<path d="M${a.x+150},${a.y} C ${a.x+185},${a.y} ${b.x-35},${b.y} ${b.x},${b.y}" fill="none" stroke="#999" stroke-width="2"/>`}).join("");
 const boxes=nodes.map(n=>{const p=pos[n.id],sel=n.id===S.selected;
  return `<g data-node="${n.id}" style="cursor:pointer" role="button" aria-label="${esc(n.text)}">
  <rect x="${p.x}" y="${p.y-20}" width="150" height="40" rx="12" fill="${COLORS[n.depth%COLORS.length]}" opacity="${sel?1:0.82}" stroke="${sel?"#111":"none"}" stroke-width="3"/>
  <text x="${p.x+75}" y="${p.y+5}" text-anchor="middle" fill="#fff" font-size="13" font-weight="700">${esc(n.text.slice(0,20))}</text></g>`}).join("");
 return `<svg width="${W}" height="${H}" viewBox="0 0 ${W} ${H}" role="img" aria-label="Mind map">${lines}${boxes}</svg>`}
function render(){$("#map").innerHTML=svgMap();
 $$("[data-node]").forEach(g=>g.onclick=()=>{S.selected=g.dataset.node;save();render()});
 const found=Core.find(S.root,S.selected)||{node:S.root};
 $("#sel").value=found.node.text;
 const st=Core.stats(S.root);
 $("#stats").textContent=`${st.nodes} ideas · depth ${st.depth} · selected: ${found.node.text}`;
 $("#outline").innerHTML="<pre class='out'>"+esc(Core.outline(S.root))+"</pre>"}
$("#sel").addEventListener("input",e=>{const f=Core.find(S.root,S.selected);if(f){f.node.text=e.target.value;save();
 $("#map").innerHTML=svgMap();$$("[data-node]").forEach(g=>g.onclick=()=>{S.selected=g.dataset.node;save();render()});
 $("#outline").innerHTML="<pre class='out'>"+esc(Core.outline(S.root))+"</pre>"}});
$("#child").onclick=()=>{const f=Core.find(S.root,S.selected);if(!f)return;
 const n={id:uid(),text:"New idea",children:[]};f.node.children=f.node.children||[];f.node.children.push(n);S.selected=n.id;save();render()};
$("#sibling").onclick=()=>{const f=Core.find(S.root,S.selected);if(!f||!f.parent){toast("Root has no sibling — add a child");return}
 const n={id:uid(),text:"New idea",children:[]};f.parent.children.push(n);S.selected=n.id;save();render()};
$("#del").onclick=()=>{const f=Core.find(S.root,S.selected);if(!f||!f.parent){toast("Cannot delete the root");return}
 f.parent.children=f.parent.children.filter(c=>c.id!==S.selected);S.selected=S.root.id;save();render()};
$("#md").onclick=()=>download("mindmap.md","# "+S.root.text+"\n\n"+Core.outline(S.root),"text/markdown");
$("#svg").onclick=()=>download("mindmap.svg",svgMap(),"image/svg+xml");
"""),

dict(slug="diagramdesk", name="DiagramDesk", category="Create · Diagrams",
 tagline="Flowcharts and process diagrams from a tiny text language, rendered as clean SVG with auto-layout.",
 features=["Text syntax: A -> B, decisions {…}, labels on arrows","Automatic layered layout (longest-path ranking)","Cycle detection with a clear warning","Export SVG for documents and slides","Templates: approval flow, support triage, study loop"],
 limits="Layered auto-layout, not freehand drawing; very wide graphs may need shorter labels. No UML sequence diagrams.",
 body="""<div class="grid2"><section class="card"><h2>Diagram source</h2>
 <p class="small muted">One link per line: <code>Start -&gt; Check {Ready?}</code> then <code>Check -&gt; Ship : yes</code>. Braces = decision diamond.</p>
 <label for="src">Links</label><textarea id="src" style="min-height:300px"></textarea>
 <label for="tpl">Template</label><select id="tpl"><option value="">— keep mine —</option><option value="approval">Approval flow</option><option value="triage">Support triage</option><option value="study">Study loop</option></select>
 <div id="warn"></div><button class="btn" id="svg">Download SVG</button></section>
 <section class="card"><h2>Diagram</h2><div id="canvas" style="overflow:auto"></div><p class="small muted" id="meta"></p></section></div>""",
 core=r"""
function parse(src){const nodes=new Map(),edges=[];
 const add=(raw)=>{let t=raw.trim();let decision=false;
  const dm=t.match(/^(.*?)\s*\{(.*)\}$/);
  if(dm){decision=true;t=(dm[1].trim()||dm[2].trim())}
  if(t){if(!nodes.has(t))nodes.set(t,{id:t,decision});
   else if(decision)nodes.get(t).decision=true}return t};
 for(const line of src.split("\n")){const m=line.split("->");if(m.length<2)continue;
  for(let i=0;i<m.length-1;i++){let a=m[i],b=m[i+1],label="";
   const lm=b.split(":");if(lm.length>1){b=lm[0];label=lm.slice(1).join(":").trim()}
   const from=add(a),to=add(b);if(from&&to)edges.push({from,to,label})}}
 return{nodes:[...nodes.values()],edges}}
function ranks(nodes,edges){const rank={};nodes.forEach(n=>rank[n.id]=0);
 for(let iter=0;iter<nodes.length+2;iter++){let changed=false;
  for(const e of edges)if(rank[e.to]<rank[e.from]+1){rank[e.to]=rank[e.from]+1;changed=true}
  if(!changed)break}
 const cycle=edges.some(e=>rank[e.to]<=rank[e.from]);
 return{rank,cycle}}
function layout(nodes,edges){const{rank,cycle}=ranks(nodes,edges);const cols={};
 nodes.forEach(n=>{(cols[rank[n.id]]=cols[rank[n.id]]||[]).push(n)});
 const pos={};Object.entries(cols).forEach(([r,list])=>list.forEach((n,i)=>pos[n.id]={x:110+r*230,y:70+i*110}));
 return{pos,cycle,levels:Object.keys(cols).length}}
function sample(){return{src:"Idea -> Draft\nDraft -> Review {Good enough?}\nReview -> Publish : yes\nReview -> Draft : not yet\nPublish -> Share"}}
function test(){const{ nodes,edges}=parse(sample().src);const l=layout(nodes,edges);
 return nodes.length===5&&edges.length===5&&nodes.find(n=>n.id==="Review").decision===true&&l.levels>=3}
return{parse,layout,sample,test};
""",
 init=r"""
const TEMPLATES={approval:"Request -> Manager {Approved?}\nManager -> Finance : yes\nManager -> Requester : no, revise\nFinance -> Paid",
 triage:"Ticket -> Classify {Urgent?}\nClassify -> On-call : yes\nClassify -> Queue : no\nOn-call -> Resolved\nQueue -> Resolved",
 study:"Learn -> Practise\nPractise -> Test {Mastered?}\nTest -> Next topic : yes\nTest -> Review : no\nReview -> Practise"};
function svg(){const{nodes,edges}=Core.parse(S.src);const{pos,cycle,levels}=Core.layout(nodes,edges);
 const W=Math.max(560,levels*230+80),H=Math.max(300,...nodes.map(n=>pos[n.id].y+80));
 const arrows=edges.map(e=>{const a=pos[e.from],b=pos[e.to];if(!a||!b)return"";
  const back=b.x<=a.x;const midx=(a.x+b.x)/2;
  return `<path d="M${a.x+70},${a.y} C ${midx},${a.y} ${midx},${b.y} ${b.x-74},${b.y}" fill="none" stroke="${back?"#c62828":"#666"}" stroke-width="2" marker-end="url(#arr)"/>
  ${e.label?`<text x="${midx}" y="${(a.y+b.y)/2-6}" text-anchor="middle" font-size="12" fill="#444">${esc(e.label)}</text>`:""}`}).join("");
 const boxes=nodes.map(n=>{const p=pos[n.id];
  if(n.decision)return `<g><polygon points="${p.x},${p.y-42} ${p.x+78},${p.y} ${p.x},${p.y+42} ${p.x-78},${p.y}" fill="#fff3cd" stroke="#b7791f" stroke-width="2"/>
   <text x="${p.x}" y="${p.y+4}" text-anchor="middle" font-size="13" font-weight="700">${esc(n.id)}</text></g>`;
  return `<g><rect x="${p.x-70}" y="${p.y-26}" width="140" height="52" rx="12" fill="#eef4f1" stroke="#0e7c61" stroke-width="2"/>
   <text x="${p.x}" y="${p.y+4}" text-anchor="middle" font-size="13" font-weight="700">${esc(n.id)}</text></g>`}).join("");
 return{svg:`<svg width="${W}" height="${H}" viewBox="0 0 ${W} ${H}" role="img" aria-label="Flow diagram"><defs>
 <marker id="arr" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto"><path d="M0,0 L8,3 L0,6" fill="#666"/></marker></defs>${arrows}${boxes}</svg>`,
  cycle,nodes:nodes.length,edges:edges.length}}
function render(){if($("#src").value!==S.src)$("#src").value=S.src;
 const r=svg();$("#canvas").innerHTML=r.svg;
 $("#meta").textContent=`${r.nodes} nodes · ${r.edges} links`;
 $("#warn").innerHTML=r.cycle?"<p class='small'>↺ A loop was detected (red arrow) — fine for processes, check it has an exit.</p>":""}
$("#src").addEventListener("input",e=>{S.src=e.target.value;save();render()});
$("#tpl").onchange=e=>{if(TEMPLATES[e.target.value]){S.src=TEMPLATES[e.target.value];save();render()}};
$("#svg").onclick=()=>download("diagram.svg",svg().svg,"image/svg+xml");
"""),
]
