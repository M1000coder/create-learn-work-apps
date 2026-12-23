# Apps 21-30 : chemistry, physics, biology, geography, history, reading, research, study, exam, code
APPS = [
dict(slug="chembalance", name="ChemBalance", category="Learn · Chemistry",
 tagline="Molar masses, a mini periodic table and an equation balancer that shows its working — all offline.",
 features=["Formula parser with parentheses: Ca(OH)2, Fe2(SO4)3…","Molar mass + element composition percentages","Equation balancer (integer coefficients via linear algebra)","Periodic table explorer (36 common elements, categories)","Moles ↔ grams converter"],
 limits="36-element subset and school-level balancing; no redox half-equations, isotopes or safety data — not a lab reference.",
 body="""<div class="grid2"><section class="card"><h2>Formula analyser</h2>
 <label for="formula">Chemical formula</label><div class="row"><input id="formula" type="text"><button class="btn" id="analyse">Analyse</button></div>
 <div id="fout"></div>
 <h3>Moles ↔ grams</h3><div class="row"><label>Grams<input id="grams" type="number" step="any" value="18"></label>
 <button class="btn ghost" id="convert">Convert</button></div><p id="conv"></p></section>
 <section class="card"><h2>Equation balancer</h2>
 <label for="eq">Equation (use -&gt; )</label><div class="row"><input id="eq" type="text"><button class="btn" id="balance">Balance</button></div>
 <p class="small muted">Try: CH4 + O2 -&gt; CO2 + H2O · Fe + O2 -&gt; Fe2O3 · C6H12O6 + O2 -&gt; CO2 + H2O</p>
 <div id="eqout"></div></section></div>
 <section class="card" style="margin-top:16px"><h2>Periodic table (common elements)</h2>
 <div id="table" style="display:grid;grid-template-columns:repeat(auto-fill,minmax(64px,1fr));gap:6px"></div>
 <p class="small muted" id="elinfo">Click an element for details.</p></section>""",
 core=r"""
const EL={H:[1,1.008,"nonmetal","Hydrogen"],He:[2,4.003,"noble","Helium"],Li:[3,6.94,"alkali","Lithium"],
 Be:[4,9.012,"alkaline","Beryllium"],B:[5,10.81,"metalloid","Boron"],C:[6,12.011,"nonmetal","Carbon"],
 N:[7,14.007,"nonmetal","Nitrogen"],O:[8,15.999,"nonmetal","Oxygen"],F:[9,18.998,"halogen","Fluorine"],
 Ne:[10,20.18,"noble","Neon"],Na:[11,22.99,"alkali","Sodium"],Mg:[12,24.305,"alkaline","Magnesium"],
 Al:[13,26.982,"metal","Aluminium"],Si:[14,28.085,"metalloid","Silicon"],P:[15,30.974,"nonmetal","Phosphorus"],
 S:[16,32.06,"nonmetal","Sulfur"],Cl:[17,35.45,"halogen","Chlorine"],Ar:[18,39.948,"noble","Argon"],
 K:[19,39.098,"alkali","Potassium"],Ca:[20,40.078,"alkaline","Calcium"],Fe:[26,55.845,"transition","Iron"],
 Cu:[29,63.546,"transition","Copper"],Zn:[30,65.38,"transition","Zinc"],Br:[35,79.904,"halogen","Bromine"],
 Ag:[47,107.87,"transition","Silver"],I:[53,126.9,"halogen","Iodine"],Ba:[56,137.33,"alkaline","Barium"],
 Au:[79,196.97,"transition","Gold"],Hg:[80,200.59,"transition","Mercury"],Pb:[82,207.2,"metal","Lead"]};
function parseFormula(f){let i=0;const n=f.length;
 function group(){const counts={};
  while(i<n&&f[i]!==")"){if(f[i]==="("){i++;const inner=group();i++;
    let num="";while(i<n&&/\d/.test(f[i]))num+=f[i++];
    const mult=num?+num:1;for(const k in inner)counts[k]=(counts[k]||0)+inner[k]*mult}
   else{const m=f.slice(i).match(/^[A-Z][a-z]?/);if(!m)throw new Error("Bad formula near: "+f.slice(i));
    i+=m[0].length;let num="";while(i<n&&/\d/.test(f[i]))num+=f[i++];
    if(!EL[m[0]])throw new Error("Unknown element: "+m[0]);
    counts[m[0]]=(counts[m[0]]||0)+(num?+num:1)}}
  return counts}
 const out=group();if(i<n)throw new Error("Unbalanced parentheses");return out}
function molarMass(f){const counts=parseFormula(f);let total=0;const parts=[];
 for(const el in counts){const mass=EL[el][1]*counts[el];total+=mass;
  parts.push({el,count:counts[el],mass:Math.round(mass*1000)/1000})}
 parts.forEach(p=>p.pct=Math.round(p.mass/total*1000)/10);
 return{counts,total:Math.round(total*1000)/1000,parts}}
function balance(eq){const sides=eq.split(/->|→|=/);if(sides.length!==2)throw new Error("Use -> between sides");
 const left=sides[0].split("+").map(s=>s.trim()),right=sides[1].split("+").map(s=>s.trim());
 const species=[...left,...right];const parsed=species.map(parseFormula);
 const elements=[...new Set(parsed.flatMap(p=>Object.keys(p)))];
 // Gaussian elimination on element x species matrix (right side negative), find null vector
 const rows=elements.map(el=>species.map((_,j)=>(parsed[j][el]||0)*(j<left.length?1:-1)));
 const n=species.length;let r=0;const pivots=[];
 const M=rows.map(row=>[...row]);
 for(let c=0;c<n&&r<M.length;c++){let piv=-1;
  for(let i=r;i<M.length;i++)if(Math.abs(M[i][c])>1e-9){piv=i;break}
  if(piv<0)continue;[M[r],M[piv]]=[M[piv],M[r]];
  const d=M[r][c];M[r]=M[r].map(v=>v/d);
  for(let i=0;i<M.length;i++)if(i!==r&&Math.abs(M[i][c])>1e-9){const f=M[i][c];
   M[i]=M[i].map((v,j)=>v-f*M[r][j])}
  pivots.push(c);r++}
 const free=[...Array(n).keys()].filter(c=>!pivots.includes(c));
 if(free.length!==1)throw new Error("Cannot balance uniquely (check the equation)");
 const x=new Array(n).fill(0);x[free[0]]=1;
 pivots.forEach((c,i)=>{x[c]=-M[i][free[0]]});
 if(x.some(v=>v<=1e-9))throw new Error("No positive solution — check species/sides");
 let coeffs=x;for(let scale=1;scale<=24;scale++){
  if(x.every(v=>Math.abs(v*scale-Math.round(v*scale))<1e-6)){coeffs=x.map(v=>Math.round(v*scale));break}}
 const g=coeffs.reduce((a,b)=>{while(b)[a,b]=[b,a%b];return a});
 coeffs=coeffs.map(v=>v/g);
 const fmt=(list,off)=>list.map((s,i)=>(coeffs[off+i]>1?coeffs[off+i]+" ":"")+s).join(" + ");
 return{coeffs,text:fmt(left,0)+" → "+fmt(right,left.length)}}
function sample(){return{formula:"Ca(OH)2",eq:"CH4 + O2 -> CO2 + H2O"}}
function test(){const m=molarMass("H2O");const b=balance("CH4 + O2 -> CO2 + H2O");
 return Math.abs(m.total-18.015)<0.01&&b.coeffs.join(",")==="1,2,1,2"
 &&parseFormula("Fe2(SO4)3").O===12&&balance("Fe + O2 -> Fe2O3").coeffs.join(",")==="4,3,2"}
return{EL,parseFormula,molarMass,balance,sample,test};
""",
 init=r"""
const CATCOLOR={alkali:"#f6c177",alkaline:"#f2d492",transition:"#a8c5e0",metal:"#b8d8ba",
 metalloid:"#cdeac0",nonmetal:"#f4b8c1",halogen:"#d5c6e8",noble:"#bfe3f2"};
let lastMass=null;
function analyse(){try{const r=Core.molarMass(S.formula);lastMass=r.total;
 $("#fout").innerHTML=`<p class="stat">${r.total} g/mol</p>
 <table><tr><th>Element</th><th>Atoms</th><th>Mass</th><th>Share</th></tr>
 ${r.parts.map(p=>`<tr><td><strong>${p.el}</strong> ${Core.EL[p.el][3]}</td><td>${p.count}</td><td>${p.mass}</td><td>${p.pct}%</td></tr>`).join("")}</table>`}
 catch(e){$("#fout").innerHTML="<p>⚠ "+esc(e.message)+"</p>"}}
function render(){$("#formula").value=S.formula;$("#eq").value=S.eq;analyse();
 $("#table").innerHTML=Object.entries(Core.EL).map(([sym,[num,mass,cat,name]])=>
  `<button data-el="${sym}" style="background:${CATCOLOR[cat]};border:1px solid #999;border-radius:8px;padding:8px 2px;cursor:pointer;color:#222">
  <div class="small">${num}</div><strong style="font-size:19px">${sym}</strong><div class="small">${mass}</div></button>`).join("");
 $$("[data-el]").forEach(b=>b.onclick=()=>{const[num,mass,cat,name]=Core.EL[b.dataset.el];
  $("#elinfo").innerHTML=`<strong>${name} (${b.dataset.el})</strong> · atomic number ${num} · ${mass} g/mol · ${cat}`;
  S.formula=b.dataset.el;$("#formula").value=b.dataset.el;save();analyse()})}
$("#analyse").onclick=()=>{S.formula=$("#formula").value.trim();save();analyse()};
$("#convert").onclick=()=>{if(!lastMass)return;const g=+$("#grams").value;
 $("#conv").innerHTML=`${g} g of ${esc(S.formula)} = <strong>${Math.round(g/lastMass*10000)/10000} mol</strong> ≈ ${(g/lastMass*6.022e23).toExponential(3)} molecules`};
$("#balance").onclick=()=>{S.eq=$("#eq").value.trim();save();
 try{const r=Core.balance(S.eq);
  $("#eqout").innerHTML=`<p class="stat" style="font-size:24px">${esc(r.text)}</p><p class="muted small">Coefficients: ${r.coeffs.join(", ")} — atoms of every element now match on both sides.</p>`}
 catch(e){$("#eqout").innerHTML="<p>⚠ "+esc(e.message)+"</p>"}};
"""),

dict(slug="physics-playground", name="PhysicsPlayground", category="Learn · Physics",
 tagline="Launch projectiles, swing pendulums and drop objects — interactive simulations with the maths shown beside them.",
 features=["Projectile motion: angle, speed, gravity (Earth/Moon/Mars)","Live trajectory + range, apex, flight-time readouts","Pendulum period explorer (length vs gravity)","Free-fall and energy (KE/PE) calculator","Compare two launches side by side (ghost trajectory)"],
 limits="Idealised physics: no air resistance or friction unless stated — great for intuition, not engineering.",
 body="""<section class="card"><h2>Projectile lab</h2><div class="row">
 <label>Angle <span id="angv"></span>°<input id="angle" type="range" min="5" max="85" style="width:100%"></label>
 <label>Speed <span id="spdv"></span> m/s<input id="speed" type="range" min="5" max="60" style="width:100%"></label>
 <label>Gravity<select id="planet"><option value="9.81">Earth 9.81</option><option value="1.62">Moon 1.62</option><option value="3.71">Mars 3.71</option><option value="24.79">Jupiter 24.79</option></select></label>
 <button class="btn" id="launch">Launch</button><button class="btn ghost" id="ghost">Keep as ghost</button></div>
 <canvas id="cv" width="900" height="420" class="stage" aria-label="Projectile trajectory"></canvas>
 <div id="readout" class="grid" style="margin-top:12px"></div></section>
 <div class="grid2" style="margin-top:16px"><section class="card"><h2>Pendulum</h2>
 <label>Length <span id="lenv"></span> m<input id="plen" type="range" min="0.2" max="3" step="0.1" style="width:100%"></label>
 <canvas id="pcv" width="420" height="300" class="stage" aria-label="Pendulum"></canvas><p id="pout"></p></section>
 <section class="card"><h2>Energy &amp; free fall</h2><div class="row">
 <label>Mass (kg)<input id="mass" type="number" step="any" value="2"></label>
 <label>Height (m)<input id="height" type="number" step="any" value="10"></label>
 <button class="btn" id="energy">Compute</button></div><div id="eout"></div></section></div>""",
 core=r"""
function projectile(angleDeg,speed,g=9.81){const t=angleDeg*Math.PI/180;
 const vx=speed*Math.cos(t),vy=speed*Math.sin(t);
 const flight=2*vy/g,range=vx*flight,apex=vy*vy/(2*g);
 const points=[];for(let i=0;i<=60;i++){const time=flight*i/60;
  points.push({x:vx*time,y:vy*time-0.5*g*time*time})}
 return{vx:Math.round(vx*100)/100,vy:Math.round(vy*100)/100,flight:Math.round(flight*100)/100,
  range:Math.round(range*10)/10,apex:Math.round(apex*10)/10,points}}
function pendulumPeriod(length,g=9.81){return Math.round(2*Math.PI*Math.sqrt(length/g)*1000)/1000}
function energy(mass,height,g=9.81){const pe=mass*g*height;
 return{pe:Math.round(pe*10)/10,impactSpeed:Math.round(Math.sqrt(2*g*height)*100)/100,
  fallTime:Math.round(Math.sqrt(2*height/g)*100)/100}}
function sample(){return{angle:45,speed:30,g:9.81,plen:1,ghost:null}}
function test(){const p=projectile(45,30);
 return Math.abs(p.range-91.7)<0.5&&pendulumPeriod(1)===2.006&&energy(2,10).pe===196.2&&p.points.length===61}
return{projectile,pendulumPeriod,energy,sample,test};
""",
 init=r"""
let anim=null,pendAnim=null;
function drawTraj(progress=1){const cv=$("#cv"),ctx=cv.getContext("2d");
 ctx.clearRect(0,0,cv.width,cv.height);
 const p=Core.projectile(S.angle,S.speed,S.g);
 const maxX=Math.max(p.range,S.ghost?S.ghost.range:0,10)*1.08;
 const maxY=Math.max(p.apex,S.ghost?S.ghost.apex:0,5)*1.25;
 const X=x=>40+x/maxX*(cv.width-70),Y=y=>cv.height-36-y/maxY*(cv.height-70);
 ctx.strokeStyle="#888";ctx.beginPath();ctx.moveTo(30,cv.height-36);ctx.lineTo(cv.width-10,cv.height-36);ctx.stroke();
 const trace=(pts,color,upto)=>{ctx.strokeStyle=color;ctx.lineWidth=3;ctx.beginPath();
  pts.slice(0,Math.max(2,Math.floor(pts.length*upto))).forEach((pt,i)=>{
   i?ctx.lineTo(X(pt.x),Y(pt.y)):ctx.moveTo(X(pt.x),Y(pt.y))});ctx.stroke();
  const last=pts[Math.min(pts.length-1,Math.floor(pts.length*upto))];
  ctx.fillStyle=color;ctx.beginPath();ctx.arc(X(last.x),Y(last.y),7,0,7);ctx.fill()};
 if(S.ghost)trace(S.ghost.points,"#999",1);
 trace(p.points,getComputedStyle(document.body).getPropertyValue("--accent"),progress);
 ctx.fillStyle="#666";ctx.font="13px system-ui";
 ctx.fillText("0 m",34,cv.height-14);ctx.fillText(Math.round(maxX)+" m",cv.width-70,cv.height-14);
 $("#readout").innerHTML=[["Range",p.range+" m"],["Apex",p.apex+" m"],["Flight time",p.flight+" s"],
  ["vx / vy",p.vx+" / "+p.vy+" m/s"]]
  .map(([k,v])=>`<div><div class="stat" style="font-size:24px">${v}</div><div class="muted small">${k}</div></div>`).join("")}
function drawPendulum(){cancelAnimationFrame(pendAnim);const cv=$("#pcv"),ctx=cv.getContext("2d");
 const T=Core.pendulumPeriod(S.plen,S.g);const t0=performance.now();
 $("#pout").innerHTML=`Period T = 2π√(L/g) = <strong>${T} s</strong> · frequency ${Math.round(1/T*100)/100} Hz. Mass does not matter!`;
 const frame=now=>{const t=(now-t0)/1000;const ang=0.55*Math.cos(2*Math.PI*t/T);
  const L=S.plen*78,x=cv.width/2+L*Math.sin(ang),y=26+L*Math.cos(ang);
  ctx.clearRect(0,0,cv.width,cv.height);
  ctx.strokeStyle="#666";ctx.lineWidth=2;ctx.beginPath();
  ctx.moveTo(cv.width/2,26);ctx.lineTo(x,y);ctx.stroke();
  ctx.fillStyle=getComputedStyle(document.body).getPropertyValue("--accent");
  ctx.beginPath();ctx.arc(x,y,17,0,7);ctx.fill();
  pendAnim=requestAnimationFrame(frame)};
 pendAnim=requestAnimationFrame(frame)}
function render(){$("#angle").value=S.angle;$("#speed").value=S.speed;$("#planet").value=String(S.g);
 $("#plen").value=S.plen;$("#angv").textContent=S.angle;$("#spdv").textContent=S.speed;
 $("#lenv").textContent=S.plen;drawTraj(1);drawPendulum()}
$("#angle").oninput=e=>{S.angle=+e.target.value;$("#angv").textContent=S.angle;save();drawTraj(1)};
$("#speed").oninput=e=>{S.speed=+e.target.value;$("#spdv").textContent=S.speed;save();drawTraj(1)};
$("#planet").onchange=e=>{S.g=+e.target.value;save();render()};
$("#plen").oninput=e=>{S.plen=+e.target.value;$("#lenv").textContent=S.plen;save();drawPendulum()};
$("#launch").onclick=()=>{cancelAnimationFrame(anim);const t0=performance.now();
 const p=Core.projectile(S.angle,S.speed,S.g);const dur=Math.min(2600,p.flight*650);
 const frame=now=>{const k=Math.min(1,(now-t0)/dur);drawTraj(k);
  if(k<1)anim=requestAnimationFrame(frame)};anim=requestAnimationFrame(frame)};
$("#ghost").onclick=()=>{S.ghost=Core.projectile(S.angle,S.speed,S.g);save();drawTraj(1);
 toast("Ghost kept — change angle/speed to compare")};
$("#energy").onclick=()=>{const r=Core.energy(+$("#mass").value,+$("#height").value,S.g);
 $("#eout").innerHTML=`<p>Potential energy: <strong>${r.pe} J</strong> (becomes kinetic energy at impact)</p>
 <p>Impact speed: <strong>${r.impactSpeed} m/s</strong> (${Math.round(r.impactSpeed*3.6)} km/h) · fall time <strong>${r.fallTime} s</strong></p>`};
"""),

dict(slug="biocell-explorer", name="BioCell Explorer", category="Learn · Biology",
 tagline="Explore the cell interactively: labelled diagram, organelle cards, plant vs animal comparison and a self-test.",
 features=["Clickable SVG cell diagram (animal & plant modes)","Organelle function cards with 'what if it vanished?' prompts","Plant vs animal comparison table","Self-test quiz generated from the organelles","Classification mini-tool: kingdom sorting game"],
 limits="School-level cell biology; diagrams are schematic and organelle list is the classic teaching set.",
 body="""<div class="grid2"><section class="card"><h2>Cell diagram</h2>
 <div class="row"><button class="btn" id="animal">Animal cell</button><button class="btn ghost" id="plant">Plant cell</button></div>
 <div id="diagram" style="margin-top:12px"></div><p class="small muted">Click an organelle.</p></section>
 <section class="card"><h2 id="oname">Organelle</h2><div id="oinfo"></div>
 <h3>Self-test</h3><div id="quiz"></div><button class="btn" id="newq">New question</button>
 <p class="small muted" id="score"></p></section></div>
 <section class="card" style="margin-top:16px"><h2>Plant vs animal</h2><div id="compare"></div></section>""",
 core=r"""
const ORGANELLES=[
 {id:"nucleus",name:"Nucleus",both:true,x:50,y:46,r:13,color:"#8b7cf6",
  fn:"Control centre: stores DNA and coordinates cell activity.",vanish:"The cell could not make proteins or divide correctly."},
 {id:"mito",name:"Mitochondrion",both:true,x:26,y:30,r:8,color:"#e07a3f",
  fn:"Respiration: releases energy (ATP) from glucose.",vanish:"The cell would run out of usable energy."},
 {id:"ribo",name:"Ribosome",both:true,x:70,y:66,r:5,color:"#0277bd",
  fn:"Protein synthesis: builds proteins from amino acids.",vanish:"No new proteins — enzymes and structures could not be replaced."},
 {id:"membrane",name:"Cell membrane",both:true,x:88,y:24,r:6,color:"#0e7c61",
  fn:"Controls what enters and leaves the cell.",vanish:"The cell contents would leak and mix with surroundings."},
 {id:"cyto",name:"Cytoplasm",both:true,x:34,y:72,r:7,color:"#f2d492",
  fn:"Jelly-like medium where most reactions happen.",vanish:"Reactions would lose their organised environment."},
 {id:"chloro",name:"Chloroplast",both:false,x:72,y:32,r:9,color:"#1b8a43",
  fn:"Photosynthesis: converts light, water and CO2 into glucose.",vanish:"The plant could not make its own food."},
 {id:"vacuole",name:"Large vacuole",both:false,x:30,y:52,r:11,color:"#bfe3f2",
  fn:"Stores cell sap and keeps the plant cell firm (turgor).",vanish:"The plant would wilt."},
 {id:"wall",name:"Cell wall",both:false,x:12,y:14,r:6,color:"#6d4c2f",
  fn:"Rigid cellulose layer: support and protection.",vanish:"Plant cells would burst when full of water."}];
function visible(mode){return ORGANELLES.filter(o=>mode==="plant"||o.both)}
function compareRows(){return ORGANELLES.map(o=>({name:o.name,animal:o.both,plant:true}))}
function quizQuestion(mode,rand=Math.random){const list=visible(mode);
 const target=list[Math.floor(rand()*list.length)];
 const wrong=list.filter(o=>o.id!==target.id).sort(()=>rand()-0.5).slice(0,3);
 return{prompt:target.fn,answer:target.name,
  options:[target.name,...wrong.map(o=>o.name)].sort(()=>rand()-0.5)}}
function sample(){return{mode:"animal",selected:"nucleus",right:0,total:0}}
function test(){return visible("animal").length===5&&visible("plant").length===8
 &&quizQuestion("plant",()=>0.2).options.length===4&&compareRows().length===8}
return{ORGANELLES,visible,compareRows,quizQuestion,sample,test};
""",
 init=r"""
let currentQ=null;
function diagram(){const plant=S.mode==="plant";
 const shapes=Core.visible(S.mode).map(o=>`<g data-org="${o.id}" style="cursor:pointer" role="button" aria-label="${o.name}">
  <circle cx="${o.x*5}" cy="${o.y*3.6}" r="${o.r*2.6}" fill="${o.color}" opacity="${S.selected===o.id?1:0.75}"
  stroke="${S.selected===o.id?"#111":"none"}" stroke-width="3"/>
  <text x="${o.x*5}" y="${o.y*3.6+4}" text-anchor="middle" font-size="11" font-weight="700" fill="#fff">${o.name.split(" ")[0]}</text></g>`).join("");
 return `<svg viewBox="0 0 500 360" style="width:100%;height:auto" role="img" aria-label="${S.mode} cell diagram">
 ${plant?'<rect x="14" y="14" width="472" height="332" rx="26" fill="#e9f7ee" stroke="#1b8a43" stroke-width="7"/>'
        :'<ellipse cx="250" cy="180" rx="238" ry="168" fill="#fdf0f3" stroke="#c2185b" stroke-width="4"/>'}
 ${shapes}</svg>`}
function newQuestion(){currentQ=Core.quizQuestion(S.mode);
 $("#quiz").innerHTML=`<p>Which organelle does this?</p><p><strong>“${esc(currentQ.prompt)}”</strong></p>
 <div class="grid">${currentQ.options.map(o=>`<button class="btn ghost" data-opt="${esc(o)}">${esc(o)}</button>`).join("")}</div>
 <div id="qfeed"></div>`;
 $$("[data-opt]").forEach(b=>b.onclick=()=>{const ok=b.dataset.opt===currentQ.answer;
  S.total++;if(ok)S.right++;save();
  $("#qfeed").innerHTML=`<p><strong>${ok?"✓ Correct!":"✕ It was the "+esc(currentQ.answer)+"."}</strong></p>`;
  $$("[data-opt]").forEach(x=>x.disabled=true);renderScore()})}
function renderScore(){$("#score").textContent=S.total?`Score: ${S.right}/${S.total} (${Math.round(S.right/S.total*100)}%)`:""}
function render(){$("#animal").className="btn"+(S.mode==="animal"?"":" ghost");
 $("#plant").className="btn"+(S.mode==="plant"?"":" ghost");
 $("#diagram").innerHTML=diagram();
 $$("[data-org]").forEach(g=>g.onclick=()=>{S.selected=g.dataset.org;save();render()});
 const o=Core.ORGANELLES.find(x=>x.id===S.selected)||Core.ORGANELLES[0];
 $("#oname").textContent=o.name;
 $("#oinfo").innerHTML=`<p>${esc(o.fn)}</p><p class="muted"><strong>If it vanished:</strong> ${esc(o.vanish)}</p>
 <p><span class="pill">${o.both?"Animal + plant":"Plant only"}</span></p>`;
 $("#compare").innerHTML="<table><tr><th>Structure</th><th>Animal</th><th>Plant</th></tr>"+
  Core.compareRows().map(r=>`<tr><td>${r.name}</td><td>${r.animal?"✓":"—"}</td><td>✓</td></tr>`).join("")+"</table>";
 renderScore();if(!currentQ)newQuestion()}
$("#animal").onclick=()=>{S.mode="animal";if(!Core.visible("animal").some(o=>o.id===S.selected))S.selected="nucleus";currentQ=null;save();render()};
$("#plant").onclick=()=>{S.mode="plant";currentQ=null;save();render()};
$("#newq").onclick=newQuestion;
"""),

dict(slug="geoatlas", name="GeoAtlas", category="Learn · Geography",
 tagline="Master world geography offline: country explorer, capital quiz, flag-colour clues and region challenges.",
 features=["Built-in dataset of 40 countries (capital, region, population band)","Capital quiz with streaks and region filter","Explorer: search, sort, compare two countries","Optional Wikipedia summary lookup (online, with offline fallback)","Progress per region stored locally"],
 limits="Curated 40-country teaching set with rounded population bands — not a live statistical database. Wikipedia lookup needs internet and is optional.",
 api="Wikipedia (optional, origin=* CORS, free, no key)",
 body="""<section class="card"><h2>Explorer</h2><div class="row">
 <label>Search<input id="search" type="search" placeholder="Country or capital…"></label>
 <label>Region<select id="region"><option value="">All regions</option></select></label></div>
 <div id="list" style="margin-top:12px;overflow:auto;max-height:340px"></div>
 <div id="detail"></div></section>
 <section class="card" style="margin-top:16px"><h2>Capital quiz</h2><div id="quiz"></div>
 <button class="btn" id="startq">Start 10-question quiz</button><p class="small muted" id="best"></p></section>""",
 core=r"""
const COUNTRIES=[
 ["France","Paris","Europe","68M"],["Germany","Berlin","Europe","84M"],["Italy","Rome","Europe","59M"],
 ["Spain","Madrid","Europe","48M"],["Portugal","Lisbon","Europe","10M"],["United Kingdom","London","Europe","67M"],
 ["Ireland","Dublin","Europe","5M"],["Netherlands","Amsterdam","Europe","17M"],["Belgium","Brussels","Europe","11M"],
 ["Switzerland","Bern","Europe","9M"],["Austria","Vienna","Europe","9M"],["Poland","Warsaw","Europe","38M"],
 ["Sweden","Stockholm","Europe","10M"],["Norway","Oslo","Europe","5M"],["Finland","Helsinki","Europe","6M"],
 ["Denmark","Copenhagen","Europe","6M"],["Greece","Athens","Europe","10M"],["Czechia","Prague","Europe","10M"],
 ["Japan","Tokyo","Asia","125M"],["China","Beijing","Asia","1410M"],["India","New Delhi","Asia","1428M"],
 ["Thailand","Bangkok","Asia","71M"],["Vietnam","Hanoi","Asia","98M"],["Indonesia","Jakarta","Asia","277M"],
 ["South Korea","Seoul","Asia","51M"],["Turkey","Ankara","Asia","85M"],
 ["Egypt","Cairo","Africa","112M"],["Nigeria","Abuja","Africa","223M"],["Kenya","Nairobi","Africa","55M"],
 ["Morocco","Rabat","Africa","37M"],["South Africa","Pretoria","Africa","60M"],
 ["United States","Washington, D.C.","Americas","335M"],["Canada","Ottawa","Americas","40M"],
 ["Mexico","Mexico City","Americas","128M"],["Brazil","Brasília","Americas","216M"],
 ["Argentina","Buenos Aires","Americas","46M"],["Chile","Santiago","Americas","19M"],["Peru","Lima","Americas","34M"],
 ["Australia","Canberra","Oceania","26M"],["New Zealand","Wellington","Oceania","5M"]]
 .map(([name,capital,region,pop])=>({name,capital,region,pop}));
function searchCountries(q,region){q=q.toLowerCase();
 return COUNTRIES.filter(c=>(!region||c.region===region)&&
  (c.name.toLowerCase().includes(q)||c.capital.toLowerCase().includes(q)))}
function quizRound(region,rand=Math.random){const pool=region?COUNTRIES.filter(c=>c.region===region):COUNTRIES;
 const picks=[...pool].sort(()=>rand()-0.5).slice(0,10);
 return picks.map(c=>({country:c.name,answer:c.capital,
  options:[c.capital,...COUNTRIES.filter(x=>x.capital!==c.capital)
   .sort(()=>rand()-0.5).slice(0,3).map(x=>x.capital)].sort(()=>rand()-0.5)}))}
function sample(){return{region:"",best:0,selected:"France"}}
function test(){return COUNTRIES.length===40&&searchCountries("paris","")[0].name==="France"
 &&quizRound("Europe",()=>0.3).length===10&&searchCountries("","Oceania").length===2}
return{COUNTRIES,searchCountries,quizRound,sample,test};
""",
 init=r"""
let quiz=null,qi=0,qscore=0;
function render(){const regions=[...new Set(Core.COUNTRIES.map(c=>c.region))];
 $("#region").innerHTML='<option value="">All regions</option>'+regions.map(r=>
  `<option ${r===S.region?"selected":""}>${r}</option>`).join("");
 const list=Core.searchCountries($("#search").value||"",S.region);
 $("#list").innerHTML="<table><tr><th>Country</th><th>Capital</th><th>Region</th><th>Population</th><th></th></tr>"+
  list.map(c=>`<tr><td><strong>${c.name}</strong></td><td>${c.capital}</td><td>${c.region}</td><td>≈${c.pop}</td>
  <td><button class="btn ghost small" data-c="${c.name}">Details</button></td></tr>`).join("")+"</table>";
 $$("[data-c]").forEach(b=>b.onclick=()=>{S.selected=b.dataset.c;save();render()});
 const c=Core.COUNTRIES.find(x=>x.name===S.selected)||Core.COUNTRIES[0];
 $("#detail").innerHTML=`<div class="card" style="margin-top:12px"><h3>${c.name}</h3>
 <p>Capital <strong>${c.capital}</strong> · ${c.region} · population ≈ ${c.pop}</p>
 <button class="btn ghost small" id="wiki">Look up on Wikipedia (online, optional)</button>
 <p class="small muted" id="wikiout">Offline data above always works; the lookup only runs if you click.</p></div>`;
 $("#wiki").onclick=async()=>{$("#wikiout").textContent="Loading…";
  try{const r=await fetch("https://en.wikipedia.org/w/api.php?action=query&prop=extracts&exintro&explaintext&titles="+
    encodeURIComponent(c.name)+"&format=json&origin=*");
   const j=await r.json();const page=Object.values(j.query.pages)[0];
   $("#wikiout").textContent=(page.extract||"No summary found.").slice(0,600)+"…"}
  catch(e){$("#wikiout").textContent="Offline or blocked — the built-in data above still works."}};
 $("#best").textContent=S.best?`Best quiz score: ${S.best}/10`:""}
$("#search").addEventListener("input",render);
$("#region").onchange=e=>{S.region=e.target.value;save();render()};
function showQ(){const box=$("#quiz");
 if(qi>=quiz.length){S.best=Math.max(S.best,qscore);save();
  box.innerHTML=`<div class="stat">${qscore}/${quiz.length}</div><p>${qscore>=8?"Atlas-level!":qscore>=5?"Solid — explore the misses above.":"Keep exploring, then retry."}</p>`;
  render();return}
 const q=quiz[qi];
 box.innerHTML=`<p class="pill">${qi+1}/${quiz.length}</p><h3>Capital of ${esc(q.country)}?</h3>
 <div class="grid">${q.options.map(o=>`<button class="btn ghost" data-opt="${esc(o)}">${esc(o)}</button>`).join("")}</div><div id="qfeed"></div>`;
 $$("[data-opt]").forEach(b=>b.onclick=()=>{const ok=b.dataset.opt===q.answer;if(ok)qscore++;
  $("#qfeed").innerHTML=`<p><strong>${ok?"✓ Correct":"✕ It is "+esc(q.answer)}</strong></p>
  <button class="btn" id="qnext">Next →</button>`;
  $$("[data-opt]").forEach(x=>x.disabled=true);
  $("#qnext").onclick=()=>{qi++;showQ()}})}
$("#startq").onclick=()=>{quiz=Core.quizRound(S.region);qi=0;qscore=0;showQ()};
"""),

dict(slug="historytimeline", name="HistoryTimeline", category="Learn · History",
 tagline="Build and study timelines: place events, see eras at a glance, and test yourself with ordering challenges.",
 features=["Visual timeline with era bands and zoom by century","Add your own events with year, era and significance","Ordering game: drag-free tap-to-order challenge with scoring","'Years between' calculator for any two events","Starter timeline from antiquity to the space age"],
 limits="Starter dates are standard textbook milestones; always cross-check contested dates with sources.",
 body="""<section class="card"><h2>Timeline</h2><div id="line" style="overflow-x:auto"></div>
 <div id="events"></div></section>
 <div class="grid2" style="margin-top:16px"><section class="card"><h2>Add event</h2>
 <label>Year (negative = BCE)<input id="year" type="number"></label>
 <label>Title<input id="title" type="text"></label>
 <label>Note<input id="note" type="text"></label>
 <button class="btn" id="add">Add event</button>
 <h3>Years between</h3><div class="row"><label>From<input id="from" type="number"></label>
 <label>To<input id="to" type="number"></label><button class="btn ghost" id="between">Compute</button></div>
 <p id="bout"></p></section>
 <section class="card"><h2>Ordering challenge</h2><p class="small muted">Tap events in chronological order.</p>
 <div id="game"></div><button class="btn" id="newgame">New challenge</button>
 <p class="small muted" id="gscore"></p></section></div>""",
 core=r"""
function era(year){return year<-500?"Ancient":year<500?"Classical":year<1500?"Medieval":year<1800?"Early modern":year<1945?"Modern":"Contemporary"}
function sorted(events){return [...events].sort((a,b)=>a.year-b.year)}
function yearsBetween(a,b){return Math.abs(b-a)}
function challenge(events,rand=Math.random){return [...events].sort(()=>rand()-0.5).slice(0,5)}
function checkOrder(picked){const years=picked.map(e=>e.year);
 return years.every((y,i)=>i===0||years[i-1]<=y)}
function sample(){const E=(year,title,note)=>({id:Math.random().toString(36).slice(2,8),year,title,note});
 return{best:0,events:[
  E(-753,"Founding of Rome (traditional)","Legendary date"),E(-336,"Alexander becomes king","Macedon"),
  E(476,"Fall of the Western Roman Empire",""),E(1066,"Battle of Hastings","Norman conquest"),
  E(1440,"Printing press (Gutenberg)","Movable type in Europe"),E(1492,"Columbus reaches the Americas",""),
  E(1789,"French Revolution begins",""),E(1889,"Eiffel Tower completed","Paris exposition"),
  E(1945,"End of World War II",""),E(1969,"First Moon landing","Apollo 11"),
  E(1989,"Fall of the Berlin Wall",""),E(2007,"First iPhone","Smartphone era")]}}
function test(){const s=sample();
 return era(-753)==="Ancient"&&era(1969)==="Contemporary"&&yearsBetween(-753,476)===1229
 &&checkOrder(sorted(s.events))&&challenge(s.events,()=>0.2).length===5}
return{era,sorted,yearsBetween,challenge,checkOrder,sample,test};
""",
 init=r"""
let game=[],picked=[];
function render(){const evs=Core.sorted(S.events);
 const min=Math.min(...evs.map(e=>e.year)),max=Math.max(...evs.map(e=>e.year));
 const X=y=>((y-min)/(max-min||1)*92+4)+"%";
 $("#line").innerHTML=`<div style="position:relative;height:120px;min-width:720px">
  <div style="position:absolute;left:0;right:0;top:58px;height:4px;background:var(--accent);border-radius:2px"></div>
  ${evs.map((e,i)=>`<div style="position:absolute;left:${X(e.year)};top:${i%2?76:6}px;transform:translateX(-50%);text-align:center;width:110px">
   <div class="small"><strong>${e.year<0?Math.abs(e.year)+" BCE":e.year}</strong></div>
   <div class="small muted">${esc(e.title.slice(0,26))}</div></div>
   <div style="position:absolute;left:${X(e.year)};top:52px;width:14px;height:14px;border-radius:50%;background:var(--accent);transform:translateX(-50%)"></div>`).join("")}
 </div>`;
 $("#events").innerHTML="<ul class='clean'>"+evs.map(e=>`<li class="row">
  <strong style="flex:0 0 90px">${e.year<0?Math.abs(e.year)+" BCE":e.year}</strong>
  <span style="flex:2">${esc(e.title)} <span class="muted small">${esc(e.note||"")}</span></span>
  <span class="pill">${Core.era(e.year)}</span>
  <button class="btn danger small" data-del="${e.id}" aria-label="Delete ${esc(e.title)}">✕</button></li>`).join("")+"</ul>";
 $$("[data-del]").forEach(b=>b.onclick=()=>{S.events=S.events.filter(e=>e.id!==b.dataset.del);save();render()});
 $("#gscore").textContent=S.best?"Best challenge: "+S.best+"/5 in a row":""}
function showGame(){$("#game").innerHTML=game.map((e,i)=>{const pos=picked.indexOf(e);
 return `<button class="btn ${pos>=0?"":"ghost"}" data-g="${i}" style="display:block;width:100%;text-align:left;margin:6px 0" ${pos>=0?"disabled":""}>
 ${pos>=0?(pos+1)+". ":""}${esc(e.title)}</button>`}).join("")+
 (picked.length===game.length?`<p><strong>${Core.checkOrder(picked)?"✓ Perfect chronology!":"✕ Not quite — correct order: "+Core.sorted(game).map(e=>e.title+" ("+e.year+")").join(" → ")}</strong></p>`:"");
 $$("[data-g]").forEach(b=>b.onclick=()=>{picked.push(game[+b.dataset.g]);
  if(picked.length===game.length&&Core.checkOrder(picked)){S.best=5;save()}
  showGame();render()})}
$("#add").onclick=()=>{const year=+$("#year").value,title=$("#title").value.trim();
 if(!title||isNaN(year))return;
 S.events.push({id:uid(),year,title,note:$("#note").value.trim()});
 $("#title").value=$("#note").value="";save();render();toast("Event added")};
$("#between").onclick=()=>{const a=+$("#from").value,b=+$("#to").value;
 $("#bout").innerHTML=`<strong>${Core.yearsBetween(a,b)} years</strong> between ${a} and ${b}.`};
$("#newgame").onclick=()=>{game=Core.challenge(S.events);picked=[];showGame()};
game=Core.challenge(S.events);showGame();
"""),

dict(slug="readingshelf", name="ReadingShelf", category="Learn · Reading",
 tagline="Your reading life in one shelf: track books, pages and pace, rate and review, and find your next read.",
 features=["Shelf with status (want / reading / finished), rating, notes","Pages-per-day pace and finish-date estimate per book","Reading statistics: finished this year, average rating, genres","Optional Open Library search to add real books (online, fallback manual)","Export your shelf as CSV"],
 limits="Open Library is optional and online-only (free, no key; please keep searches occasional). Everything else works offline; covers are typographic, not fetched images.",
 api="Open Library search (optional, free, no key, ~1 req/s polite use)",
 body="""<section class="card"><h2>Find a book (optional, online)</h2><div class="row">
 <label>Search Open Library<input id="q" type="search" placeholder="Title or author…"></label>
 <button class="btn ghost" id="search">Search</button></div><div id="results"></div>
 <p class="small muted">No internet? Add books manually below — the shelf is fully offline.</p></section>
 <div class="grid-side" style="margin-top:16px"><section class="card"><h2>Add manually</h2>
 <label>Title<input id="title" type="text"></label><label>Author<input id="author" type="text"></label>
 <label>Pages<input id="pages" type="number" min="1"></label>
 <label>Genre<input id="genre" type="text" value="Fiction"></label>
 <button class="btn" id="add">Add to shelf</button>
 <h3>Statistics</h3><div id="stats"></div>
 <button class="btn ghost" id="csv">Export CSV</button></section>
 <section class="card"><h2>Shelf</h2><div id="shelf"></div></section></div>""",
 core=r"""
function pace(book,pagesPerDay=20){const left=Math.max(0,book.pages-book.page);
 const days=Math.ceil(left/Math.max(1,pagesPerDay));
 return{left,days,finish:new Date(Date.now()+days*86400000).toISOString().slice(0,10),
  pct:book.pages?Math.round(book.page/book.pages*100):0}}
function stats(books){const finished=books.filter(b=>b.status==="finished");
 const rated=finished.filter(b=>b.rating>0);
 return{total:books.length,finished:finished.length,reading:books.filter(b=>b.status==="reading").length,
  pagesRead:books.reduce((a,b)=>a+b.page,0),
  avgRating:rated.length?Math.round(rated.reduce((a,b)=>a+b.rating,0)/rated.length*10)/10:null,
  genres:[...new Set(books.map(b=>b.genre))]}}
function sample(){const B=(title,author,pages,page,status,rating,genre)=>({id:Math.random().toString(36).slice(2,8),title,author,pages,page,status,rating,genre,notes:""});
 return{perDay:25,books:[
  B("The Left Hand of Darkness","Ursula K. Le Guin",304,304,"finished",5,"Sci-Fi"),
  B("Meditations","Marcus Aurelius",254,96,"reading",0,"Philosophy"),
  B("The Making of Prince of Persia","Jordan Mechner",320,0,"want",0,"Memoir")]}}
function test(){const s=sample(),st=stats(s.books);
 return st.finished===1&&st.avgRating===5&&pace(s.books[1],25).left===158&&pace(s.books[0]).pct===100}
return{pace,stats,sample,test};
""",
 init=r"""
function render(){const st=Core.stats(S.books);
 $("#stats").innerHTML=`<p class="small">${st.total} books · ${st.finished} finished · ${st.reading} in progress<br>
 Pages read: <strong>${st.pagesRead}</strong> · average rating: <strong>${st.avgRating??"—"}</strong><br>
 Genres: ${st.genres.map(esc).join(", ")}</p>
 <label>Reading pace (pages/day)<input id="perday" type="number" min="1" value="${S.perDay}"></label>`;
 $("#perday").onchange=e=>{S.perDay=Math.max(1,+e.target.value||25);save();render()};
 $("#shelf").innerHTML=S.books.map(b=>{const p=Core.pace(b,S.perDay);
  return `<article style="border:1px solid var(--line);border-radius:12px;padding:14px;margin:10px 0">
  <div class="row"><strong style="flex:2">${esc(b.title)}</strong><span class="pill">${esc(b.status)}</span>
  <button class="btn danger small" data-del="${b.id}" aria-label="Remove ${esc(b.title)}">✕</button></div>
  <p class="small muted">${esc(b.author)} · ${esc(b.genre)} · ${b.page}/${b.pages} pages (${p.pct}%)</p>
  <div class="bar"><i style="width:${p.pct}%"></i></div>
  ${b.status==="reading"?`<p class="small">At ${S.perDay} pp/day: finish in ~${p.days} days (${p.finish})</p>`:""}
  <div class="row"><label>Page<input type="number" min="0" max="${b.pages}" value="${b.page}" data-page="${b.id}"></label>
  <label>Status<select data-status="${b.id}">${["want","reading","finished"].map(s=>
   `<option ${s===b.status?"selected":""}>${s}</option>`).join("")}</select></label>
  <label>Rating<select data-rating="${b.id}">${[0,1,2,3,4,5].map(r=>
   `<option value="${r}" ${r===b.rating?"selected":""}>${r?"★".repeat(r):"—"}</option>`).join("")}</select></label></div>
  </article>`}).join("")||"<p class='muted'>Empty shelf — add your first book.</p>";
 $$("[data-del]").forEach(x=>x.onclick=()=>{S.books=S.books.filter(b=>b.id!==x.dataset.del);save();render()});
 $$("[data-page]").forEach(x=>x.onchange=()=>{const b=S.books.find(b=>b.id===x.dataset.page);
  b.page=Math.min(b.pages,Math.max(0,+x.value||0));
  if(b.page>=b.pages)b.status="finished";save();render()});
 $$("[data-status]").forEach(x=>x.onchange=()=>{S.books.find(b=>b.id===x.dataset.status).status=x.value;save();render()});
 $$("[data-rating]").forEach(x=>x.onchange=()=>{S.books.find(b=>b.id===x.dataset.rating).rating=+x.value;save();render()})}
$("#add").onclick=()=>{const title=$("#title").value.trim();if(!title)return;
 S.books.push({id:uid(),title,author:$("#author").value.trim()||"Unknown",
  pages:Math.max(1,+$("#pages").value||200),page:0,status:"want",rating:0,
  genre:$("#genre").value.trim()||"Fiction",notes:""});
 $("#title").value=$("#author").value="";save();render();toast("Added to shelf ✓")};
$("#csv").onclick=()=>download("shelf.csv","title,author,pages,page,status,rating,genre\n"+
 S.books.map(b=>[b.title,b.author,b.pages,b.page,b.status,b.rating,b.genre]
 .map(v=>'"'+String(v).replace(/"/g,'""')+'"').join(",")).join("\n"),"text/csv");
$("#search").onclick=async()=>{const q=$("#q").value.trim();if(!q)return;
 $("#results").innerHTML="<p class='muted'>Searching Open Library…</p>";
 try{const r=await fetch("https://openlibrary.org/search.json?limit=6&q="+encodeURIComponent(q));
  const j=await r.json();
  $("#results").innerHTML=(j.docs||[]).map(d=>`<div class="row" style="margin:8px 0">
   <span style="flex:3"><strong>${esc(d.title||"")}</strong> — ${esc((d.author_name||[])[0]||"Unknown")}
   <span class="muted small">${d.first_publish_year||""} · ${d.number_of_pages_median||"?"} pp</span></span>
   <button class="btn small" data-add="${esc(d.title||"")}|${esc((d.author_name||[])[0]||"Unknown")}|${d.number_of_pages_median||200}">Add</button></div>`).join("")
   ||"<p>No results.</p>";
  $$("[data-add]").forEach(b=>b.onclick=()=>{const[title,author,pages]=b.dataset.add.split("|");
   S.books.push({id:uid(),title,author,pages:+pages||200,page:0,status:"want",rating:0,genre:"Fiction",notes:""});
   save();render();toast("Added ✓")})}
 catch(e){$("#results").innerHTML="<p>⚠ Search unavailable (offline?). Add the book manually below.</p>"}};
"""),

dict(slug="researchnotes", name="ResearchNotes", category="Learn · Research",
 tagline="Collect sources, take structured notes and generate clean citations (APA, MLA, Chicago) without an account.",
 features=["Source library: book, article, website, video with metadata","One-click citations in APA 7, MLA 9 and Chicago styles","Notes linked to sources with tags and quote capture","Bibliography export sorted alphabetically (Markdown/text)","Fully offline source entry — nothing is fetched or sent anywhere"],
 limits="Citation formatting follows the common patterns of each style; always verify against your institution's guide for edge cases.",
 body="""<div class="grid-side"><section class="card"><h2>Add source</h2>
 <label>Type<select id="type"><option>book</option><option>article</option><option>website</option><option>video</option></select></label>
 <label>Author (Last, First)<input id="author" type="text"></label>
 <label>Title<input id="title" type="text"></label>
 <label>Year<input id="year" type="number"></label>
 <label>Publisher / journal / site<input id="venue" type="text"></label>
 <label>URL (optional)<input id="url" type="text"></label>
 <button class="btn" id="add">Add source</button>
 <h3>Bibliography</h3><label>Style<select id="style"><option>APA</option><option>MLA</option><option>Chicago</option></select></label>
 <pre class="out" id="bib"></pre><button class="btn ghost" id="copybib">Copy bibliography</button></section>
 <section class="card"><h2>Sources &amp; notes</h2><div id="sources"></div></section></div>""",
 core=r"""
function initials(author){const parts=author.split(",");if(parts.length<2)return author;
 return parts[0].trim()+", "+parts[1].trim().split(/\s+/).map(w=>w[0]+".").join(" ")}
function cite(s,style){const a=s.author||"Unknown",y=s.year||"n.d.",t=s.title,v=s.venue;
 if(style==="MLA")return `${a}. "${t}." ${v?`*${v}*, `:""}${y}.${s.url?" "+s.url+".":""}`;
 if(style==="Chicago")return `${a}. ${y}. "${t}." ${v||""}${s.url?" "+s.url+".":"."}`;
 return `${initials(a)} (${y}). ${s.type==="book"?`*${t}*`:""+t}. ${v||""}${s.url?" "+s.url:""}`.replace(/\s+/g," ").trim()}
function bibliography(sources,style){return [...sources]
 .sort((a,b)=>(a.author||"").localeCompare(b.author||""))
 .map(s=>cite(s,style)).join("\n\n")}
function sample(){return{style:"APA",sources:[
 {id:"s1",type:"book",author:"Le Guin, Ursula K.",title:"The Left Hand of Darkness",year:1969,venue:"Ace Books",url:"",notes:"Gender and society on Gethen.",tags:"fiction, gender"},
 {id:"s2",type:"website",author:"Open-Meteo",title:"Weather Forecast API",year:2026,venue:"example.org",url:"https://example.org/weather-api",notes:"Free for non-commercial use, CC BY 4.0 data.",tags:"api, weather"}]}}
function test(){const s=sample();const apa=cite(s.sources[0],"APA");
 return apa.includes("Le Guin, U. K. (1969)")&&cite(s.sources[0],"MLA").includes('"The Left Hand')
 &&bibliography(s.sources,"APA").indexOf("Le Guin")<bibliography(s.sources,"APA").indexOf("Open-Meteo")}
return{cite,bibliography,sample,test};
""",
 init=r"""
function render(){$("#style").value=S.style;
 $("#bib").textContent=Core.bibliography(S.sources,S.style)||"No sources yet.";
 $("#sources").innerHTML=S.sources.map(s=>`<article style="border:1px solid var(--line);border-radius:12px;padding:14px;margin:10px 0">
  <div class="row"><strong style="flex:2">${esc(s.title)}</strong><span class="pill">${esc(s.type)}</span>
  <button class="btn danger small" data-del="${s.id}" aria-label="Delete source">✕</button></div>
  <p class="small muted">${esc(Core.cite(s,S.style))}</p>
  <label>Notes<textarea data-notes="${s.id}" style="min-height:64px">${esc(s.notes||"")}</textarea></label>
  <label>Tags<input type="text" data-tags="${s.id}" value="${esc(s.tags||"")}"></label></article>`).join("")
  ||"<p class='muted'>Add your first source.</p>";
 $$("[data-del]").forEach(b=>b.onclick=()=>{S.sources=S.sources.filter(x=>x.id!==b.dataset.del);save();render()});
 $$("[data-notes]").forEach(t=>t.onchange=()=>{S.sources.find(x=>x.id===t.dataset.notes).notes=t.value;save()});
 $$("[data-tags]").forEach(t=>t.onchange=()=>{S.sources.find(x=>x.id===t.dataset.tags).tags=t.value;save()})}
$("#add").onclick=()=>{const title=$("#title").value.trim();if(!title)return;
 S.sources.push({id:uid(),type:$("#type").value,author:$("#author").value.trim(),
  title,year:+$("#year").value||"",venue:$("#venue").value.trim(),url:$("#url").value.trim(),notes:"",tags:""});
 ["author","title","year","venue","url"].forEach(id=>$("#"+id).value="");save();render();toast("Source added ✓")};
$("#style").onchange=e=>{S.style=e.target.value;save();render()};
$("#copybib").onclick=()=>navigator.clipboard?.writeText($("#bib").textContent).then(()=>toast("Bibliography copied ✓"));
"""),

dict(slug="exam-revision-planner", name="Exam Revision Planner", category="Learn · Study",
 tagline="Turn an exam date into a realistic revision plan: spaced sessions, Pomodoro focus timer and progress tracking.",
 features=["Plan generator: topics × exam date → spaced daily sessions","Pomodoro timer (25/5, adjustable) with session log","Topic confidence tracking that re-weights the plan","Today view: what to study, in what order, for how long","Streak and total focus minutes"],
 limits="A planner, not a tutor: it schedules your topics, it does not teach them. Keep sessions honest — tick only what you did.",
 body="""<div class="grid-side"><section class="card"><h2>Exam &amp; topics</h2>
 <label>Exam date<input id="exam" type="date"></label>
 <label>Minutes available per day<input id="perday" type="number" min="15" step="5"></label>
 <div id="topics"></div>
 <div class="row"><input id="newtopic" type="text" placeholder="New topic" aria-label="New topic"><button class="btn" id="addtopic">Add</button></div>
 <button class="btn" id="gen" style="margin-top:12px">Generate plan</button>
 <div id="plan" style="margin-top:12px"></div></section>
 <section class="card"><h2>Focus timer</h2><div class="stat" id="clock" style="font-size:56px">25:00</div>
 <p class="muted" id="phase">Ready when you are.</p>
 <div class="row"><button class="btn" id="start">Start focus</button><button class="btn ghost" id="reset-t">Reset</button></div>
 <h3>Progress</h3><div id="progress"></div></section></div>""",
 core=r"""
function generatePlan(topics,examISO,perDay,now=new Date()){const exam=new Date(examISO+"T12:00:00");
 const days=Math.max(1,Math.round((exam-now)/86400000));
 const weighted=topics.map(t=>({name:t.name,weight:6-Math.min(5,Math.max(1,t.confidence))}));
 const totalW=weighted.reduce((a,t)=>a+t.weight,0)||1;
 const plan=[];const sessionMin=25;
 const sessionsPerDay=Math.max(1,Math.floor(perDay/sessionMin));
 // distribute sessions: each topic gets sessions proportional to weight, spread across days
 const counts=weighted.map(t=>Math.max(1,Math.round(days*sessionsPerDay*t.weight/totalW)));
 for(let d=0;d<days;d++){const date=new Date(now.getTime()+d*86400000).toISOString().slice(0,10);
  const todays=[];
  weighted.forEach((t,i)=>{ // place sessions evenly: topic i appears on days where floor crosses
   const should=Math.floor((d+1)*counts[i]/days)-Math.floor(d*counts[i]/days);
   for(let k=0;k<should;k++)todays.push(t.name)});
  plan.push({date,sessions:todays.slice(0,sessionsPerDay+2)})}
 return{days,plan,counts}}
function sample(){const d=new Date(Date.now()+14*86400000).toISOString().slice(0,10);
 return{exam:d,perDay:75,focusMinutes:0,sessionsDone:0,plan:null,topics:[
  {id:"t1",name:"Algebra",confidence:3},{id:"t2",name:"Geometry",confidence:2},
  {id:"t3",name:"History dates",confidence:4},{id:"t4",name:"French vocab",confidence:2}]}}
function test(){const s=sample();const r=generatePlan(s.topics,s.exam,75);
 return r.days>=13&&r.plan.length===r.days&&r.plan.some(d=>d.sessions.length>0)&&r.counts.length===4}
return{generatePlan,sample,test};
""",
 init=r"""
let timer=null,left=25*60,phase="focus";
function fmtClock(s){return Math.floor(s/60)+":"+String(s%60).padStart(2,"0")}
function render(){$("#exam").value=S.exam;$("#perday").value=S.perDay;
 $("#topics").innerHTML="<ul class='clean'>"+S.topics.map(t=>`<li class="row">
  <span style="flex:2">${esc(t.name)}</span>
  <label class="small">Confidence <select data-conf="${t.id}">${[1,2,3,4,5].map(n=>
   `<option ${n===t.confidence?"selected":""}>${n}</option>`).join("")}</select></label>
  <button class="btn danger small" data-del="${t.id}" aria-label="Delete ${esc(t.name)}">✕</button></li>`).join("")+"</ul>";
 $$("[data-conf]").forEach(s=>s.onchange=()=>{S.topics.find(t=>t.id===s.dataset.conf).confidence=+s.value;save()});
 $$("[data-del]").forEach(b=>b.onclick=()=>{S.topics=S.topics.filter(t=>t.id!==b.dataset.del);save();render()});
 if(S.plan){const today=new Date().toISOString().slice(0,10);
  $("#plan").innerHTML=`<p class="small muted">${S.plan.days} days until the exam. Weak topics get more sessions.</p>
  <div style="max-height:300px;overflow:auto"><table><tr><th>Date</th><th>Sessions (25 min each)</th></tr>
  ${S.plan.plan.map(d=>`<tr ${d.date===today?'style="font-weight:800"':""}><td>${d.date}${d.date===today?" · today":""}</td>
  <td>${d.sessions.map(esc).join(" · ")||"rest / catch-up"}</td></tr>`).join("")}</table></div>`}
 $("#progress").innerHTML=`<p>Focus minutes logged: <strong>${S.focusMinutes}</strong> · pomodoros completed: <strong>${S.sessionsDone}</strong></p>
 <div class="bar"><i style="width:${Math.min(100,S.focusMinutes/10)}%"></i></div>
 <p class="small muted">Every 25 focused minutes beats an hour of distracted rereading.</p>`}
$("#exam").onchange=e=>{S.exam=e.target.value;save()};
$("#perday").onchange=e=>{S.perDay=Math.max(15,+e.target.value||75);save()};
$("#addtopic").onclick=()=>{const n=$("#newtopic").value.trim();if(!n)return;
 S.topics.push({id:uid(),name:n,confidence:3});$("#newtopic").value="";save();render()};
$("#gen").onclick=()=>{S.plan=Core.generatePlan(S.topics,S.exam,S.perDay);save();render();
 toast("Plan generated: "+S.plan.days+" days")};
$("#start").onclick=e=>{if(timer){clearInterval(timer);timer=null;e.target.textContent="Resume";return}
 e.target.textContent="Pause";
 timer=setInterval(()=>{left--;$("#clock").textContent=fmtClock(Math.max(0,left));
  if(left<=0){clearInterval(timer);timer=null;
   if(phase==="focus"){S.focusMinutes+=25;S.sessionsDone++;phase="break";left=5*60;
    $("#phase").textContent="Break time — stand up, water, window. ☕";
    try{new AudioContext()}catch(_){}}
   else{phase="focus";left=25*60;$("#phase").textContent="Back to focus."}
   save();render();$("#clock").textContent=fmtClock(left);
   $("#start").textContent=phase==="focus"?"Start focus":"Start break"}},1000)};
$("#reset-t").onclick=()=>{clearInterval(timer);timer=null;phase="focus";left=25*60;
 $("#clock").textContent="25:00";$("#phase").textContent="Ready when you are.";$("#start").textContent="Start focus"};
"""),

dict(slug="examsim", name="ExamSim", category="Learn · Exams",
 tagline="Rehearse under real conditions: timed sections, negative marking options, answer review and grade boundaries.",
 features=["Configurable exam: sections, duration, marks per question","Negative marking toggle (like competitive exams)","Question palette: answered / flagged / unseen at a glance","Instant marking with explanations and grade estimate","Attempt history to watch your trajectory"],
 limits="Practice conditions only — questions ship with the file, so scores measure rehearsal, not secure assessment.",
 body="""<section class="card"><h2>Exam setup</h2><div class="row">
 <label>Duration (minutes)<select id="mins"><option>5</option><option selected>10</option><option>20</option><option>45</option></select></label>
 <label>Negative marking<select id="neg"><option value="0">None</option><option value="0.25">−0.25 / wrong</option><option value="1">−1 / wrong</option></select></label>
 <button class="btn" id="start">Start exam</button></div>
 <div id="exam" style="margin-top:16px"></div><div id="history"></div></section>""",
 core=r"""
const BANK=[
 {s:"Maths",q:"If 3x + 7 = 25, x = ?",a:"6",w:["5","7","9"],exp:"3x=18, x=6."},
 {s:"Maths",q:"Next prime after 29?",a:"31",w:["30","33","37"],exp:"31 is prime; 33=3×11."},
 {s:"Maths",q:"Area of a circle radius 7 (π≈22/7)?",a:"154",w:["44","77","308"],exp:"πr²=22/7×49=154."},
 {s:"Science",q:"Powerhouse of the cell?",a:"Mitochondrion",w:["Nucleus","Ribosome","Golgi body"],exp:"Respiration releases ATP there."},
 {s:"Science",q:"Speed of light in vacuum ≈ ?",a:"300,000 km/s",w:["150,000 km/s","30,000 km/s","1,000 km/s"],exp:"c ≈ 3×10⁸ m/s."},
 {s:"Science",q:"pH of a neutral solution?",a:"7",w:["0","1","14"],exp:"Below 7 acidic, above alkaline."},
 {s:"English",q:"Synonym of 'rapid'?",a:"Swift",w:["Slow","Weak","Late"],exp:"Rapid = fast = swift."},
 {s:"English",q:"Past tense of 'teach'?",a:"Taught",w:["Teached","Teaching","Tought"],exp:"Irregular verb: teach–taught–taught."},
 {s:"History",q:"First Moon landing year?",a:"1969",w:["1959","1979","1989"],exp:"Apollo 11, July 1969."},
 {s:"History",q:"Wall that fell in 1989?",a:"Berlin Wall",w:["Great Wall","Hadrian's Wall","Western Wall"],exp:"9 November 1989."},
 {s:"Geography",q:"Longest river in the world (commonly cited)?",a:"Nile",w:["Amazon","Yangtze","Mississippi"],exp:"≈6,650 km (Amazon close second by discharge)."},
 {s:"Geography",q:"Capital of Iceland?",a:"Reykjavik",w:["Oslo","Helsinki","Tallinn"],exp:"Northernmost capital city."}];
function mark(answers,neg=0){let score=0,right=0,wrong=0,skipped=0;const bySection={};
 BANK.forEach((q,i)=>{bySection[q.s]=bySection[q.s]||{right:0,total:0};bySection[q.s].total++;
  if(answers[i]==null)skipped++;
  else if(answers[i]===q.a){score+=1;right++;bySection[q.s].right++}
  else{score-=neg;wrong++}});
 const pct=Math.round(score/BANK.length*1000)/10;
 const grade=pct>=90?"A*":pct>=80?"A":pct>=70?"B":pct>=60?"C":pct>=50?"D":"E";
 return{score:Math.round(score*100)/100,max:BANK.length,right,wrong,skipped,pct,grade,bySection}}
function sample(){return{attempts:[]}}
function test(){const all=BANK.map(q=>q.a);const r=mark(all,0.25);
 const none=mark(new Array(BANK.length).fill(null),0.25);
 return r.pct===100&&r.grade==="A*"&&none.skipped===BANK.length&&mark(BANK.map(()=>"x"),0.25).score===-3}
return{BANK,mark,sample,test};
""",
 init=r"""
let answers=[],flags=[],idx=0,deadline=0,timer=null,running=false;
function render(){$("#history").innerHTML=S.attempts.length?
 `<h3>Past attempts</h3><ul class="clean">${S.attempts.slice(-5).reverse().map(a=>
 `<li class="small">${new Date(a.at).toLocaleString()} — <strong>${a.score}/${a.max} (${a.pct}%, grade ${a.grade})</strong></li>`).join("")}</ul>`:""}
function showQ(){const q=Core.BANK[idx];
 const left=Math.max(0,Math.round((deadline-Date.now())/1000));
 $("#exam").innerHTML=`<div class="row"><span class="pill">${esc(q.s)} · Q${idx+1}/${Core.BANK.length}</span>
 <span class="stat" style="font-size:26px" id="clock">${Math.floor(left/60)}:${String(left%60).padStart(2,"0")}</span>
 <button class="btn ghost small" id="flag">${flags[idx]?"🚩 Flagged":"Flag"}</button>
 <button class="btn danger" id="submit">Submit exam</button></div>
 <div class="row" style="margin:12px 0">${Core.BANK.map((_,i)=>
  `<button class="btn ${answers[i]!=null?"":"ghost"} small" data-jump="${i}" aria-label="Question ${i+1}">${i+1}${flags[i]?"🚩":""}</button>`).join("")}</div>
 <h3 style="font-size:22px">${esc(q.q)}</h3>
 <div class="grid">${[q.a,...q.w].sort().map(o=>
  `<button class="btn ${answers[idx]===o?"":"ghost"}" data-opt="${esc(o)}" style="text-align:left">${esc(o)}</button>`).join("")}</div>
 <div class="row" style="margin-top:12px"><button class="btn ghost" id="prev">← Prev</button>
 <button class="btn ghost" id="clear">Clear answer</button><button class="btn" id="next">Next →</button></div>`;
 $$("[data-opt]").forEach(b=>b.onclick=()=>{answers[idx]=b.dataset.opt;showQ()});
 $$("[data-jump]").forEach(b=>b.onclick=()=>{idx=+b.dataset.jump;showQ()});
 $("#flag").onclick=()=>{flags[idx]=!flags[idx];showQ()};
 $("#prev").onclick=()=>{idx=Math.max(0,idx-1);showQ()};
 $("#next").onclick=()=>{idx=Math.min(Core.BANK.length-1,idx+1);showQ()};
 $("#clear").onclick=()=>{answers[idx]=null;showQ()};
 $("#submit").onclick=()=>finish()}
function finish(){if(!running)return;running=false;clearInterval(timer);
 const r=Core.mark(answers,+$("#neg").value);
 S.attempts.push({at:Date.now(),...r});save();
 $("#exam").innerHTML=`<div class="stat">${r.score}/${r.max} · ${r.pct}% · Grade ${r.grade}</div>
 <p>✓ ${r.right} correct · ✕ ${r.wrong} wrong · ○ ${r.skipped} skipped</p>
 ${Object.entries(r.bySection).map(([s,v])=>`<p class="small"><strong>${esc(s)}</strong> ${v.right}/${v.total}</p>
 <div class="bar"><i style="width:${v.right/v.total*100}%"></i></div>`).join("")}
 <h3>Review</h3><ul class="clean">${Core.BANK.map((q,i)=>
  `<li class="small">${answers[i]===q.a?"✓":answers[i]==null?"○":"✕"} <strong>${esc(q.q)}</strong><br>
  <span class="muted">Answer: ${esc(q.a)} — ${esc(q.exp)}</span></li>`).join("")}</ul>`;
 render()}
$("#start").onclick=()=>{answers=new Array(Core.BANK.length).fill(null);
 flags=new Array(Core.BANK.length).fill(false);idx=0;running=true;
 deadline=Date.now()+ (+$("#mins").value)*60000;showQ();
 clearInterval(timer);timer=setInterval(()=>{const left=deadline-Date.now();
  const c=$("#clock");if(c)c.textContent=Math.floor(Math.max(0,left)/60000)+":"+
   String(Math.floor(Math.max(0,left)/1000)%60).padStart(2,"0");
  if(left<=0){toast("Time up — auto-submitted");finish()}},500)};
"""),

dict(slug="codeplayground", name="CodePlayground", category="Learn · Code",
 tagline="Write HTML/CSS/JS and see it run instantly in a sandboxed preview — with console capture and starter projects.",
 features=["Three editors (HTML, CSS, JS) with live sandboxed preview (iframe sandbox)","Console output captured from your code, errors included","Starter projects: counter, canvas art, fetch-free to-do","Your code autosaves locally; download as one HTML file","Sandbox: preview cannot touch this page or your storage"],
 limits="Browser JavaScript only (no Node/packages); the sandbox blocks storage/network from preview code by design.",
 body="""<div class="grid2"><section class="card"><h2>Code</h2>
 <label for="tpl">Starter project</label><select id="tpl"><option value="">— keep mine —</option>
 <option value="counter">Counter app</option><option value="canvas">Canvas art</option><option value="todo">To-do list</option></select>
 <label for="html">HTML</label><textarea id="html" style="min-height:110px;font-family:ui-monospace,Menlo,monospace"></textarea>
 <label for="css">CSS</label><textarea id="css" style="min-height:90px;font-family:ui-monospace,Menlo,monospace"></textarea>
 <label for="js">JavaScript</label><textarea id="js" style="min-height:130px;font-family:ui-monospace,Menlo,monospace"></textarea>
 <div class="row"><button class="btn" id="run">▶ Run</button><button class="btn ghost" id="dl">Download as HTML</button></div></section>
 <section class="card"><h2>Preview (sandboxed)</h2>
 <iframe id="preview" title="Code preview" sandbox="allow-scripts" style="width:100%;height:380px;border:1px solid var(--line);border-radius:12px;background:#fff"></iframe>
 <h3>Console</h3><pre class="out" id="console" aria-live="polite"></pre></section></div>""",
 core=r"""
function buildDocument(html,css,js){const bridge=`<script>
window.addEventListener("error",e=>parent.postMessage({type:"pg-error",msg:e.message},"*"));
["log","warn","error"].forEach(k=>{const orig=console[k];console[k]=(...a)=>{
 parent.postMessage({type:"pg-console",level:k,msg:a.map(x=>{try{return typeof x==="object"?JSON.stringify(x):String(x)}catch(e){return String(x)}}).join(" ")},"*");orig(...a)}});
<\\/script>`;
 return `<!DOCTYPE html><html><head><meta charset="utf-8"><style>${css}<\\/style></head>
<body>${html}${bridge}<script>try{${js}}catch(e){console.error(e.message)}<\\/script></body></html>`}
const TEMPLATES={
 counter:{html:"<h1>Counter</h1><p id='n'>0</p><button id='inc'>+1</button> <button id='dec'>-1</button>",
  css:"body{font-family:system-ui;text-align:center;padding:30px}#n{font-size:64px;font-weight:800}button{font-size:20px;padding:10px 22px}",
  js:"let n=0;const el=document.getElementById('n');\ndocument.getElementById('inc').onclick=()=>{el.textContent=++n;console.log('count',n)};\ndocument.getElementById('dec').onclick=()=>{el.textContent=--n};"},
 canvas:{html:"<h1>Generative circles</h1><canvas id='c' width='520' height='340'></canvas>",
  css:"body{font-family:system-ui;text-align:center}canvas{border:1px solid #ccc;border-radius:12px}",
  js:"const x=document.getElementById('c').getContext('2d');\nfor(let i=0;i<90;i++){x.beginPath();\nx.arc(Math.random()*520,Math.random()*340,4+Math.random()*36,0,7);\nx.fillStyle='hsla('+(Math.random()*360)+',75%,55%,0.55)';x.fill()}\nconsole.log('drew 90 circles');"},
 todo:{html:"<h1>To-do</h1><input id='t' placeholder='New task'> <button id='add'>Add</button><ul id='list'></ul>",
  css:"body{font-family:system-ui;padding:24px}li{margin:8px 0;font-size:18px}",
  js:"const list=document.getElementById('list');\ndocument.getElementById('add').onclick=()=>{\n const v=document.getElementById('t').value.trim();if(!v)return;\n const li=document.createElement('li');li.textContent=v;\n li.onclick=()=>li.style.textDecoration='line-through';\n list.appendChild(li);document.getElementById('t').value='';\n console.log('added',v)};"}};
function sample(){return{...TEMPLATES.counter}}
function test(){const doc=buildDocument("<p>hi</p>","p{color:red}","console.log(1)");
 return doc.includes("<p>hi</p>")&&doc.includes("pg-console")&&Object.keys(TEMPLATES).length===3}
return{buildDocument,TEMPLATES,sample,test};
""",
 init=r"""
function run(){$("#console").textContent="";
 $("#preview").srcdoc=Core.buildDocument(S.html,S.css,S.js)}
function render(){$("#html").value=S.html;$("#css").value=S.css;$("#js").value=S.js;run()}
["html","css","js"].forEach(id=>$("#"+id).addEventListener("input",e=>{
 S[id]=e.target.value;save()}));
$("#run").onclick=run;
document.addEventListener("keydown",e=>{if((e.ctrlKey||e.metaKey)&&e.key==="Enter")run()});
$("#tpl").onchange=e=>{const t=Core.TEMPLATES[e.target.value];if(!t)return;
 Object.assign(S,t);save();render();toast("Starter loaded — press Run")};
$("#dl").onclick=()=>download("my-page.html",
 `<!DOCTYPE html><html><head><meta charset="utf-8"><style>${S.css}</style></head><body>${S.html}<script>${S.js}<\/script></body></html>`,"text/html");
window.addEventListener("message",e=>{const d=e.data||{};
 if(d.type==="pg-console"||d.type==="pg-error"){
  $("#console").textContent+=(d.type==="pg-error"?"⚠ ":"")+d.msg+"\n"}});
"""),
]
