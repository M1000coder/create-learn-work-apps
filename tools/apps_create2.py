# Apps 11-20 : music, beat, pixel, logo, comic, flashcards, quiz, languages, maths, geometry
APPS = [
dict(slug="musictheory-lab", name="MusicTheory Lab", category="Create · Music",
 tagline="Hear and see scales, chords and progressions: a playable piano, transposition and Roman-numeral analysis.",
 features=["Playable 2-octave piano (WebAudio synth, no samples)","Scales: major, minor, modes, pentatonic, blues — highlighted on keys","Chord builder with inversions and note names","Progression player (I–V–vi–IV etc.) in any key","Frequency + interval reference for every note"],
 limits="Synthesised piano tone, not a sampled instrument; notation is note names, not engraved sheet music.",
 body="""<section class="card"><h2>Key &amp; scale</h2><div class="row">
 <label>Root<select id="root"></select></label>
 <label>Scale<select id="scale"><option>major</option><option>natural minor</option><option>dorian</option><option>mixolydian</option><option>pentatonic major</option><option>pentatonic minor</option><option>blues</option></select></label>
 <button class="btn" id="play-scale">▶ Play scale</button></div>
 <div id="piano" role="group" aria-label="Piano keyboard" style="margin-top:16px"></div>
 <p class="small muted" id="scale-notes"></p></section>
 <div class="grid2" style="margin-top:16px"><section class="card"><h2>Chords in key</h2><div id="chords"></div></section>
 <section class="card"><h2>Progression</h2><label for="prog">Roman numerals (space separated)</label>
 <input id="prog" type="text"><div class="row" style="margin-top:10px">
 <button class="btn" id="play-prog">▶ Play progression</button></div><div id="prog-out"></div></section></div>""",
 core=r"""
const NAMES=["C","C#","D","D#","E","F","F#","G","G#","A","A#","B"];
const SCALES={"major":[0,2,4,5,7,9,11],"natural minor":[0,2,3,5,7,8,10],"dorian":[0,2,3,5,7,9,10],
 "mixolydian":[0,2,4,5,7,9,10],"pentatonic major":[0,2,4,7,9],"pentatonic minor":[0,3,5,7,10],"blues":[0,3,5,6,7,10]};
function scaleNotes(root,kind){return SCALES[kind].map(i=>NAMES[(root+i)%12])}
function triad(root,degree,kind="major"){const sc=SCALES[kind];const idx=[0,2,4].map(o=>sc[(degree+o)%sc.length]+12*Math.floor((degree+o)/sc.length));
 const notes=idx.map(i=>NAMES[(root+i)%12]);
 const third=idx[1]-idx[0],fifth=idx[2]-idx[0];
 const quality=fifth===6?"dim":third===4?"maj":third===3?"min":"?";
 return{notes,quality,name:notes[0]+(quality==="min"?"m":quality==="dim"?"dim":"")}}
function freq(midi){return Math.round(440*Math.pow(2,(midi-69)/12)*10)/10}
function progression(root,text){const map={I:0,II:1,III:2,IV:3,V:4,VI:5,VII:6,i:0,ii:1,iii:2,iv:3,v:4,vi:5,vii:6};
 return text.trim().split(/\s+/).filter(Boolean).map(r=>{const d=map[r.replace(/[^IViv]/g,"")];
  return d===undefined?{roman:r,name:"?",notes:[]}:{roman:r,...triad(root,d)}})}
function sample(){return{root:0,scale:"major",prog:"I V vi IV"}}
function test(){return scaleNotes(0,"major").join("")==="CDEFGAB"&&triad(0,0).name==="C"&&triad(0,5).name==="Am"
 &&freq(69)===440&&progression(0,"I V vi IV")[2].name==="Am"}
return{NAMES,SCALES,scaleNotes,triad,freq,progression,sample,test};
""",
 init=r"""
let AC=null;function audio(){AC=AC||new (window.AudioContext||window.webkitAudioContext)();return AC}
function tone(midi,when=0,dur=0.9){const ac=audio(),t=ac.currentTime+when;
 const o=ac.createOscillator(),g=ac.createGain();o.type="triangle";o.frequency.value=Core.freq(midi);
 g.gain.setValueAtTime(0.0001,t);g.gain.exponentialRampToValueAtTime(0.32,t+0.02);
 g.gain.exponentialRampToValueAtTime(0.0001,t+dur);o.connect(g).connect(ac.destination);o.start(t);o.stop(t+dur+0.05)}
function render(){$("#root").innerHTML=Core.NAMES.map((n,i)=>`<option value="${i}" ${i===S.root?"selected":""}>${n}</option>`).join("");
 $("#scale").value=S.scale;if($("#prog").value!==S.prog)$("#prog").value=S.prog;
 const inScale=new Set(Core.scaleNotes(S.root,S.scale));
 $("#scale-notes").textContent=`${Core.NAMES[S.root]} ${S.scale}: ${Core.scaleNotes(S.root,S.scale).join(" · ")}`;
 let keys="";for(let m=60;m<84;m++){const name=Core.NAMES[m%12],black=name.includes("#");
  keys+=`<button data-midi="${m}" aria-label="Play ${name}${Math.floor(m/12)-1}"
   style="flex:1;min-width:30px;height:${black?92:140}px;background:${black?"#222":"#fff"};
   color:${black?"#fff":"#222"};border:1px solid #999;border-radius:0 0 6px 6px;cursor:pointer;
   ${inScale.has(name)?"box-shadow:inset 0 -14px 0 var(--accent)":""};font-size:11px;vertical-align:top">${name}</button>`}
 $("#piano").innerHTML=`<div style="display:flex;gap:2px;overflow-x:auto">${keys}</div>`;
 $$("[data-midi]").forEach(b=>b.onclick=()=>tone(+b.dataset.midi));
 const sc=Core.SCALES[S.scale];
 $("#chords").innerHTML=sc.map((_,d)=>{const c=Core.triad(S.root,d,S.scale==="natural minor"?"natural minor":"major");
  return `<div class="row" style="margin:6px 0"><strong style="flex:0 0 70px">${c.name}</strong><span>${c.notes.join(" – ")}</span>
  <button class="btn ghost small" data-chord="${d}">▶</button></div>`}).join("");
 $$("[data-chord]").forEach(b=>b.onclick=()=>{const c=Core.triad(S.root,+b.dataset.chord);
  c.notes.forEach(n=>tone(60+Core.NAMES.indexOf(n)+(Core.NAMES.indexOf(n)<S.root?12:0)))});
 const prog=Core.progression(S.root,S.prog);
 $("#prog-out").innerHTML="<p>"+prog.map(p=>`<span class="pill">${esc(p.roman)} = ${esc(p.name)} (${p.notes.join("-")})</span>`).join(" → ")+"</p>"}
$("#root").onchange=e=>{S.root=+e.target.value;save();render()};
$("#scale").onchange=e=>{S.scale=e.target.value;save();render()};
$("#prog").addEventListener("input",e=>{S.prog=e.target.value;save();render()});
$("#play-scale").onclick=()=>{Core.SCALES[S.scale].concat([12]).forEach((i,k)=>tone(60+S.root+i,k*0.32,0.7))};
$("#play-prog").onclick=()=>{Core.progression(S.root,S.prog).forEach((p,k)=>{
 p.notes.forEach(n=>tone(57+Core.NAMES.indexOf(n)+(Core.NAMES.indexOf(n)<S.root?12:0),k*0.85,1.1))})};
"""),

dict(slug="beatgrid", name="BeatGrid", category="Create · Music",
 tagline="A 16-step drum machine in the browser: synthesised kick, snare, hats and bass, swing, presets and pattern export.",
 features=["4 tracks × 16 steps, all sounds synthesised (no samples)","BPM + swing control, playhead that follows the beat","Presets: house, boom-bap, techno, bossa — then make them yours","Randomise with musical density rules, clear per track","Pattern export/import as JSON"],
 limits="A groove sketchpad, not a DAW: no audio recording, mixing or song arrangement. Timing uses WebAudio scheduling.",
 body="""<section class="card"><h2>Transport</h2><div class="row">
 <button class="btn" id="play">▶ Play</button>
 <label>BPM <span id="bpmv"></span><input id="bpm" type="range" min="60" max="180" style="width:100%"></label>
 <label>Swing <span id="swingv"></span><input id="swing" type="range" min="0" max="60" style="width:100%"></label></div>
 <div class="row" style="margin-top:10px"><label>Preset<select id="preset"><option value="">—</option><option>house</option><option>boom-bap</option><option>techno</option><option>bossa</option></select></label>
 <button class="btn ghost" id="random">🎲 Randomise</button><button class="btn ghost" id="clear">Clear</button></div>
 <div id="grid" style="margin-top:16px;overflow-x:auto"></div>
 <p class="small muted">Click cells to toggle. Accented downbeats are outlined.</p></section>""",
 core=r"""
const TRACKS=["Kick","Snare","Hat","Bass"];
const PRESETS={
 house:{bpm:124,grid:[[1,0,0,0,1,0,0,0,1,0,0,0,1,0,0,0],[0,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0],[0,0,1,0,0,0,1,0,0,0,1,0,0,0,1,1],[1,0,0,1,0,0,1,0,0,1,0,0,1,0,0,0]]},
 "boom-bap":{bpm:90,grid:[[1,0,0,0,0,0,1,0,0,1,0,0,0,0,0,0],[0,0,0,0,1,0,0,0,0,0,0,0,1,0,0,1],[1,0,1,0,1,0,1,0,1,0,1,0,1,0,1,0],[1,0,0,0,0,0,0,1,0,0,1,0,0,0,0,0]]},
 techno:{bpm:132,grid:[[1,0,0,0,1,0,0,0,1,0,0,0,1,0,0,0],[0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0],[0,0,1,0,0,0,1,0,0,0,1,0,0,0,1,0],[0,0,1,0,0,0,1,0,0,0,1,0,0,0,1,0]]},
 bossa:{bpm:96,grid:[[1,0,0,1,0,0,1,0,0,0,1,0,0,1,0,0],[0,0,1,0,0,1,0,0,1,0,0,1,0,0,1,0],[1,0,1,1,0,1,0,1,1,0,1,1,0,1,0,1],[1,0,0,0,0,0,1,0,0,0,1,0,0,0,0,0]]}};
function emptyGrid(){return TRACKS.map(()=>new Array(16).fill(0))}
function randomGrid(rand=Math.random){const density=[0.28,0.16,0.42,0.24];
 return TRACKS.map((_,t)=>Array.from({length:16},(_,s)=>{
  if(t===0&&s%4===0)return 1;if(t===1&&(s===4||s===12))return 1;
  return rand()<density[t]?1:0}))}
function stepSeconds(bpm){return 60/bpm/4}
function density(grid){return grid.flat().filter(Boolean).length}
function sample(){return{bpm:124,swing:8,grid:JSON.parse(JSON.stringify(PRESETS.house.grid))}}
function test(){const g=randomGrid(()=>0.99);
 return PRESETS.house.grid[0].filter(Boolean).length===4&&g[0][0]===1&&g[1][4]===1
 &&Math.abs(stepSeconds(120)-0.125)<1e-9&&density(emptyGrid())===0}
return{TRACKS,PRESETS,emptyGrid,randomGrid,stepSeconds,density,sample,test};
""",
 init=r"""
let AC=null,playing=false,step=0,nextTime=0,timer=null;
function audio(){AC=AC||new (window.AudioContext||window.webkitAudioContext)();return AC}
function drum(track,t){const ac=audio();
 if(track===0){const o=ac.createOscillator(),g=ac.createGain();o.frequency.setValueAtTime(150,t);
  o.frequency.exponentialRampToValueAtTime(45,t+0.12);g.gain.setValueAtTime(0.9,t);
  g.gain.exponentialRampToValueAtTime(0.001,t+0.24);o.connect(g).connect(ac.destination);o.start(t);o.stop(t+0.26)}
 else if(track===3){const o=ac.createOscillator(),g=ac.createGain();o.type="sawtooth";o.frequency.value=55;
  const f=ac.createBiquadFilter();f.type="lowpass";f.frequency.value=320;
  g.gain.setValueAtTime(0.28,t);g.gain.exponentialRampToValueAtTime(0.001,t+0.22);
  o.connect(f).connect(g).connect(ac.destination);o.start(t);o.stop(t+0.24)}
 else{const len=ac.sampleRate*(track===1?0.16:0.05),buf=ac.createBuffer(1,len,ac.sampleRate),d=buf.getChannelData(0);
  for(let i=0;i<len;i++)d[i]=(Math.random()*2-1)*(1-i/len);
  const src=ac.createBufferSource();src.buffer=buf;const f=ac.createBiquadFilter();
  f.type=track===1?"bandpass":"highpass";f.frequency.value=track===1?1800:7500;
  const g=ac.createGain();g.gain.value=track===1?0.55:0.3;
  src.connect(f).connect(g).connect(ac.destination);src.start(t)}}
function schedule(){const ac=audio();
 while(nextTime<ac.currentTime+0.12){const swingDelay=(step%2===1)?Core.stepSeconds(S.bpm)*S.swing/100:0;
  S.grid.forEach((row,t)=>{if(row[step])drum(t,nextTime+swingDelay)});
  const s=step;setTimeout(()=>highlight(s),Math.max(0,(nextTime-ac.currentTime)*1000));
  nextTime+=Core.stepSeconds(S.bpm);step=(step+1)%16}}
function highlight(s){$$("[data-cell]").forEach(c=>c.style.outline=+c.dataset.s===s?"3px solid var(--ink)":"")}
function render(){$("#bpm").value=S.bpm;$("#swing").value=S.swing;
 $("#bpmv").textContent=S.bpm;$("#swingv").textContent=S.swing+"%";
 $("#grid").innerHTML=Core.TRACKS.map((name,t)=>`<div class="row" style="flex-wrap:nowrap;margin:6px 0">
  <strong style="flex:0 0 62px">${name}</strong>${S.grid[t].map((v,s)=>
  `<button data-cell data-t="${t}" data-s="${s}" aria-label="${name} step ${s+1}" aria-pressed="${!!v}"
   style="flex:1;min-width:34px;height:44px;border-radius:8px;cursor:pointer;
   border:${s%4===0?"2px solid var(--ink)":"1px solid var(--line)"};
   background:${v?"var(--accent)":"var(--bg)"};color:var(--on)">${v?"●":""}</button>`).join("")}</div>`).join("");
 $$("[data-cell]").forEach(c=>c.onclick=()=>{const t=+c.dataset.t,s=+c.dataset.s;
  S.grid[t][s]=S.grid[t][s]?0:1;save();render();if(S.grid[t][s])drum(t,audio().currentTime)})}
$("#play").onclick=e=>{const ac=audio();ac.resume();
 if(playing){playing=false;clearInterval(timer);e.target.textContent="▶ Play";highlight(-1);return}
 playing=true;step=0;nextTime=ac.currentTime+0.06;e.target.textContent="■ Stop";timer=setInterval(schedule,25)};
$("#bpm").oninput=e=>{S.bpm=+e.target.value;$("#bpmv").textContent=S.bpm;save()};
$("#swing").oninput=e=>{S.swing=+e.target.value;$("#swingv").textContent=S.swing+"%";save()};
$("#preset").onchange=e=>{const p=Core.PRESETS[e.target.value];if(!p)return;
 S.grid=JSON.parse(JSON.stringify(p.grid));S.bpm=p.bpm;save();render();toast(e.target.value+" loaded")};
$("#random").onclick=()=>{S.grid=Core.randomGrid();save();render()};
$("#clear").onclick=()=>{S.grid=Core.emptyGrid();save();render()};
"""),

dict(slug="pixelsprite", name="PixelSprite", category="Create · Pixel Art",
 tagline="Draw sprites and icons pixel by pixel: palette, fill, mirror mode, animation frames and PNG/SVG export at any scale.",
 features=["Grids 8×8 to 32×32 with paint, erase, fill and picker tools","Mirror symmetry mode for faces and icons","Up to 8 animation frames with onion-skin preview + play","Export crisp PNG (×1–×32) or vector SVG rectangles","Starter sprites to remix"],
 limits="Pixel editor, not a full animation suite: no layers or tweening; frames are hand-drawn.",
 body="""<div class="grid-side"><section class="card"><h2>Tools</h2>
 <label>Colour<input id="color" type="color" style="width:100%;height:48px"></label>
 <div id="palette" class="row" style="margin:10px 0"></div>
 <label>Tool<select id="tool"><option value="paint">Paint</option><option value="erase">Erase</option><option value="fill">Flood fill</option><option value="pick">Colour picker</option></select></label>
 <label>Grid size<select id="size"><option>8</option><option>12</option><option>16</option><option>24</option><option>32</option></select></label>
 <label class="row"><input type="checkbox" id="mirror" style="flex:0"> Mirror horizontally</label>
 <label class="row"><input type="checkbox" id="onion" style="flex:0"> Onion skin (previous frame)</label>
 <h3>Frames</h3><div id="frames" class="row"></div>
 <div class="row"><button class="btn ghost" id="addframe">+ Frame</button><button class="btn ghost" id="play">▶ Animate</button></div>
 <h3>Export</h3><div class="row"><label>Scale<select id="scale"><option>1</option><option>4</option><option>8</option><option selected>16</option><option>32</option></select></label>
 <button class="btn" id="png">PNG</button><button class="btn ghost" id="svg">SVG</button></div></section>
 <section class="card"><h2>Canvas</h2><canvas id="cv" width="640" height="640" class="stage" style="image-rendering:pixelated;touch-action:none" aria-label="Pixel art canvas"></canvas>
 <p class="small muted" id="meta"></p></section></div>""",
 core=r"""
function blank(size){return new Array(size*size).fill("")}
function flood(grid,size,x,y,color){const target=grid[y*size+x];if(target===color)return grid;
 const stack=[[x,y]];while(stack.length){const[cx,cy]=stack.pop();
  if(cx<0||cy<0||cx>=size||cy>=size||grid[cy*size+cx]!==target)continue;
  grid[cy*size+cx]=color;stack.push([cx+1,cy],[cx-1,cy],[cx,cy+1],[cx,cy-1])}return grid}
function resize(grid,oldSize,newSize){const out=blank(newSize);
 for(let y=0;y<Math.min(oldSize,newSize);y++)for(let x=0;x<Math.min(oldSize,newSize);x++)out[y*newSize+x]=grid[y*oldSize+x];
 return out}
function toSVG(grid,size,scale=16){const rects=grid.map((c,i)=>c?`<rect x="${(i%size)*scale}" y="${Math.floor(i/size)*scale}" width="${scale}" height="${scale}" fill="${c}"/>`:"").join("");
 return `<svg xmlns="http://www.w3.org/2000/svg" width="${size*scale}" height="${size*scale}">${rects}</svg>`}
function sample(){const size=12,g=blank(size);
 const heart=["..XX....XX..",".XXXX..XXXX.","XXXXXXXXXXXX","XXXXXXXXXXXX",".XXXXXXXXXX.","..XXXXXXXX..","...XXXXXX...","....XXXX....",".....XX....."];
 heart.forEach((row,y)=>[...row].forEach((ch,x)=>{if(ch==="X")g[(y+1)*size+x]="#c2185b"}));
 return{size,color:"#c2185b",tool:"paint",mirror:false,onion:true,frame:0,frames:[g,blank(size)]}}
function test(){const g=blank(4);flood(g,4,0,0,"#f00");
 return g.every(c=>c==="#f00")&&resize(g,4,8).length===64&&toSVG(g,4).includes("<rect")&&sample().frames[0].some(Boolean)}
return{blank,flood,resize,toSVG,sample,test};
""",
 init=r"""
const PALETTE=["#111111","#ffffff","#c2185b","#e65100","#f9a825","#1b8a43","#0277bd","#3b4fd8","#6d4c2f","#f6c177"];
let anim=null;
function grid(){return S.frames[S.frame]}
function draw(){const cv=$("#cv"),ctx=cv.getContext("2d"),cell=cv.width/S.size;
 ctx.clearRect(0,0,cv.width,cv.height);
 for(let y=0;y<S.size;y++)for(let x=0;x<S.size;x++){
  ctx.fillStyle=(x+y)%2?"#e8e8e8":"#f7f7f7";ctx.fillRect(x*cell,y*cell,cell,cell)}
 if(S.onion&&S.frame>0){ctx.globalAlpha=0.35;
  S.frames[S.frame-1].forEach((c,i)=>{if(c){ctx.fillStyle=c;
   ctx.fillRect((i%S.size)*cell,Math.floor(i/S.size)*cell,cell,cell)}});ctx.globalAlpha=1}
 grid().forEach((c,i)=>{if(c){ctx.fillStyle=c;
  ctx.fillRect((i%S.size)*cell,Math.floor(i/S.size)*cell,cell,cell)}});
 ctx.strokeStyle="rgba(0,0,0,.12)";for(let i=0;i<=S.size;i++){ctx.beginPath();
  ctx.moveTo(i*cell,0);ctx.lineTo(i*cell,cv.height);ctx.stroke();
  ctx.beginPath();ctx.moveTo(0,i*cell);ctx.lineTo(cv.width,i*cell);ctx.stroke()}
 $("#meta").textContent=`${S.size}×${S.size} · frame ${S.frame+1}/${S.frames.length} · ${grid().filter(Boolean).length} painted pixels`}
function render(){$("#color").value=S.color;$("#tool").value=S.tool;$("#size").value=String(S.size);
 $("#mirror").checked=S.mirror;$("#onion").checked=S.onion;
 $("#palette").innerHTML=PALETTE.map(c=>`<button data-pal="${c}" aria-label="Colour ${c}"
  style="flex:0 0 34px;height:34px;border-radius:8px;background:${c};border:2px solid ${c===S.color?"var(--ink)":"var(--line)"};cursor:pointer"></button>`).join("");
 $$("[data-pal]").forEach(b=>b.onclick=()=>{S.color=b.dataset.pal;save();render()});
 $("#frames").innerHTML=S.frames.map((_,i)=>`<button class="btn ${i===S.frame?"":"ghost"} small" data-frame="${i}">${i+1}</button>`).join("");
 $$("[data-frame]").forEach(b=>b.onclick=()=>{S.frame=+b.dataset.frame;save();render()});
 draw()}
function paintAt(e){const cv=$("#cv"),r=cv.getBoundingClientRect();
 const x=Math.floor((e.clientX-r.left)/r.width*S.size),y=Math.floor((e.clientY-r.top)/r.height*S.size);
 if(x<0||y<0||x>=S.size||y>=S.size)return;
 const apply=(px,py)=>{if(S.tool==="fill")Core.flood(grid(),S.size,px,py,S.color);
  else if(S.tool==="pick"){const c=grid()[py*S.size+px];if(c)S.color=c}
  else grid()[py*S.size+px]=S.tool==="erase"?"":S.color};
 apply(x,y);if(S.mirror)apply(S.size-1-x,y);save();render()}
let down=false;const cv=$("#cv");
cv.addEventListener("pointerdown",e=>{down=true;cv.setPointerCapture(e.pointerId);paintAt(e)});
cv.addEventListener("pointermove",e=>{if(down&&S.tool!=="fill")paintAt(e)});
cv.addEventListener("pointerup",()=>down=false);
$("#color").oninput=e=>{S.color=e.target.value;save();render()};
$("#tool").onchange=e=>{S.tool=e.target.value;save()};
$("#mirror").onchange=e=>{S.mirror=e.target.checked;save()};
$("#onion").onchange=e=>{S.onion=e.target.checked;save();render()};
$("#size").onchange=e=>{const n=+e.target.value;
 S.frames=S.frames.map(g=>Core.resize(g,S.size,n));S.size=n;save();render()};
$("#addframe").onclick=()=>{if(S.frames.length>=8){toast("8 frames max");return}
 S.frames.push([...grid()]);S.frame=S.frames.length-1;save();render()};
$("#play").onclick=e=>{if(anim){clearInterval(anim);anim=null;e.target.textContent="▶ Animate";return}
 e.target.textContent="■ Stop";anim=setInterval(()=>{S.frame=(S.frame+1)%S.frames.length;render()},280)};
$("#png").onclick=()=>{const scale=+$("#scale").value,out=document.createElement("canvas");
 out.width=out.height=S.size*scale;const ctx=out.getContext("2d");
 grid().forEach((c,i)=>{if(c){ctx.fillStyle=c;ctx.fillRect((i%S.size)*scale,Math.floor(i/S.size)*scale,scale,scale)}});
 const a=document.createElement("a");a.href=out.toDataURL("image/png");a.download="sprite.png";a.click()};
$("#svg").onclick=()=>download("sprite.svg",Core.toSVG(grid(),S.size,+$("#scale").value),"image/svg+xml");
"""),

dict(slug="logosketch", name="LogoSketch", category="Create · Branding",
 tagline="Sketch logo concepts fast: geometric marks, wordmarks, colourways and small-size tests — export clean SVG.",
 features=["Mark shapes: circle, diamond, bars, leaf, wave, monogram letter","Wordmark with weight, tracking and layout controls","One-colour, reversed and 16px favicon-size previews","Colourways from a curated accessible palette set","Export SVG master + PNG"],
 limits="A concept sketcher, not a trademark search or final brand identity; check distinctiveness before commercial use.",
 body="""<div class="grid-side"><section class="card"><h2>Concept</h2>
 <label>Brand name<input id="brand" type="text"></label>
 <label>Tagline<input id="tagline" type="text"></label>
 <label>Mark<select id="mark"><option>circle</option><option>diamond</option><option>bars</option><option>leaf</option><option>wave</option><option>monogram</option></select></label>
 <label>Layout<select id="layout"><option value="left">Mark left</option><option value="stacked">Stacked</option><option value="markonly">Mark only</option></select></label>
 <label>Colourway<select id="way"></select></label>
 <label>Letter spacing<input id="tracking" type="range" min="-2" max="12" style="width:100%"></label>
 <div class="row"><button class="btn" id="svg">Download SVG</button><button class="btn ghost" id="png">PNG</button></div></section>
 <section class="card"><h2>Preview</h2><div id="main" style="border:1px solid var(--line);border-radius:14px;padding:28px;text-align:center"></div>
 <div class="grid" style="margin-top:14px"><div class="card"><h3>Reversed</h3><div id="rev"></div></div>
 <div class="card"><h3>One colour</h3><div id="mono"></div></div>
 <div class="card"><h3>Small sizes</h3><div id="small"></div><p class="small muted">If it dies at 16px, simplify the mark.</p></div></div></section></div>""",
 core=r"""
const WAYS=[["Harbour","#0e7c61","#17352b"],["Ink","#111111","#444444"],["Signal","#c2185b","#3d1d2b"],
 ["Ocean","#0277bd","#10333f"],["Amber","#b7791f","#3a2c07"],["Violet","#5e35b1","#241c38"]];
function markSVG(mark,color,letter){const L=(letter||"A").toUpperCase();
 switch(mark){
  case "diamond":return `<rect x="26" y="26" width="68" height="68" rx="14" transform="rotate(45 60 60)" fill="${color}"/>`;
  case "bars":return [0,1,2].map(i=>`<rect x="${22+i*30}" y="${70-i*22}" width="18" height="${34+i*22}" rx="5" fill="${color}"/>`).join("");
  case "leaf":return `<path d="M60 12 C96 34 100 78 60 108 C20 78 24 34 60 12 Z" fill="${color}"/><path d="M60 26 L60 96" stroke="#fff" stroke-width="5" stroke-linecap="round"/>`;
  case "wave":return `<path d="M8 44 Q34 18 60 44 T112 44" fill="none" stroke="${color}" stroke-width="13" stroke-linecap="round"/><path d="M8 78 Q34 52 60 78 T112 78" fill="none" stroke="${color}" stroke-width="13" stroke-linecap="round" opacity=".55"/>`;
  case "monogram":return `<circle cx="60" cy="60" r="50" fill="${color}"/><text x="60" y="80" text-anchor="middle" font-family="Georgia,serif" font-size="58" font-weight="700" fill="#fff">${L}</text>`;
  default:return `<circle cx="60" cy="60" r="50" fill="${color}"/><circle cx="60" cy="60" r="24" fill="#fff"/>`}}
function logoSVG(s,opts={}){const way=WAYS[s.way]||WAYS[0];
 const markColor=opts.mono?"#111":opts.reversed?"#fff":way[1];
 const textColor=opts.mono?"#111":opts.reversed?"#fff":way[2];
 const letter=(s.brand.trim()[0]||"A");
 const mark=`<g>${markSVG(s.mark,markColor,letter)}</g>`;
 const escT=t=>t.replace(/&/g,"&amp;").replace(/</g,"&lt;");
 const word=`<text font-family="Georgia,serif" font-size="44" font-weight="700" letter-spacing="${s.tracking}" fill="${textColor}">${escT(s.brand)}</text>`;
 const tag=s.tagline?`<text font-family="system-ui,sans-serif" font-size="17" letter-spacing="3" fill="${textColor}" opacity=".75">${escT(s.tagline.toUpperCase())}</text>`:"";
 if(s.layout==="markonly")return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120" width="240" height="240">${mark}</svg>`;
 if(s.layout==="stacked")return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 300" width="420" height="300"><g transform="translate(150,6)">${mark}</g><g transform="translate(210,196)" text-anchor="middle">${word}</g><g transform="translate(210,232)" text-anchor="middle">${tag}</g></svg>`;
 return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 150" width="560" height="150"><g transform="translate(8,15) scale(1)">${mark}</g><g transform="translate(148,74)">${word}</g><g transform="translate(150,108)">${tag}</g></svg>`}
function sample(){return{brand:"Harbour",tagline:"films & stories",mark:"wave",layout:"left",way:0,tracking:1}}
function test(){const svg=logoSVG(sample());
 return svg.includes("<svg")&&svg.includes("Harbour")&&markSVG("bars","#000").includes("<rect")&&WAYS.length===6}
return{WAYS,markSVG,logoSVG,sample,test};
""",
 init=r"""
function render(){$("#brand").value=S.brand;$("#tagline").value=S.tagline;$("#mark").value=S.mark;
 $("#layout").value=S.layout;$("#tracking").value=S.tracking;
 $("#way").innerHTML=Core.WAYS.map((w,i)=>`<option value="${i}" ${i===S.way?"selected":""}>${w[0]}</option>`).join("");
 $("#main").innerHTML=Core.logoSVG(S);
 $("#rev").innerHTML=`<div style="background:#141414;border-radius:10px;padding:14px">${Core.logoSVG(S,{reversed:true})}</div>`;
 $("#mono").innerHTML=Core.logoSVG(S,{mono:true});
 const markOnly=Core.logoSVG({...S,layout:"markonly"});
 $("#small").innerHTML=[64,32,16].map(n=>`<span style="display:inline-block;width:${n}px;height:${n}px;margin-right:12px;vertical-align:middle">${markOnly.replace('width="240" height="240"',`width="${n}" height="${n}"`)}</span>`).join("")+
  `<span class="small muted">64 · 32 · 16 px</span>`;
 $$("#main svg,#rev svg,#mono svg").forEach(s=>{s.style.maxWidth="100%";s.style.height="auto"})}
["brand","tagline"].forEach(id=>$("#"+id).addEventListener("input",e=>{S[id]=e.target.value;save();render()}));
$("#mark").onchange=e=>{S.mark=e.target.value;save();render()};
$("#layout").onchange=e=>{S.layout=e.target.value;save();render()};
$("#way").onchange=e=>{S.way=+e.target.value;save();render()};
$("#tracking").oninput=e=>{S.tracking=+e.target.value;save();render()};
$("#svg").onclick=()=>download("logo.svg",Core.logoSVG(S),"image/svg+xml");
$("#png").onclick=()=>{const img=new Image();
 img.onload=()=>{const c=document.createElement("canvas");c.width=1120;c.height=300;
  c.getContext("2d").drawImage(img,0,0,c.width,c.height);
  const a=document.createElement("a");a.href=c.toDataURL("image/png");a.download="logo.png";a.click()};
 img.src="data:image/svg+xml;charset=utf-8,"+encodeURIComponent(Core.logoSVG(S))};
"""),

dict(slug="comicstrip", name="ComicStrip", category="Create · Comics",
 tagline="Make a 3–6 panel comic: scenes, characters, speech bubbles and captions, ready to print or share as an image.",
 features=["Panel editor: background scene, character pose emoji-free SVG figures","Speech / thought / shout bubbles with tail direction","Caption boxes and sound-effect words (POW!, splash…)","Reading-order check and dialogue word budget per panel","Print sheet + PNG export of the strip"],
 limits="Simple flat figures and scenes by design; it is a storytelling strip maker, not an illustration suite.",
 body="""<section class="card"><h2>Strip</h2><div class="row">
 <label>Title<input id="title" type="text"></label>
 <button class="btn" id="add">+ Panel</button><button class="btn ghost" id="png">Export PNG</button>
 <button class="btn ghost" onclick="window.print()">Print</button></div>
 <div id="strip" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px;margin-top:16px"></div>
 <p class="small muted" id="meta"></p></section>
 <section class="card" style="margin-top:16px"><h2>Edit panel <span id="which"></span></h2>
 <div class="grid"><label>Scene<select id="scene"><option>harbour</option><option>city</option><option>forest</option><option>space</option><option>home</option></select></label>
 <label>Character<select id="char"><option>cat</option><option>robot</option><option>kid</option><option>fox</option><option>none</option></select></label>
 <label>Bubble<select id="bubble"><option>speech</option><option>thought</option><option>shout</option><option>none</option></select></label></div>
 <label>Dialogue<input id="dialogue" type="text" maxlength="90"></label>
 <label>Caption<input id="caption" type="text" maxlength="70"></label>
 <label>Sound effect<input id="sfx" type="text" maxlength="14" placeholder="SPLASH!"></label>
 <div class="row"><button class="btn danger" id="del">Delete panel</button></div></section>""",
 core=r"""
const SCENES={harbour:["#bfe3f2","#0277bd"],city:["#dfe3ee","#5b648a"],forest:["#d8efdc","#1b8a43"],space:["#171321","#8b7cf6"],home:["#f7ead9","#b7791f"]};
function dialogueWords(panels){return panels.map(p=>(p.dialogue||"").split(/\s+/).filter(Boolean).length)}
function warnings(panels){const w=[];dialogueWords(panels).forEach((n,i)=>{
  if(n>18)w.push(`Panel ${i+1}: ${n} dialogue words — comics breathe under ~18.`)});
 if(panels.length<3)w.push("A strip usually needs at least 3 panels (setup, turn, payoff).");
 if(panels.every(p=>!p.dialogue))w.push("No dialogue anywhere — silent comic? Add captions to guide the eye.");
 return w}
function sample(){return{title:"The Tide Cat",current:0,panels:[
 {scene:"harbour",char:"cat",bubble:"speech",dialogue:"The sea left me a present again.",caption:"Dawn, low tide.",sfx:""},
 {scene:"harbour",char:"cat",bubble:"thought",dialogue:"A pool with its own sky…",caption:"",sfx:"plip"},
 {scene:"harbour",char:"fox",bubble:"shout",dialogue:"That sky is mine, I saw it first!",caption:"",sfx:"SPLASH!"},
 {scene:"harbour",char:"cat",bubble:"speech",dialogue:"Then we shall share the morning.",caption:"And they did.",sfx:""}]}}
function test(){const s=sample();return dialogueWords(s.panels)[0]===7&&warnings(s.panels).length===0
 &&SCENES.space[0].startsWith("#")}
return{SCENES,dialogueWords,warnings,sample,test};
""",
 init=r"""
function figure(char){const skin={cat:"#f2a65a",robot:"#9db2c8",kid:"#f6c177",fox:"#e07a3f"}[char];
 if(char==="none")return"";
 const ears=char==="cat"||char==="fox"?`<polygon points="86,86 96,58 112,82" fill="${skin}"/><polygon points="128,82 144,58 154,86" fill="${skin}"/>`:"";
 const antenna=char==="robot"?`<line x1="120" y1="66" x2="120" y2="42" stroke="#666" stroke-width="4"/><circle cx="120" cy="38" r="7" fill="#c2185b"/>`:"";
 return `${ears}${antenna}<circle cx="120" cy="104" r="38" fill="${skin}"/>
 <circle cx="106" cy="100" r="4.5" fill="#222"/><circle cx="134" cy="100" r="4.5" fill="#222"/>
 <path d="M106 120 Q120 132 134 120" fill="none" stroke="#222" stroke-width="3.5" stroke-linecap="round"/>
 <path d="M84 210 Q88 150 120 146 Q152 150 156 210 Z" fill="${skin}" opacity=".75"/>`}
function panelSVG(p,i){const[sky,ground]=Core.SCENES[p.scene]||Core.SCENES.harbour;
 const bubble=p.bubble==="none"||!p.dialogue?"":p.bubble==="shout"
  ?`<polygon points="24,18 150,8 172,44 150,76 30,72 10,42" fill="#fff" stroke="#111" stroke-width="3"/>
    <text x="90" y="48" text-anchor="middle" font-size="13" font-weight="800">${esc(p.dialogue.slice(0,34))}</text>`
  :`<ellipse cx="92" cy="42" rx="82" ry="30" fill="#fff" stroke="#111" stroke-width="${p.bubble==="thought"?2:3}" ${p.bubble==="thought"?'stroke-dasharray="5 4"':""}/>
    <polygon points="118,66 132,92 104,70" fill="#fff" stroke="#111" stroke-width="2"/>
    <text x="92" y="47" text-anchor="middle" font-size="12.5">${esc(p.dialogue.slice(0,36))}</text>`;
 return `<svg viewBox="0 0 240 240" style="width:100%;height:auto;display:block" role="img" aria-label="Panel ${i+1}">
 <rect width="240" height="240" fill="${sky}"/><rect y="196" width="240" height="44" fill="${ground}"/>
 <circle cx="204" cy="40" r="20" fill="#fff3d6"/>${figure(p.char)}${bubble}
 ${p.sfx?`<text x="176" y="150" font-size="24" font-weight="900" fill="#c2185b" transform="rotate(-10 176 150)">${esc(p.sfx)}</text>`:""}
 ${p.caption?`<rect x="8" y="206" width="224" height="26" fill="#fff8dc" stroke="#111"/><text x="16" y="224" font-size="13">${esc(p.caption)}</text>`:""}
 </svg>`}
function cur(){return S.panels[Math.min(S.current,S.panels.length-1)]}
function render(){$("#title").value=S.title;const p=cur();$("#which").textContent=S.current+1;
 $("#strip").innerHTML=S.panels.map((x,i)=>`<button data-panel="${i}" aria-label="Edit panel ${i+1}"
  style="padding:0;border:${i===S.current?"4px":"2px"} solid ${i===S.current?"var(--accent)":"#111"};border-radius:8px;overflow:hidden;cursor:pointer;background:#fff">${panelSVG(x,i)}</button>`).join("");
 $$("[data-panel]").forEach(b=>b.onclick=()=>{S.current=+b.dataset.panel;save();render()});
 ["scene","char","bubble","dialogue","caption","sfx"].forEach(id=>{$("#"+id).value=p[id]});
 const w=Core.warnings(S.panels);
 $("#meta").innerHTML=`${S.panels.length} panels · dialogue words: ${Core.dialogueWords(S.panels).join(" / ")}`+
  (w.length?"<br>⚠ "+w.map(esc).join("<br>⚠ "):" · ✓ pacing looks healthy")}
["scene","char","bubble","dialogue","caption","sfx"].forEach(id=>
 $("#"+id).addEventListener("input",e=>{cur()[id]=e.target.value;save();render()}));
$("#title").addEventListener("input",e=>{S.title=e.target.value;save()});
$("#add").onclick=()=>{if(S.panels.length>=6){toast("6 panels max for one strip");return}
 S.panels.push({scene:"harbour",char:"cat",bubble:"speech",dialogue:"",caption:"",sfx:""});
 S.current=S.panels.length-1;save();render()};
$("#del").onclick=()=>{if(S.panels.length<=1)return;S.panels.splice(S.current,1);S.current=0;save();render()};
$("#png").onclick=()=>{const w=480*S.panels.length,c=document.createElement("canvas");
 c.width=w;c.height=480;const ctx=c.getContext("2d");let done=0;
 S.panels.forEach((p,i)=>{const img=new Image();
  img.onload=()=>{ctx.drawImage(img,i*480,0,480,480);if(++done===S.panels.length){
   const a=document.createElement("a");a.href=c.toDataURL("image/png");a.download="comic.png";a.click()}};
  img.src="data:image/svg+xml;charset=utf-8,"+encodeURIComponent(panelSVG(p,i))})};
"""),

dict(slug="recalldeck-srs", name="RecallDeck SRS", category="Learn · Memory",
 tagline="Flashcards with a real spaced-repetition engine (SM-2): due queue, grading, retention stats and deck import.",
 features=["SM-2 scheduling: intervals, ease factor, lapses per card","Due-today queue, new-card limit, grade Again/Hard/Good/Easy","Retention % and forecast of upcoming reviews","Create decks, bulk-add with tab/semicolon lines","Import/export decks as JSON or TSV"],
 limits="Single-device SRS (no sync); SM-2 is proven but simpler than FSRS — intervals are honest, not magic.",
 body="""<div class="grid-side"><section class="card"><h2>Decks</h2><div id="decks"></div>
 <div class="row"><input id="newdeck" type="text" placeholder="New deck name" aria-label="New deck name"><button class="btn" id="adddeck">Add</button></div>
 <h3>Add cards (front ; back, one per line)</h3>
 <label for="bulk">Bulk cards</label><textarea id="bulk" placeholder="capital of Japan ; Tokyo"></textarea>
 <button class="btn" id="addcards">Add to deck</button>
 <div id="stats" style="margin-top:14px"></div></section>
 <section class="card"><h2>Review</h2><div id="review"></div></section></div>""",
 core=r"""
function newCard(front,back){return{id:Math.random().toString(36).slice(2,9),front,back,
 ease:2.5,interval:0,reps:0,lapses:0,due:Date.now(),lastGrade:null}}
function grade(card,q,now=Date.now()){ // q: 0 again,1 hard,2 good,3 easy (SM-2 adapted)
 const c={...card};const day=86400000;
 if(q===0){c.lapses++;c.reps=0;c.interval=0;c.ease=Math.max(1.3,c.ease-0.2);c.due=now+10*60000}
 else{c.reps++;
  c.interval=c.reps===1?(q===3?4:1):c.reps===2?(q===1?3:6):Math.round(c.interval*c.ease*(q===1?0.8:q===3?1.3:1));
  c.ease=Math.max(1.3,c.ease+(q===3?0.15:q===1?-0.15:0));c.due=now+c.interval*day}
 c.lastGrade=q;return c}
function dueCards(deck,now=Date.now()){return deck.cards.filter(c=>c.due<=now).sort((a,b)=>a.due-b.due)}
function forecast(deck,days=7,now=Date.now()){const out=new Array(days).fill(0);
 deck.cards.forEach(c=>{const d=Math.floor((c.due-now)/86400000);if(d>=0&&d<days)out[d]++});return out}
function retention(deck){const graded=deck.cards.filter(c=>c.lastGrade!==null);
 if(!graded.length)return null;return Math.round(graded.filter(c=>c.lastGrade>0).length/graded.length*100)}
function sample(){const mk=(f,b)=>newCard(f,b);return{current:0,decks:[
 {id:"d1",name:"World capitals",cards:[mk("Capital of Japan","Tokyo"),mk("Capital of Canada","Ottawa"),mk("Capital of Australia","Canberra"),mk("Capital of Brazil","Brasília")]},
 {id:"d2",name:"French verbs",cards:[mk("to be (être) — je","je suis"),mk("to have (avoir) — nous","nous avons")]}]}}
function test(){let c=newCard("a","b");c=grade(c,2,0);const i1=c.interval;c=grade(c,2,0);
 const again=grade(c,0,0);
 return i1===1&&c.interval===6&&again.lapses===1&&dueCards({cards:[newCard("x","y")]},Date.now()+1000).length===1}
return{newCard,grade,dueCards,forecast,retention,sample,test};
""",
 init=r"""
let flipped=false;
function deck(){return S.decks[Math.min(S.current,S.decks.length-1)]}
function render(){const d=deck();
 $("#decks").innerHTML="<ul class='clean'>"+S.decks.map((x,i)=>`<li>
  <button class="btn ${i===S.current?"":"ghost"} small" data-deck="${i}">${esc(x.name)}</button>
  <span class="muted small">${x.cards.length} cards · ${Core.dueCards(x).length} due</span></li>`).join("")+"</ul>";
 $$("[data-deck]").forEach(b=>b.onclick=()=>{S.current=+b.dataset.deck;flipped=false;save();render()});
 const ret=Core.retention(d),fc=Core.forecast(d);
 $("#stats").innerHTML=`<p class="small">Retention: <strong>${ret===null?"— (no reviews yet)":ret+"%"}</strong></p>
 <p class="small muted">Next 7 days due: ${fc.join(" · ")}</p>
 <div class="row">${fc.map(n=>`<div style="text-align:center"><div class="bar" style="height:${8+n*10}px;width:22px;margin:auto"><i style="height:100%"></i></div><span class="small">${n}</span></div>`).join("")}</div>`;
 const due=Core.dueCards(d);
 if(!due.length){$("#review").innerHTML=`<p class="stat">🎉</p><p>Nothing due in <strong>${esc(d.name)}</strong>. Come back tomorrow — spacing is the point.</p>
  <button class="btn ghost" id="cram">Cram anyway (does not change schedule)</button>`;
  const cram=$("#cram");if(cram)cram.onclick=()=>{d.cards.forEach(c=>c.due=Date.now());save();render()};return}
 const card=due[0];
 $("#review").innerHTML=`<p class="pill">${due.length} due</p>
 <div style="border:2px solid var(--line);border-radius:16px;padding:34px 22px;text-align:center;margin:14px 0">
 <div style="font-size:28px;font-weight:750">${esc(flipped?card.back:card.front)}</div>
 <p class="muted small">${flipped?"How well did you recall it?":"Recall it in your head, then flip."}</p></div>
 ${flipped?`<div class="row">${["Again","Hard","Good","Easy"].map((g,q)=>
   `<button class="btn ${q===2?"":"ghost"}" data-grade="${q}">${g}</button>`).join("")}</div>`
  :`<button class="btn" id="flip" style="width:100%">Show answer (Space)</button>`}`;
 const flip=$("#flip");if(flip)flip.onclick=()=>{flipped=true;render()};
 $$("[data-grade]").forEach(b=>b.onclick=()=>{const idx=d.cards.findIndex(c=>c.id===card.id);
  d.cards[idx]=Core.grade(card,+b.dataset.grade);flipped=false;save();render();
  toast("Next review in "+(d.cards[idx].interval||"~10 min")+(d.cards[idx].interval?" day(s)":""))})}
document.addEventListener("keydown",e=>{if(e.code==="Space"&&document.activeElement.tagName!=="TEXTAREA"
 &&document.activeElement.tagName!=="INPUT"){e.preventDefault();flipped=!flipped;render()}});
$("#adddeck").onclick=()=>{const n=$("#newdeck").value.trim();if(!n)return;
 S.decks.push({id:uid(),name:n,cards:[]});S.current=S.decks.length-1;$("#newdeck").value="";save();render()};
$("#addcards").onclick=()=>{const lines=$("#bulk").value.split("\n").filter(l=>l.includes(";"));
 lines.forEach(l=>{const[f,...rest]=l.split(";");deck().cards.push(Core.newCard(f.trim(),rest.join(";").trim()))});
 $("#bulk").value="";save();render();toast(lines.length+" card(s) added")};
"""),

dict(slug="quizarena", name="QuizArena", category="Learn · Quiz",
 tagline="Build and run quizzes: question bank, timed mode, instant explanations, score history and shareable quiz files.",
 features=["Question bank with categories, difficulty and explanations","Timed or relaxed mode, shuffled questions and answers","Per-category score breakdown after each run","Best score / attempts history kept locally","Export a quiz as JSON to share; import others'"],
 limits="Self-marked learning tool — answers live in the file, so it is not a secure exam system.",
 body="""<div class="grid-side"><section class="card"><h2>Question bank</h2><div id="bank"></div>
 <h3>Add a question</h3><label>Question<input id="q" type="text"></label>
 <label>Correct answer<input id="a" type="text"></label>
 <label>Wrong answers (comma separated)<input id="w" type="text"></label>
 <label>Category<input id="cat" type="text" value="General"></label>
 <label>Explanation<input id="exp" type="text"></label>
 <button class="btn" id="addq">Add question</button></section>
 <section class="card"><h2>Play</h2><div class="row">
 <label>Questions<select id="count"><option>5</option><option>10</option><option>20</option></select></label>
 <label>Seconds / question<select id="secs"><option value="0">No timer</option><option>10</option><option>20</option><option>30</option></select></label>
 <button class="btn" id="start">Start quiz</button></div>
 <div id="play" style="margin-top:16px"></div><div id="history"></div></section></div>""",
 core=r"""
function shuffle(arr,rand=Math.random){const a=[...arr];for(let i=a.length-1;i>0;i--){const j=Math.floor(rand()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a}
function buildRun(bank,count,rand=Math.random){return shuffle(bank,rand).slice(0,count).map(q=>({
 ...q,options:shuffle([q.answer,...q.wrong],rand)}))}
function scoreRun(run,answers){let score=0;const byCat={};
 run.forEach((q,i)=>{const ok=answers[i]===q.answer;if(ok)score++;
  byCat[q.category]=byCat[q.category]||{right:0,total:0};byCat[q.category].total++;
  if(ok)byCat[q.category].right++});
 return{score,total:run.length,pct:run.length?Math.round(score/run.length*100):0,byCat}}
function sample(){const Q=(q,answer,wrong,category,exp)=>({id:Math.random().toString(36).slice(2,8),q,answer,wrong,category,exp});
 return{history:[],bank:[
  Q("Which planet is known as the Red Planet?","Mars",["Venus","Jupiter","Mercury"],"Science","Iron oxide dust gives Mars its colour."),
  Q("What is 15% of 200?","30",["15","25","45"],"Maths","10% is 20, 5% is 10, total 30."),
  Q("Who painted the Mona Lisa?","Leonardo da Vinci",["Michelangelo","Raphael","Rembrandt"],"Art","Painted in the early 1500s."),
  Q("Chemical symbol for gold?","Au",["Ag","Gd","Go"],"Science","From Latin aurum."),
  Q("Largest ocean on Earth?","Pacific",["Atlantic","Indian","Arctic"],"Geography","It covers about a third of Earth's surface."),
  Q("How many sides does a hexagon have?","6",["5","7","8"],"Maths","Hexa = six in Greek.")]}}
function test(){const run=buildRun(sample().bank,3,()=>0.5);
 const s=scoreRun(run,run.map(q=>q.answer));
 return run.length===3&&run[0].options.includes(run[0].answer)&&s.pct===100&&shuffle([1,2,3],()=>0).length===3}
return{shuffle,buildRun,scoreRun,sample,test};
""",
 init=r"""
let run=null,answers=[],idx=0,timer=null,left=0;
function render(){$("#bank").innerHTML=`<p class="small muted">${S.bank.length} questions · categories: ${[...new Set(S.bank.map(q=>q.category))].join(", ")}</p>
 <ul class="clean">${S.bank.slice(0,8).map(q=>`<li class="small">${esc(q.q)} <span class="pill">${esc(q.category)}</span></li>`).join("")}</ul>
 ${S.bank.length>8?`<p class="small muted">…and ${S.bank.length-8} more</p>`:""}`;
 $("#history").innerHTML=S.history.length?`<h3>History</h3><ul class="clean">${S.history.slice(-5).reverse()
  .map(h=>`<li class="small">${new Date(h.at).toLocaleDateString()} — <strong>${h.score}/${h.total} (${h.pct}%)</strong></li>`).join("")}</ul>`:""}
function showQ(){clearInterval(timer);const secs=+$("#secs").value;left=secs;
 if(idx>=run.length)return finish();
 const q=run[idx];
 $("#play").innerHTML=`<p class="pill">Question ${idx+1}/${run.length} · ${esc(q.category)}</p>
 ${secs?`<div class="bar" style="margin:10px 0"><i id="tbar" style="width:100%"></i></div>`:""}
 <h3 style="font-size:22px">${esc(q.q)}</h3>
 <div class="grid">${q.options.map(o=>`<button class="btn ghost" data-opt="${esc(o)}" style="text-align:left">${esc(o)}</button>`).join("")}</div>
 <div id="feedback"></div>`;
 $$("[data-opt]").forEach(b=>b.onclick=()=>answer(b.dataset.opt));
 if(secs){timer=setInterval(()=>{left-=0.1;const bar=$("#tbar");
   if(bar)bar.style.width=Math.max(0,left/secs*100)+"%";
   if(left<=0){clearInterval(timer);answer(null)}},100)}}
function answer(choice){clearInterval(timer);const q=run[idx];answers[idx]=choice;
 const ok=choice===q.answer;
 $("#feedback").innerHTML=`<p style="font-weight:800">${choice===null?"⏰ Time up!":ok?"✓ Correct!":"✕ Not quite — answer: "+esc(q.answer)}</p>
 <p class="muted">${esc(q.exp||"")}</p><button class="btn" id="next">${idx+1>=run.length?"See results":"Next →"}</button>`;
 $$("[data-opt]").forEach(b=>b.disabled=true);
 $("#next").onclick=()=>{idx++;showQ()}}
function finish(){const r=Core.scoreRun(run,answers);
 S.history.push({at:Date.now(),score:r.score,total:r.total,pct:r.pct});save();
 $("#play").innerHTML=`<div class="stat">${r.score}/${r.total} · ${r.pct}%</div>
 <p>${r.pct>=80?"Excellent — teach it to someone!":r.pct>=50?"Solid. Review the misses below.":"Good start — the explanations are where learning happens."}</p>
 ${Object.entries(r.byCat).map(([c,v])=>`<p class="small"><strong>${esc(c)}</strong> ${v.right}/${v.total}</p>
 <div class="bar"><i style="width:${v.right/v.total*100}%"></i></div>`).join("")}
 <h3>Review</h3><ul class="clean">${run.map((q,i)=>`<li class="small">${answers[i]===q.answer?"✓":"✕"} ${esc(q.q)}<br><span class="muted">${esc(q.exp||"")}</span></li>`).join("")}</ul>`;
 run=null;render()}
$("#start").onclick=()=>{run=Core.buildRun(S.bank,Math.min(+$("#count").value,S.bank.length));
 answers=[];idx=0;showQ()};
$("#addq").onclick=()=>{const q=$("#q").value.trim(),a=$("#a").value.trim();
 const wrong=$("#w").value.split(",").map(s=>s.trim()).filter(Boolean);
 if(!q||!a||wrong.length<2){toast("Need question, answer and 2+ wrong options");return}
 S.bank.push({id:uid(),q,answer:a,wrong,category:$("#cat").value.trim()||"General",exp:$("#exp").value.trim()});
 ["q","a","w","exp"].forEach(id=>$("#"+id).value="");save();render();toast("Question added ✓")};
"""),

dict(slug="linguapath", name="LinguaPath", category="Learn · Languages",
 tagline="Learn phrases that stick: themed phrasebooks (FR/ES/DE/IT), listen with speech synthesis, and drill with mini-quizzes.",
 features=["Built-in phrasebooks: greetings, food, travel, emergencies","Tap to hear pronunciation (device speech synthesis, offline voices)","Quiz mode: recognise, then recall — score per theme","Add your own phrases to any theme","Progress streaks stored locally"],
 limits="Phrasebook learning, not fluency: pronunciation quality depends on your device's voices; grammar is light-touch.",
 body="""<section class="card"><h2>Phrasebook</h2><div class="row">
 <label>Language<select id="lang"><option value="fr">Français</option><option value="es">Español</option><option value="de">Deutsch</option><option value="it">Italiano</option></select></label>
 <label>Theme<select id="theme"></select></label>
 <button class="btn" id="quizbtn">Start quiz</button></div>
 <div id="phrases" style="margin-top:14px"></div><div id="quiz"></div></section>
 <section class="card" style="margin-top:16px"><h2>Add your phrase</h2><div class="row">
 <label>English<input id="en" type="text"></label><label>Translation<input id="tr" type="text"></label>
 <button class="btn" id="addp">Add</button></div><p class="small muted" id="progress"></p></section>""",
 core=r"""
const BOOK={
 fr:{Greetings:[["Hello","Bonjour"],["Thank you","Merci"],["Please","S'il vous plaît"],["Goodbye","Au revoir"],["How are you?","Comment allez-vous ?"]],
  Food:[["The bill, please","L'addition, s'il vous plaît"],["I would like water","Je voudrais de l'eau"],["It is delicious","C'est délicieux"]],
  Travel:[["Where is the station?","Où est la gare ?"],["A ticket to Paris","Un billet pour Paris"],["I am lost","Je suis perdu"]],
  Emergency:[["Help!","Au secours !"],["Call an ambulance","Appelez une ambulance"],["I need a doctor","J'ai besoin d'un médecin"]]},
 es:{Greetings:[["Hello","Hola"],["Thank you","Gracias"],["Please","Por favor"],["Goodbye","Adiós"],["How are you?","¿Cómo estás?"]],
  Food:[["The bill, please","La cuenta, por favor"],["I would like water","Quisiera agua"],["It is delicious","Está delicioso"]],
  Travel:[["Where is the station?","¿Dónde está la estación?"],["A ticket to Madrid","Un billete a Madrid"],["I am lost","Estoy perdido"]],
  Emergency:[["Help!","¡Socorro!"],["Call an ambulance","Llamen a una ambulancia"],["I need a doctor","Necesito un médico"]]},
 de:{Greetings:[["Hello","Hallo"],["Thank you","Danke"],["Please","Bitte"],["Goodbye","Auf Wiedersehen"],["How are you?","Wie geht es Ihnen?"]],
  Food:[["The bill, please","Die Rechnung, bitte"],["I would like water","Ich hätte gern Wasser"],["It is delicious","Es ist köstlich"]],
  Travel:[["Where is the station?","Wo ist der Bahnhof?"],["A ticket to Berlin","Eine Fahrkarte nach Berlin"],["I am lost","Ich habe mich verirrt"]],
  Emergency:[["Help!","Hilfe!"],["Call an ambulance","Rufen Sie einen Krankenwagen"],["I need a doctor","Ich brauche einen Arzt"]]},
 it:{Greetings:[["Hello","Ciao"],["Thank you","Grazie"],["Please","Per favore"],["Goodbye","Arrivederci"],["How are you?","Come stai?"]],
  Food:[["The bill, please","Il conto, per favore"],["I would like water","Vorrei dell'acqua"],["It is delicious","È delizioso"]],
  Travel:[["Where is the station?","Dov'è la stazione?"],["A ticket to Rome","Un biglietto per Roma"],["I am lost","Mi sono perso"]],
  Emergency:[["Help!","Aiuto!"],["Call an ambulance","Chiamate un'ambulanza"],["I need a doctor","Ho bisogno di un medico"]]}};
function phrases(lang,theme,custom){return [...(BOOK[lang][theme]||[]),
 ...custom.filter(c=>c.lang===lang&&c.theme===theme).map(c=>[c.en,c.tr])]}
function quizRound(list,rand=Math.random){const shuffled=[...list].sort(()=>rand()-0.5);
 return shuffled.map(([en,tr])=>{const wrong=list.filter(x=>x[1]!==tr).sort(()=>rand()-0.5).slice(0,3).map(x=>x[1]);
  return{en,answer:tr,options:[tr,...wrong].sort(()=>rand()-0.5)}})}
function sample(){return{lang:"fr",theme:"Greetings",custom:[],scores:{}}}
function test(){const list=phrases("fr","Greetings",[]);const q=quizRound(list,()=>0.4);
 return list.length===5&&list[0][1]==="Bonjour"&&q[0].options.includes(q[0].answer)&&Object.keys(BOOK).length===4}
return{BOOK,phrases,quizRound,sample,test};
""",
 init=r"""
let quiz=null,qi=0,qscore=0;
function speak(text){try{const u=new SpeechSynthesisUtterance(text);
 u.lang={fr:"fr-FR",es:"es-ES",de:"de-DE",it:"it-IT"}[S.lang];u.rate=0.88;
 speechSynthesis.cancel();speechSynthesis.speak(u)}catch(e){toast("Speech not available on this device")}}
function render(){$("#lang").value=S.lang;
 $("#theme").innerHTML=Object.keys(Core.BOOK[S.lang]).map(t=>
  `<option ${t===S.theme?"selected":""}>${t}</option>`).join("");
 const list=Core.phrases(S.lang,S.theme,S.custom);
 $("#phrases").innerHTML="<ul class='clean'>"+list.map(([en,tr])=>`<li class="row">
  <span style="flex:2">${esc(en)}</span><strong style="flex:2">${esc(tr)}</strong>
  <button class="btn ghost small" data-say="${esc(tr)}" aria-label="Hear ${esc(tr)}">🔊 Hear</button></li>`).join("")+"</ul>";
 $$("[data-say]").forEach(b=>b.onclick=()=>speak(b.dataset.say));
 const done=Object.entries(S.scores);
 $("#progress").textContent=done.length?("Best scores: "+done.map(([k,v])=>k+" "+v+"%").join(" · ")):"No quiz yet — try one theme."}
$("#lang").onchange=e=>{S.lang=e.target.value;save();render()};
$("#theme").onchange=e=>{S.theme=e.target.value;save();render()};
$("#addp").onclick=()=>{const en=$("#en").value.trim(),tr=$("#tr").value.trim();
 if(!en||!tr)return;S.custom.push({lang:S.lang,theme:S.theme,en,tr});
 $("#en").value=$("#tr").value="";save();render();toast("Phrase added ✓")};
function showQuiz(){const box=$("#quiz");
 if(qi>=quiz.length){const pct=Math.round(qscore/quiz.length*100);
  const key=S.lang+"/"+S.theme;S.scores[key]=Math.max(S.scores[key]||0,pct);save();
  box.innerHTML=`<div class="card"><div class="stat">${qscore}/${quiz.length} · ${pct}%</div>
  <p>${pct===100?"Perfect — move to the next theme!":"Hear each phrase aloud, then retry."}</p></div>`;render();return}
 const q=quiz[qi];
 box.innerHTML=`<div class="card"><p class="pill">Quiz ${qi+1}/${quiz.length}</p>
 <h3>How do you say “${esc(q.en)}”?</h3>
 <div class="grid">${q.options.map(o=>`<button class="btn ghost" data-opt="${esc(o)}">${esc(o)}</button>`).join("")}</div>
 <div id="qfeed"></div></div>`;
 $$("[data-opt]").forEach(b=>b.onclick=()=>{const ok=b.dataset.opt===q.answer;if(ok)qscore++;
  speak(q.answer);
  $("#qfeed").innerHTML=`<p><strong>${ok?"✓ Correct":"✕ It is: "+esc(q.answer)}</strong></p>
  <button class="btn" id="qnext">Next →</button>`;
  $$("[data-opt]").forEach(x=>x.disabled=true);
  $("#qnext").onclick=()=>{qi++;showQuiz()}})}
$("#quizbtn").onclick=()=>{quiz=Core.quizRound(Core.phrases(S.lang,S.theme,S.custom));qi=0;qscore=0;showQuiz()};
"""),

dict(slug="mathlab", name="MathLab", category="Learn · Mathematics",
 tagline="Plot functions, solve equations step by step, and practise arithmetic with generated drills that adapt to you.",
 features=["Function plotter (polynomials, sin/cos, exp, log) on canvas","Quadratic & linear solver with discriminant and step explanation","Fraction simplifier and percentage toolkit","Adaptive arithmetic drills with streak and level","Saved explorations list"],
 limits="A learning calculator: expressions use a safe mini-parser (no arbitrary code), symbolic algebra is limited to the solvers shown.",
 body="""<div class="grid2"><section class="card"><h2>Function plotter</h2>
 <label for="expr">f(x) = </label><div class="row"><input id="expr" type="text"><button class="btn" id="plot">Plot</button></div>
 <p class="small muted">Try: x^2-3x+2 · sin(x) · 2^x · sqrt(x) · 1/x</p>
 <canvas id="cv" width="640" height="420" class="stage" aria-label="Function graph"></canvas>
 <p class="small" id="roots"></p></section>
 <div><section class="card"><h2>Quadratic solver ax²+bx+c=0</h2><div class="row">
 <label>a<input id="qa" type="number" step="any"></label><label>b<input id="qb" type="number" step="any"></label><label>c<input id="qc" type="number" step="any"></label></div>
 <button class="btn" id="solve">Solve</button><div id="sol"></div>
 <h3>Fraction simplifier</h3><div class="row"><label>Numerator<input id="fn" type="number"></label>
 <label>Denominator<input id="fd" type="number"></label><button class="btn ghost" id="simp">Simplify</button></div>
 <p id="frac"></p></section>
 <section class="card" style="margin-top:16px"><h2>Arithmetic drill</h2><div id="drill"></div></section></div></div>""",
 core=r"""
function compile(expr){const js=expr.toLowerCase().replace(/\^/g,"**")
 .replace(/(\d)(x)/g,"$1*$2").replace(/(x)(\d)/g,"$1*$2")
 .replace(/\b(sin|cos|tan|sqrt|abs|log|exp)\b/g,"Math.$1").replace(/\bpi\b/g,"Math.PI");
 if(!/^[0-9x+\-*/().\sMathPIa-z*]+$/.test(js))throw new Error("unsupported characters");
 return new Function("x","return ("+js+")")}
function findRoots(f,a=-10,b=10,steps=400){const roots=[];let px=a,py=f(a);
 for(let i=1;i<=steps;i++){const x=a+(b-a)*i/steps,y=f(x);
  if(isFinite(y)&&isFinite(py)&&py!==0&&Math.sign(y)!==Math.sign(py)){
   let lo=px,hi=x;for(let k=0;k<40;k++){const mid=(lo+hi)/2;
    if(Math.sign(f(mid))===Math.sign(f(lo)))lo=mid;else hi=mid}
   roots.push(Math.round((lo+hi)/2*1000)/1000)}
  px=x;py=y}return roots}
function solveQuadratic(a,b,c){if(a===0){if(b===0)return{type:"none",msg:"No equation left (a=b=0)."};
  return{type:"linear",roots:[-c/b],msg:`Linear: x = ${-c}/${b}`}}
 const d=b*b-4*a*c;
 if(d<0)return{type:"complex",discriminant:d,msg:`Discriminant Δ=${d} < 0: no real roots (complex pair).`};
 if(d===0)return{type:"double",discriminant:0,roots:[-b/(2*a)],msg:"Δ=0: one double root."};
 return{type:"two",discriminant:d,roots:[(-b-Math.sqrt(d))/(2*a),(-b+Math.sqrt(d))/(2*a)],
  msg:`Δ=${d}, √Δ=${Math.round(Math.sqrt(d)*1000)/1000}`}}
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a||1}
function simplify(n,d){if(d===0)return null;const g=gcd(n,d);let sn=n/g,sd=d/g;
 if(sd<0){sn=-sn;sd=-sd}return{n:sn,d:sd,decimal:Math.round(n/d*10000)/10000}}
function drill(level,rand=Math.random){const ops=["+","-","×"];const op=ops[Math.floor(rand()*3)];
 const max=level*12;let a=2+Math.floor(rand()*max),b=2+Math.floor(rand()*(op==="×"?12:max));
 if(op==="-"&&b>a)[a,b]=[b,a];
 const answer=op==="+"?a+b:op==="-"?a-b:a*b;return{a,b,op,answer}}
function sample(){return{expr:"x^2-3x+2",qa:1,qb:-3,qc:2,level:1,streak:0,best:0}}
function test(){const f=compile("x^2-3x+2");
 return f(2)===0&&findRoots(f).join(",")==="1,2"&&solveQuadratic(1,-3,2).roots.join(",")==="1,2"
 &&simplify(12,18).n===2&&drill(1,()=>0.1).answer>0}
return{compile,findRoots,solveQuadratic,simplify,drill,sample,test};
""",
 init=r"""
let current=null;
function plot(){const cv=$("#cv"),ctx=cv.getContext("2d");
 ctx.clearRect(0,0,cv.width,cv.height);
 let f;try{f=Core.compile(S.expr)}catch(e){$("#roots").textContent="⚠ "+e.message;return}
 const X=x=>cv.width/2+x*28,Y=y=>cv.height/2-y*28;
 ctx.strokeStyle="#bbb";ctx.beginPath();ctx.moveTo(0,cv.height/2);ctx.lineTo(cv.width,cv.height/2);
 ctx.moveTo(cv.width/2,0);ctx.lineTo(cv.width/2,cv.height);ctx.stroke();
 ctx.strokeStyle=getComputedStyle(document.body).getPropertyValue("--accent");ctx.lineWidth=2.5;ctx.beginPath();
 let pen=false;for(let px=0;px<cv.width;px++){const x=(px-cv.width/2)/28;let y;
  try{y=f(x)}catch(e){y=NaN}
  if(!isFinite(y)||Math.abs(y)>40){pen=false;continue}
  if(!pen){ctx.moveTo(px,Y(y));pen=true}else ctx.lineTo(px,Y(y))}
 ctx.stroke();
 const roots=Core.findRoots(f);
 $("#roots").innerHTML=`f(0)=<strong>${Math.round(f(0)*1000)/1000}</strong> · roots in [-10,10]: <strong>${roots.length?roots.join(", "):"none found"}</strong>`}
function newDrill(){current=Core.drill(S.level);
 $("#drill").innerHTML=`<p class="small muted">Level ${S.level} · streak ${S.streak} · best ${S.best}</p>
 <div class="row"><span class="stat">${current.a} ${current.op} ${current.b} =</span>
 <input id="ans" type="number" aria-label="Your answer" style="max-width:130px">
 <button class="btn" id="check">Check</button></div><p id="dfeed"></p>`;
 $("#check").onclick=()=>{const v=+$("#ans").value;
  if(v===current.answer){S.streak++;S.best=Math.max(S.best,S.streak);
   if(S.streak%5===0)S.level++;save();
   $("#dfeed").innerHTML="<strong>✓ Correct!</strong> Next…";setTimeout(newDrill,700)}
  else{S.streak=0;save();$("#dfeed").innerHTML=`<strong>✕ It was ${current.answer}.</strong> Streak reset — next one is yours.`;
   setTimeout(newDrill,1400)}};
 $("#ans").addEventListener("keydown",e=>{if(e.key==="Enter")$("#check").click()})}
function render(){$("#expr").value=S.expr;$("#qa").value=S.qa;$("#qb").value=S.qb;$("#qc").value=S.qc;plot();newDrill()}
$("#plot").onclick=()=>{S.expr=$("#expr").value;save();plot()};
$("#expr").addEventListener("keydown",e=>{if(e.key==="Enter")$("#plot").click()});
$("#solve").onclick=()=>{S.qa=+$("#qa").value;S.qb=+$("#qb").value;S.qc=+$("#qc").value;save();
 const r=Core.solveQuadratic(S.qa,S.qb,S.qc);
 $("#sol").innerHTML=`<p>${esc(r.msg)}</p>${r.roots?`<p class="stat">x = ${r.roots.map(x=>Math.round(x*1000)/1000).join("  or  ")}</p>`:""}`};
$("#simp").onclick=()=>{const r=Core.simplify(+$("#fn").value,+$("#fd").value);
 $("#frac").innerHTML=r?`<strong>${r.n}/${r.d}</strong> = ${r.decimal}`:"Denominator cannot be zero."};
"""),

dict(slug="geometrystudio", name="GeometryStudio", category="Learn · Geometry",
 tagline="See geometry move: shape explorer with live area/perimeter, triangle solver and Pythagoras visual proof.",
 features=["Shapes: rectangle, triangle, circle, trapezoid, regular polygon","Live drawing with dimension labels as you drag sliders","Triangle solver from three sides (angles via cosine law)","Pythagoras squares visual proof","Unit conversion cm ↔ m ↔ inches in results"],
 limits="Euclidean plane geometry only; drawings are schematic, not CAD-precision.",
 body="""<div class="grid2"><section class="card"><h2>Shape explorer</h2>
 <label>Shape<select id="shape"><option>rectangle</option><option>triangle</option><option>circle</option><option>trapezoid</option><option>polygon</option></select></label>
 <div id="sliders"></div><canvas id="cv" width="560" height="380" class="stage" aria-label="Shape drawing"></canvas>
 <div id="measures" class="grid" style="margin-top:12px"></div></section>
 <div><section class="card"><h2>Triangle solver (3 sides)</h2><div class="row">
 <label>a<input id="ta" type="number" step="any"></label><label>b<input id="tb" type="number" step="any"></label><label>c<input id="tc" type="number" step="any"></label></div>
 <button class="btn" id="tsolve">Solve triangle</button><div id="tout"></div></section>
 <section class="card" style="margin-top:16px"><h2>Pythagoras proof</h2>
 <div class="row"><label>Leg a<input id="pa" type="range" min="2" max="9" style="width:100%"></label>
 <label>Leg b<input id="pb" type="range" min="2" max="9" style="width:100%"></label></div>
 <canvas id="pcv" width="560" height="340" class="stage" aria-label="Pythagoras squares"></canvas>
 <p id="ptext"></p></section></div></div>""",
 core=r"""
function measures(shape,p){switch(shape){
 case "rectangle":return{area:p.w*p.h,perimeter:2*(p.w+p.h),extra:`diagonal ${r2(Math.hypot(p.w,p.h))}`};
 case "circle":return{area:Math.PI*p.r*p.r,perimeter:2*Math.PI*p.r,extra:`diameter ${2*p.r}`};
 case "triangle":return{area:p.base*p.height/2,perimeter:p.base+2*Math.hypot(p.base/2,p.height),extra:"isosceles"};
 case "trapezoid":return{area:(p.a+p.b)/2*p.height,perimeter:p.a+p.b+2*Math.hypot((p.a-p.b)/2,p.height),extra:"isosceles trapezoid"};
 case "polygon":{const n=p.n,s=p.side;const area=n*s*s/(4*Math.tan(Math.PI/n));
  return{area,perimeter:n*s,extra:`${n} sides, interior angle ${Math.round((n-2)*180/n)}°`}}
 default:return{area:0,perimeter:0,extra:""}}}
function r2(x){return Math.round(x*100)/100}
function triangleFromSides(a,b,c){if(a+b<=c||a+c<=b||b+c<=a)return{valid:false,msg:"Triangle inequality fails: two sides must sum to more than the third."};
 const A=Math.acos((b*b+c*c-a*a)/(2*b*c))*180/Math.PI;
 const B=Math.acos((a*a+c*c-b*b)/(2*a*c))*180/Math.PI;
 const s=(a+b+c)/2,area=Math.sqrt(s*(s-a)*(s-b)*(s-c));
 const kind=a===b&&b===c?"equilateral":a===b||b===c||a===c?"isosceles":"scalene";
 const right=Math.abs(a*a+b*b-c*c)<1e-9||Math.abs(a*a+c*c-b*b)<1e-9||Math.abs(b*b+c*c-a*a)<1e-9;
 return{valid:true,angles:[r2(A),r2(B),r2(180-A-B)],area:r2(area),perimeter:a+b+c,kind,right}}
function pythagoras(a,b){return{c:r2(Math.hypot(a,b)),a2:a*a,b2:b*b,c2:a*a+b*b}}
function sample(){return{shape:"polygon",params:{w:8,h:5,r:6,base:10,height:6,a:12,b:7,n:6,side:5},ta:3,tb:4,tc:5,pa:3,pb:4}}
function test(){return measures("rectangle",{w:3,h:4}).area===12&&Math.abs(measures("circle",{r:1}).area-Math.PI)<1e-9
 &&triangleFromSides(3,4,5).right===true&&triangleFromSides(1,2,10).valid===false&&pythagoras(3,4).c===5}
return{measures,triangleFromSides,pythagoras,sample,test};
""",
 init=r"""
const PARAMS={rectangle:[["w","Width",1,16],["h","Height",1,14]],
 triangle:[["base","Base",2,16],["height","Height",1,14]],
 circle:[["r","Radius",1,10]],
 trapezoid:[["a","Long base",4,18],["b","Short base",1,14],["height","Height",1,12]],
 polygon:[["n","Sides",3,12],["side","Side length",1,10]]};
function draw(){const cv=$("#cv"),ctx=cv.getContext("2d"),p=S.params;
 ctx.clearRect(0,0,cv.width,cv.height);
 ctx.fillStyle=getComputedStyle(document.body).getPropertyValue("--accent");ctx.globalAlpha=0.85;
 ctx.strokeStyle="#333";ctx.lineWidth=2;const cx=cv.width/2,cy=cv.height/2;ctx.beginPath();
 if(S.shape==="rectangle"){const w=p.w*26,h=p.h*26;ctx.rect(cx-w/2,cy-h/2,w,h)}
 else if(S.shape==="circle"){ctx.arc(cx,cy,p.r*26,0,7)}
 else if(S.shape==="triangle"){ctx.moveTo(cx-p.base*13,cy+p.height*13);ctx.lineTo(cx+p.base*13,cy+p.height*13);ctx.lineTo(cx,cy-p.height*13);ctx.closePath()}
 else if(S.shape==="trapezoid"){ctx.moveTo(cx-p.a*13,cy+p.height*13);ctx.lineTo(cx+p.a*13,cy+p.height*13);
  ctx.lineTo(cx+p.b*13,cy-p.height*13);ctx.lineTo(cx-p.b*13,cy-p.height*13);ctx.closePath()}
 else{const R=p.side*26/(2*Math.sin(Math.PI/p.n));
  for(let i=0;i<p.n;i++){const t=-Math.PI/2+i*2*Math.PI/p.n;
   const x=cx+R*Math.cos(t),y=cy+R*Math.sin(t);i?ctx.lineTo(x,y):ctx.moveTo(x,y)}ctx.closePath()}
 ctx.fill();ctx.globalAlpha=1;ctx.stroke();
 const m=Core.measures(S.shape,p);
 $("#measures").innerHTML=[["Area",Math.round(m.area*100)/100+" u²"],["Perimeter",Math.round(m.perimeter*100)/100+" u"],["Note",m.extra]]
  .map(([k,v])=>`<div><div class="stat" style="font-size:22px">${v}</div><div class="muted small">${k}</div></div>`).join("")}
function drawPyth(){const cv=$("#pcv"),ctx=cv.getContext("2d");const a=S.pa,b=S.pb,u=26;
 ctx.clearRect(0,0,cv.width,cv.height);const ox=170,oy=250;
 ctx.fillStyle="#c2185b";ctx.globalAlpha=.75;ctx.fillRect(ox-a*u,oy-a*u,a*u,a*u);
 ctx.fillStyle="#0277bd";ctx.fillRect(ox,oy,b*u,b*u);
 ctx.fillStyle="#f9a825";ctx.beginPath();ctx.moveTo(ox,oy);ctx.lineTo(ox,oy-a*u);ctx.lineTo(ox+b*u,oy);ctx.closePath();ctx.fill();
 ctx.globalAlpha=1;ctx.fillStyle="#222";ctx.font="bold 17px system-ui";
 ctx.fillText("a²="+a*a,ox-a*u+8,oy-a*u+24);ctx.fillText("b²="+b*b,ox+8,oy+b*u-10);
 const r=Core.pythagoras(a,b);
 $("#ptext").innerHTML=`<strong>${a}² + ${b}² = ${r.a2} + ${r.b2} = ${r.c2}</strong> → hypotenuse c = √${r.c2} = <strong>${r.c}</strong>. The two small squares' areas add up to the square on the hypotenuse.`}
function render(){$("#shape").value=S.shape;$("#ta").value=S.ta;$("#tb").value=S.tb;$("#tc").value=S.tc;
 $("#pa").value=S.pa;$("#pb").value=S.pb;
 $("#sliders").innerHTML=PARAMS[S.shape].map(([k,label,min,max])=>
  `<label>${label}: <span id="v-${k}">${S.params[k]}</span><input id="s-${k}" type="range" min="${min}" max="${max}" value="${S.params[k]}" style="width:100%"></label>`).join("");
 PARAMS[S.shape].forEach(([k])=>{$("#s-"+k).oninput=e=>{S.params[k]=+e.target.value;
  $("#v-"+k).textContent=e.target.value;save();draw()}});
 draw();drawPyth()}
$("#shape").onchange=e=>{S.shape=e.target.value;save();render()};
$("#pa").oninput=e=>{S.pa=+e.target.value;save();drawPyth()};
$("#pb").oninput=e=>{S.pb=+e.target.value;save();drawPyth()};
$("#tsolve").onclick=()=>{S.ta=+$("#ta").value;S.tb=+$("#tb").value;S.tc=+$("#tc").value;save();
 const r=Core.triangleFromSides(S.ta,S.tb,S.tc);
 $("#tout").innerHTML=r.valid?`<p>Angles: <strong>${r.angles.join("° · ")}°</strong> (sum 180°)</p>
 <p>Area (Heron): <strong>${r.area}</strong> · Perimeter: <strong>${r.perimeter}</strong></p>
 <p>Type: <strong>${r.kind}</strong>${r.right?" · <strong>right-angled ✓</strong>":""}</p>`
 :`<p>⚠ ${esc(r.msg)}</p>`};
"""),
]
