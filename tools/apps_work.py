# Apps 31-40 : regex, JSON, CV, invoices, CRM, inventory, meetings, time, a11y, SEO
APPS = [
dict(slug="regexlab", name="RegexLab", category="Work · Developer",
 tagline="Test regular expressions with live match highlighting, capture groups, replacement preview and a cheat sheet.",
 features=["Live highlighting of every match in your test text","Capture-group table per match (named groups supported)","Replace mode with $1 / $<name> substitution preview","Flag toggles (g i m s u) + common-pattern library","Plain-English explanation of your pattern's tokens"],
 limits="JavaScript regex flavour; catastrophic-backtracking patterns can hang the tab — test on small text first.",
 body="""<section class="card"><h2>Pattern</h2><div class="row">
 <label style="flex:3">Regular expression<input id="pattern" type="text" style="font-family:ui-monospace,Menlo,monospace"></label>
 <label>Flags<input id="flags" type="text" maxlength="6" style="font-family:ui-monospace,Menlo,monospace"></label></div>
 <label>Library<select id="lib"><option value="">— choose a pattern —</option></select></label>
 <label for="text">Test text</label><textarea id="text" style="min-height:130px"></textarea>
 <h3>Matches <span class="pill" id="count"></span></h3><div id="highlight" class="out" style="white-space:pre-wrap"></div>
 <div id="groups"></div><div id="explain" class="small muted"></div></section>
 <section class="card" style="margin-top:16px"><h2>Replace</h2><div class="row">
 <label style="flex:2">Replacement (use $1, $&amp;)<input id="repl" type="text"></label></div>
 <pre class="out" id="replaced"></pre>
 <h3>Cheat sheet</h3><p class="small"><code>\\d</code> digit · <code>\\w</code> word char · <code>\\s</code> space ·
 <code>.</code> any · <code>* + ?</code> repeat · <code>{2,4}</code> count · <code>[abc]</code> class ·
 <code>(…)</code> group · <code>^ $</code> anchors · <code>|</code> or · <code>\\b</code> word boundary</p></section>""",
 core=r"""
const LIBRARY=[
 ["Email","[\\w.+-]+@[\\w-]+\\.[\\w.]+","gi"],
 ["URL","https?://[^\\s]+","gi"],
 ["Date (YYYY-MM-DD)","(\\d{4})-(\\d{2})-(\\d{2})","g"],
 ["Hex colour","#(?:[0-9a-f]{3}|[0-9a-f]{6})\\b","gi"],
 ["Hashtag","#\\w+","g"],
 ["Price","\\$\\s?\\d+(?:\\.\\d{2})?","g"],
 ["Repeated word","\\b(\\w+)\\s+\\1\\b","gi"]];
function findMatches(pattern,flags,text){const f=flags.includes("g")?flags:flags+"g";
 const re=new RegExp(pattern,f);const out=[];let m,guard=0;
 while((m=re.exec(text))&&guard++<500){out.push({match:m[0],index:m.index,
  groups:m.slice(1),named:m.groups?{...m.groups}:null});
  if(m[0]==="")re.lastIndex++}
 return out}
function explain(pattern){const tokens=[["\\d","a digit"],["\\w","a word character"],["\\s","whitespace"],
  [".","any character"],["*","zero or more of previous"],["+","one or more of previous"],
  ["?","optional previous"],["^","start of line/text"],["$","end of line/text"],
  ["|","or"],["\\b","word boundary"]];
 return tokens.filter(([t])=>pattern.includes(t)).map(([t,d])=>`${t} = ${d}`)}
function sample(){return{pattern:"(\\d{4})-(\\d{2})-(\\d{2})",flags:"g",
 text:"Launch on 2026-03-14, review 2026-04-02, ship 2026-05-20. Budget $1,250.",
 repl:"$3/$2/$1"}}
function test(){const m=findMatches("(\\d+)-(\\d+)","g","a 12-34 b 5-6");
 return m.length===2&&m[0].groups.join(",")==="12,34"&&LIBRARY.length===7
 &&"2026-03-14".replace(/(\d{4})-(\d{2})-(\d{2})/,"$3/$2/$1")==="14/03/2026"}
return{LIBRARY,findMatches,explain,sample,test};
""",
 init=r"""
function render(){$("#pattern").value=S.pattern;$("#flags").value=S.flags;
 if($("#text").value!==S.text)$("#text").value=S.text;$("#repl").value=S.repl;
 $("#lib").innerHTML='<option value="">— choose a pattern —</option>'+
  Core.LIBRARY.map((l,i)=>`<option value="${i}">${l[0]}</option>`).join("");
 try{const matches=Core.findMatches(S.pattern,S.flags,S.text);
  $("#count").textContent=matches.length+" match(es)";
  let html="",pos=0;
  for(const m of matches){html+=esc(S.text.slice(pos,m.index))+
   `<mark style="background:var(--accent);color:var(--on);border-radius:3px;padding:0 2px">${esc(m.match)}</mark>`;
   pos=m.index+m.match.length}
  html+=esc(S.text.slice(pos));
  $("#highlight").innerHTML=html||"<span class='muted'>No text</span>";
  $("#groups").innerHTML=matches.some(m=>m.groups.length)?
   "<table><tr><th>#</th><th>Match</th><th>Groups</th></tr>"+
   matches.map((m,i)=>`<tr><td>${i+1}</td><td><code>${esc(m.match)}</code></td>
   <td>${m.groups.map((g,j)=>`$${j+1}=<code>${esc(g??"—")}</code>`).join(" · ")}</td></tr>`).join("")+"</table>":"";
  const re=new RegExp(S.pattern,S.flags.includes("g")?S.flags:S.flags+"g");
  $("#replaced").textContent=S.text.replace(re,S.repl);
  $("#explain").innerHTML=Core.explain(S.pattern).map(esc).join(" · ")}
 catch(e){$("#count").textContent="invalid";
  $("#highlight").innerHTML="⚠ "+esc(e.message);$("#groups").innerHTML="";$("#replaced").textContent=""}}
["pattern","flags","repl"].forEach(id=>$("#"+id).addEventListener("input",e=>{
 S[id]=e.target.value;save();render()}));
$("#text").addEventListener("input",e=>{S.text=e.target.value;save();render()});
$("#lib").onchange=e=>{const l=Core.LIBRARY[+e.target.value];if(!l)return;
 S.pattern=l[1];S.flags=l[2];save();render()};
"""),

dict(slug="jsonstudio", name="JsonStudio", category="Work · Developer",
 tagline="Format, validate, explore and query JSON: tree view, path queries, statistics and diff between two documents.",
 features=["Format / minify with clear syntax-error location","Collapsible tree explorer for nested data","Path query (users[0].name, items.*.price) with results","Document stats: depth, keys, types, size","Diff two JSON documents key by key"],
 limits="JSON only (no YAML/XML); very large files (>5 MB) may feel slow in the tree view.",
 body="""<div class="grid2"><section class="card"><h2>JSON input</h2>
 <label for="src">Document A</label><textarea id="src" style="min-height:300px;font-family:ui-monospace,Menlo,monospace"></textarea>
 <div class="row"><button class="btn" id="format">Format</button><button class="btn ghost" id="minify">Minify</button>
 <button class="btn ghost" id="dl">Download .json</button></div><p id="status"></p>
 <h3>Path query</h3><div class="row"><label style="flex:2">Path<input id="path" type="text" placeholder="users.*.name"></label>
 <button class="btn" id="query">Query</button></div><pre class="out" id="qout"></pre></section>
 <section class="card"><h2>Tree &amp; stats</h2><div id="stats"></div><div id="tree" style="overflow:auto;max-height:420px"></div>
 <h3>Diff with document B</h3><label for="srcb">Document B</label>
 <textarea id="srcb" style="min-height:110px;font-family:ui-monospace,Menlo,monospace"></textarea>
 <button class="btn ghost" id="diff">Compare A → B</button><div id="diffout"></div></section></div>""",
 core=r"""
function parseSafe(text){try{return{ok:true,value:JSON.parse(text)}}
 catch(e){const m=e.message.match(/position (\d+)/);
  return{ok:false,error:e.message,position:m?+m[1]:null}}}
function stats(value){let keys=0,arrays=0,objects=0,strings=0,numbers=0,bools=0,nulls=0,maxDepth=0;
 (function walk(v,d){maxDepth=Math.max(maxDepth,d);
  if(Array.isArray(v)){arrays++;v.forEach(x=>walk(x,d+1))}
  else if(v&&typeof v==="object"){objects++;keys+=Object.keys(v).length;
   Object.values(v).forEach(x=>walk(x,d+1))}
  else if(typeof v==="string")strings++;else if(typeof v==="number")numbers++;
  else if(typeof v==="boolean")bools++;else nulls++})(value,0);
 return{keys,arrays,objects,strings,numbers,bools,nulls,maxDepth}}
function query(value,path){const parts=path.replace(/\[(\d+)\]/g,".$1").split(".").filter(Boolean);
 let current=[value];
 for(const part of parts){const next=[];
  for(const item of current){
   if(part==="*"){if(Array.isArray(item))next.push(...item);
    else if(item&&typeof item==="object")next.push(...Object.values(item))}
   else if(item!=null&&part in Object(item))next.push(item[part])}
  current=next}
 return current}
function diff(a,b,path=""){const out=[];
 const type=v=>Array.isArray(v)?"array":v===null?"null":typeof v;
 if(type(a)!==type(b)){out.push({path:path||"(root)",kind:"type",from:a,to:b});return out}
 if(a&&typeof a==="object"){const keys=new Set([...Object.keys(a),...Object.keys(b)]);
  for(const k of keys){const p=path?path+"."+k:k;
   if(!(k in a))out.push({path:p,kind:"added",to:b[k]});
   else if(!(k in b))out.push({path:p,kind:"removed",from:a[k]});
   else out.push(...diff(a[k],b[k],p))}}
 else if(a!==b)out.push({path:path||"(root)",kind:"changed",from:a,to:b});
 return out}
function sample(){return{src:JSON.stringify({project:"Harbour film",team:[{name:"Mara",role:"director"},{name:"Tomas",role:"sound"}],budget:1250,tags:["short","documentary"],published:false},null,2),
 srcb:JSON.stringify({project:"Harbour film",team:[{name:"Mara",role:"director"},{name:"Tomas",role:"editor"}],budget:1500,published:true},null,2),
 path:"team.*.name"}}
function test(){const s=sample();const a=JSON.parse(s.src),b=JSON.parse(s.srcb);
 return parseSafe("{bad").ok===false&&query(a,"team.*.name").join(",")==="Mara,Tomas"
 &&stats(a).objects===3&&diff(a,b).length>=3&&query(a,"team[1].role")[0]==="sound"}
return{parseSafe,stats,query,diff,sample,test};
""",
 init=r"""
function treeHTML(v,key=""){const label=key?`<strong>${esc(key)}</strong>: `:"";
 if(Array.isArray(v))return `<details open><summary>${label}[${v.length}]</summary>
  <div style="margin-left:18px">${v.map((x,i)=>treeHTML(x,String(i))).join("")}</div></details>`;
 if(v&&typeof v==="object")return `<details open><summary>${label}{${Object.keys(v).length}}</summary>
  <div style="margin-left:18px">${Object.entries(v).map(([k,x])=>treeHTML(x,k)).join("")}</div></details>`;
 const color=typeof v==="string"?"#1b8a43":typeof v==="number"?"#1565d8":"#c2185b";
 return `<div>${label}<span style="color:${color}">${esc(JSON.stringify(v))}</span></div>`}
function render(){if($("#src").value!==S.src)$("#src").value=S.src;
 if($("#srcb").value!==S.srcb)$("#srcb").value=S.srcb;$("#path").value=S.path;
 const r=Core.parseSafe(S.src);
 if(!r.ok){$("#status").innerHTML=`<strong>✕ Invalid JSON</strong> — ${esc(r.error)}${r.position!=null?" (near character "+r.position+")":""}`;
  $("#tree").innerHTML="";$("#stats").innerHTML="";return}
 const st=Core.stats(r.value);
 $("#status").innerHTML="<strong>✓ Valid JSON</strong> · "+new Blob([S.src]).size+" bytes";
 $("#stats").innerHTML=`<p class="small">${st.objects} objects · ${st.arrays} arrays · ${st.keys} keys ·
 ${st.strings} strings · ${st.numbers} numbers · depth ${st.maxDepth}</p>`;
 $("#tree").innerHTML=treeHTML(r.value)}
$("#src").addEventListener("input",e=>{S.src=e.target.value;save();render()});
$("#srcb").addEventListener("input",e=>{S.srcb=e.target.value;save()});
$("#path").addEventListener("input",e=>{S.path=e.target.value;save()});
$("#format").onclick=()=>{const r=Core.parseSafe(S.src);if(r.ok){S.src=JSON.stringify(r.value,null,2);save();render()}};
$("#minify").onclick=()=>{const r=Core.parseSafe(S.src);if(r.ok){S.src=JSON.stringify(r.value);save();render()}};
$("#dl").onclick=()=>download("document.json",S.src);
$("#query").onclick=()=>{const r=Core.parseSafe(S.src);if(!r.ok)return;
 const res=Core.query(r.value,S.path);
 $("#qout").textContent=res.length?JSON.stringify(res,null,2):"(no matches)"};
$("#diff").onclick=()=>{const a=Core.parseSafe(S.src),b=Core.parseSafe(S.srcb);
 if(!a.ok||!b.ok){$("#diffout").innerHTML="<p>⚠ Both documents must be valid JSON.</p>";return}
 const d=Core.diff(a.value,b.value);
 $("#diffout").innerHTML=d.length?"<ul class='clean'>"+d.map(x=>
  `<li class="small"><span class="pill">${x.kind}</span> <code>${esc(x.path)}</code>
  ${x.kind!=="added"?" from <code>"+esc(JSON.stringify(x.from))+"</code>":""}
  ${x.kind!=="removed"?" to <code>"+esc(JSON.stringify(x.to))+"</code>":""}</li>`).join("")+"</ul>"
  :"<p>✓ Documents are identical.</p>"};
"""),

dict(slug="resumeforge", name="ResumeForge", category="Work · Career",
 tagline="Build a clean, ATS-friendly CV: structured sections, keyword check against a job ad, and print-perfect layout.",
 features=["Structured editor: summary, experience, education, skills","ATS keyword match: paste a job ad, see coverage + missing terms","Bullet-point strength hints (verbs, numbers, length)","Two layouts (classic / modern) with live preview","Print to PDF via the browser — no watermark, no account"],
 limits="ATS check is keyword-based guidance, not a guarantee; design stays deliberately clean for parsers.",
 body="""<div class="grid2"><section class="card"><h2>Your details</h2>
 <label>Full name<input id="name" type="text"></label>
 <label>Headline<input id="headline" type="text"></label>
 <label>Email<input id="email" type="email"></label>
 <label>Location<input id="location" type="text"></label>
 <label>Summary<textarea id="summary" style="min-height:80px"></textarea></label>
 <label>Skills (comma separated)<input id="skills" type="text"></label>
 <h3>Experience</h3><div id="jobs"></div><button class="btn ghost" id="addjob">+ Job</button>
 <h3>Education</h3><div id="edus"></div><button class="btn ghost" id="addedu">+ Education</button>
 <h3>ATS keyword check</h3><label for="ad">Paste the job advert</label>
 <textarea id="ad" placeholder="We are looking for…"></textarea><div id="ats"></div></section>
 <section class="card"><h2>Preview</h2><div class="row">
 <label>Layout<select id="layout"><option>classic</option><option>modern</option></select></label>
 <button class="btn" onclick="window.print()">Print / PDF</button></div>
 <div id="preview" style="border:1px solid var(--line);border-radius:10px;padding:26px;margin-top:12px;background:#fff;color:#1a1a1a"></div></section></div>""",
 core=r"""
const STOP=new Set("the and for with you your our are will have has this that from who can all any per dans les des une est pour avec vous nous sur aux qui que par plus".split(" "));
function keywords(text){const freq={};
 (text.toLowerCase().match(/[a-zà-ÿ][a-zà-ÿ+#.-]{2,}/g)||[]).forEach(w=>{
  if(!STOP.has(w))freq[w]=(freq[w]||0)+1});
 return Object.entries(freq).sort((a,b)=>b[1]-a[1]).slice(0,24).map(([w])=>w)}
function atsCheck(cvText,adText){const kw=keywords(adText);const cv=cvText.toLowerCase();
 const found=kw.filter(k=>cv.includes(k)),missing=kw.filter(k=>!cv.includes(k));
 return{found,missing,score:kw.length?Math.round(found.length/kw.length*100):0}}
function bulletHints(bullets){return bullets.map(b=>{const hints=[];
 if(!/\d/.test(b))hints.push("add a number/result");
 if(b.split(/\s+/).length>26)hints.push("shorten (<26 words)");
 if(/^(responsible for|worked on|helped)/i.test(b))hints.push("start with a strong verb");
 return{bullet:b,hints}})}
function sample(){return{name:"Alex Martin",headline:"Video editor & motion designer",
 email:"alex@example.com",location:"Lyon, France",layout:"modern",
 summary:"Editor with 4 years crafting short-form documentary and social video. Fast, organised, obsessed with sound.",
 skills:"Premiere Pro, After Effects, DaVinci Resolve, motion design, sound design, subtitling",
 jobs:[{role:"Video Editor",company:"Studio Nord",period:"2022 — present",
   bullets:"Edited 120+ short videos reaching 8M views\nBuilt a template system cutting edit time by 40%"},
  {role:"Assistant Editor",company:"Local TV",period:"2020 — 2022",
   bullets:"Logged and synced 300 hours of rushes\nDelivered daily news packages to deadline"}],
 edus:[{school:"BTS Audiovisuel",period:"2018 — 2020"}],ad:""}}
function cvText(s){return [s.headline,s.summary,s.skills,
 ...s.jobs.map(j=>j.role+" "+j.bullets)].join(" ")}
function test(){const s=sample();const r=atsCheck(cvText(s),
 "Video editor with motion design and sound design experience in Premiere Pro");
 return r.score>=60&&keywords("the cat and the dog").includes("cat")
 &&bulletHints(["Responsible for stuff"])[0].hints.length===2}
return{keywords,atsCheck,bulletHints,cvText,sample,test};
""",
 init=r"""
function render(){["name","headline","email","location","summary","skills","ad"].forEach(id=>{
  if($("#"+id).value!==S[id])$("#"+id).value=S[id]});
 $("#layout").value=S.layout;
 $("#jobs").innerHTML=S.jobs.map((j,i)=>`<div style="border:1px solid var(--line);border-radius:10px;padding:12px;margin:10px 0">
  <div class="row"><label>Role<input type="text" data-job="role" data-i="${i}" value="${esc(j.role)}"></label>
  <label>Company<input type="text" data-job="company" data-i="${i}" value="${esc(j.company)}"></label>
  <label>Period<input type="text" data-job="period" data-i="${i}" value="${esc(j.period)}"></label>
  <button class="btn danger small" data-deljob="${i}" aria-label="Delete job">✕</button></div>
  <label>Achievements (one per line)<textarea data-job="bullets" data-i="${i}" style="min-height:70px">${esc(j.bullets)}</textarea></label></div>`).join("");
 $$("[data-job]").forEach(el=>el.onchange=()=>{S.jobs[+el.dataset.i][el.dataset.job]=el.value;save();render()});
 $$("[data-deljob]").forEach(b=>b.onclick=()=>{S.jobs.splice(+b.dataset.deljob,1);save();render()});
 $("#edus").innerHTML=S.edus.map((e,i)=>`<div class="row">
  <label>School / degree<input type="text" data-edu="school" data-i="${i}" value="${esc(e.school)}"></label>
  <label>Period<input type="text" data-edu="period" data-i="${i}" value="${esc(e.period)}"></label></div>`).join("");
 $$("[data-edu]").forEach(el=>el.onchange=()=>{S.edus[+el.dataset.i][el.dataset.edu]=el.value;save();render()});
 const modern=S.layout==="modern";
 $("#preview").innerHTML=`
  <div style="${modern?"border-left:6px solid var(--accent);padding-left:16px":"text-align:center"}">
  <div style="font-size:30px;font-weight:800">${esc(S.name)}</div>
  <div style="color:#555">${esc(S.headline)}</div>
  <div class="small" style="color:#666">${esc(S.email)} · ${esc(S.location)}</div></div>
  <p>${esc(S.summary)}</p>
  <h3 style="border-bottom:2px solid #ddd;padding-bottom:4px">Experience</h3>
  ${S.jobs.map(j=>`<p><strong>${esc(j.role)}</strong> — ${esc(j.company)} <span style="color:#666">(${esc(j.period)})</span></p>
   <ul>${j.bullets.split("\n").filter(Boolean).map(b=>`<li>${esc(b)}</li>`).join("")}</ul>`).join("")}
  <h3 style="border-bottom:2px solid #ddd;padding-bottom:4px">Education</h3>
  ${S.edus.map(e=>`<p><strong>${esc(e.school)}</strong> (${esc(e.period)})</p>`).join("")}
  <h3 style="border-bottom:2px solid #ddd;padding-bottom:4px">Skills</h3>
  <p>${S.skills.split(",").map(s=>`<span class="pill" style="color:#222">${esc(s.trim())}</span>`).join(" ")}</p>`;
 if(S.ad.trim()){const r=Core.atsCheck(Core.cvText(S),S.ad);
  $("#ats").innerHTML=`<p>Keyword coverage: <strong>${r.score}%</strong></p>
  <div class="bar"><i style="width:${r.score}%"></i></div>
  <p class="small">Found: ${r.found.map(esc).join(", ")||"—"}<br>
  Missing (add only if true!): <strong>${r.missing.map(esc).join(", ")||"none"}</strong></p>`}
 else $("#ats").innerHTML="<p class='small muted'>Paste an advert to check keyword coverage.</p>"}
["name","headline","email","location","summary","skills","ad"].forEach(id=>
 $("#"+id).addEventListener("input",e=>{S[id]=e.target.value;save();render()}));
$("#layout").onchange=e=>{S.layout=e.target.value;save();render()};
$("#addjob").onclick=()=>{S.jobs.push({role:"Role",company:"Company",period:"",bullets:""});save();render()};
$("#addedu").onclick=()=>{S.edus.push({school:"School",period:""});save();render()};
"""),

dict(slug="invoicedesk", name="InvoiceDesk", category="Work · Finance",
 tagline="Professional invoices in minutes: line items, VAT, discounts, numbering, due dates and a print-ready document.",
 features=["Multiple invoices with status (draft / sent / paid / overdue)","Line items with quantities, unit prices, per-line VAT rates","Discounts, totals HT/VAT/TTC computed live","Automatic numbering and due-date tracking","Print / PDF export, revenue summary by status"],
 limits="Local bookkeeping aid, not accounting software: check your country's invoice legal mentions and keep official records.",
 body="""<div class="grid-side"><section class="card"><h2>Invoices</h2><div id="list"></div>
 <button class="btn" id="new">+ New invoice</button><div id="summary" style="margin-top:14px"></div>
 <h3>Your business</h3><label>Name<input id="biz" type="text"></label>
 <label>Address<input id="bizaddr" type="text"></label>
 <label>Tax ID / SIRET<input id="biztax" type="text"></label></section>
 <section class="card"><h2>Edit invoice</h2><div class="row">
 <label>Client<input id="client" type="text"></label>
 <label>Status<select id="status"><option>draft</option><option>sent</option><option>paid</option></select></label></div>
 <div class="row"><label>Issue date<input id="issued" type="date"></label>
 <label>Due date<input id="due" type="date"></label>
 <label>Discount %<input id="discount" type="number" min="0" max="100"></label></div>
 <h3>Line items</h3><div id="items"></div><button class="btn ghost" id="additem">+ Line</button>
 <div id="totals" style="margin-top:14px"></div>
 <button class="btn" onclick="window.print()">Print / PDF invoice</button></section></div>""",
 core=r"""
function totals(inv){let ht=0,vat=0;const byRate={};
 for(const it of inv.items){const line=it.qty*it.price;ht+=line;
  const v=line*it.vat/100;vat+=v;byRate[it.vat]=(byRate[it.vat]||0)+v}
 const discount=ht*(inv.discount||0)/100;
 const vatAfter=vat*(1-(inv.discount||0)/100);
 return{ht:r2(ht),discount:r2(discount),vat:r2(vatAfter),ttc:r2(ht-discount+vatAfter),
  byRate:Object.fromEntries(Object.entries(byRate).map(([k,v])=>[k,r2(v*(1-(inv.discount||0)/100))]))}}
function r2(x){return Math.round(x*100)/100}
function effectiveStatus(inv,today=new Date().toISOString().slice(0,10)){
 return inv.status==="sent"&&inv.due<today?"overdue":inv.status}
function summary(invoices){const out={draft:0,sent:0,paid:0,overdue:0};
 invoices.forEach(i=>{out[effectiveStatus(i)]+=totals(i).ttc});
 return Object.fromEntries(Object.entries(out).map(([k,v])=>[k,r2(v)]))}
function nextNumber(invoices,year=new Date().getFullYear()){
 const nums=invoices.map(i=>parseInt((i.number.match(/(\d+)$/)||[])[1]||0));
 return `INV-${year}-${String(Math.max(0,...nums)+1).padStart(3,"0")}`}
function sample(){const today=new Date().toISOString().slice(0,10);
 const due=new Date(Date.now()+30*86400000).toISOString().slice(0,10);
 return{biz:"Studio Nord",bizaddr:"12 rue des Brumes, Lyon",biztax:"",current:0,invoices:[
  {id:"i1",number:"INV-2026-001",client:"Café du Port",status:"sent",issued:today,due,discount:0,
   items:[{desc:"Menu photography (half day)",qty:1,price:350,vat:20},
          {desc:"Retouching per image",qty:12,price:15,vat:20}]},
  {id:"i2",number:"INV-2026-002",client:"Bookshop Lumen",status:"paid",issued:today,due,discount:10,
   items:[{desc:"Social video pack",qty:1,price:600,vat:20}]}]}}
function test(){const s=sample();const t=totals(s.invoices[0]);
 return t.ht===530&&t.vat===106&&t.ttc===636&&nextNumber(s.invoices,2026)==="INV-2026-003"
 &&summary(s.invoices).paid>0}
return{totals,effectiveStatus,summary,nextNumber,sample,test};
""",
 init=r"""
const money=n=>n.toLocaleString(undefined,{style:"currency",currency:"EUR"});
function cur(){return S.invoices[Math.min(S.current,S.invoices.length-1)]}
function render(){const inv=cur();
 ["biz","bizaddr","biztax"].forEach(id=>{if($("#"+id).value!==S[id])$("#"+id).value=S[id]});
 $("#list").innerHTML="<ul class='clean'>"+S.invoices.map((x,i)=>{const st=Core.effectiveStatus(x);
  return `<li><button class="btn ${i===S.current?"":"ghost"} small" data-i="${i}">${esc(x.number)}</button>
  <span class="small">${esc(x.client)} · ${money(Core.totals(x).ttc)}</span>
  <span class="pill" ${st==="overdue"?'style="background:#f8d7da"':""}>${st}</span></li>`}).join("")+"</ul>";
 $$("[data-i]").forEach(b=>b.onclick=()=>{S.current=+b.dataset.i;save();render()});
 const sum=Core.summary(S.invoices);
 $("#summary").innerHTML=`<p class="small">Paid: <strong>${money(sum.paid)}</strong><br>
 Awaiting: <strong>${money(sum.sent)}</strong> · Overdue: <strong>${money(sum.overdue)}</strong><br>
 Drafts: ${money(sum.draft)}</p>`;
 if(!inv)return;
 $("#client").value=inv.client;$("#status").value=inv.status;
 $("#issued").value=inv.issued;$("#due").value=inv.due;$("#discount").value=inv.discount;
 $("#items").innerHTML=`<table><tr><th>Description</th><th>Qty</th><th>Unit €</th><th>VAT %</th><th>Total HT</th><th></th></tr>
 ${inv.items.map((it,i)=>`<tr>
  <td><input type="text" data-item="desc" data-i="${i}" value="${esc(it.desc)}"></td>
  <td><input type="number" step="any" data-item="qty" data-i="${i}" value="${it.qty}" style="width:70px"></td>
  <td><input type="number" step="any" data-item="price" data-i="${i}" value="${it.price}" style="width:90px"></td>
  <td><input type="number" step="any" data-item="vat" data-i="${i}" value="${it.vat}" style="width:70px"></td>
  <td>${money(it.qty*it.price)}</td>
  <td><button class="btn danger small" data-delitem="${i}" aria-label="Delete line">✕</button></td></tr>`).join("")}</table>`;
 $$("[data-item]").forEach(el=>el.onchange=()=>{const it=inv.items[+el.dataset.i];
  it[el.dataset.item]=el.dataset.item==="desc"?el.value:+el.value||0;save();render()});
 $$("[data-delitem]").forEach(b=>b.onclick=()=>{inv.items.splice(+b.dataset.delitem,1);save();render()});
 const t=Core.totals(inv);
 $("#totals").innerHTML=`<div style="border:1px solid var(--line);border-radius:12px;padding:16px">
 <p><strong>${esc(S.biz)}</strong> ${esc(S.bizaddr)} ${S.biztax?"· "+esc(S.biztax):""}<br>
 Invoice <strong>${esc(inv.number)}</strong> for <strong>${esc(inv.client)}</strong> · issued ${inv.issued} · due ${inv.due}</p>
 <table><tr><td>Subtotal (excl. VAT)</td><td style="text-align:right">${money(t.ht)}</td></tr>
 ${t.discount?`<tr><td>Discount ${inv.discount}%</td><td style="text-align:right">−${money(t.discount)}</td></tr>`:""}
 ${Object.entries(t.byRate).map(([rate,v])=>`<tr><td>VAT ${rate}%</td><td style="text-align:right">${money(v)}</td></tr>`).join("")}
 <tr><td><strong>Total due (incl. VAT)</strong></td><td style="text-align:right"><strong>${money(t.ttc)}</strong></td></tr></table></div>`}
["biz","bizaddr","biztax"].forEach(id=>$("#"+id).addEventListener("input",e=>{S[id]=e.target.value;save();render()}));
["client","status","issued","due"].forEach(id=>$("#"+id).addEventListener("change",e=>{cur()[id]=e.target.value;save();render()}));
$("#discount").onchange=e=>{cur().discount=Math.min(100,Math.max(0,+e.target.value||0));save();render()};
$("#additem").onclick=()=>{cur().items.push({desc:"New line",qty:1,price:100,vat:20});save();render()};
$("#new").onclick=()=>{const today=new Date().toISOString().slice(0,10);
 S.invoices.push({id:uid(),number:Core.nextNumber(S.invoices),client:"New client",status:"draft",
  issued:today,due:new Date(Date.now()+30*86400000).toISOString().slice(0,10),discount:0,
  items:[{desc:"Service",qty:1,price:100,vat:20}]});
 S.current=S.invoices.length-1;save();render()};
"""),

dict(slug="clientcrm-local", name="ClientCRM Local", category="Work · Sales",
 tagline="A private CRM on your device: pipeline stages, follow-up reminders, deal values and conversion stats — no cloud.",
 features=["Pipeline board: lead → contacted → proposal → won/lost","Follow-up dates with overdue highlighting","Deal values, weighted forecast by stage probability","Search, notes and last-contact tracking per client","Conversion rate and pipeline value dashboard"],
 limits="Single-user local CRM: no email integration, automation or team sharing — export JSON to back up.",
 body="""<section class="card"><h2>Dashboard</h2><div id="dash" class="grid"></div>
 <div id="followups"></div></section>
 <section class="card" style="margin-top:16px"><h2>Pipeline</h2>
 <div class="row"><label>Search<input id="search" type="search" placeholder="Name or company…"></label>
 <button class="btn" id="add">+ New client</button></div>
 <div id="board" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:12px;margin-top:14px"></div></section>
 <section class="card" style="margin-top:16px"><h2>Edit client</h2><div id="editor"></div></section>""",
 core=r"""
const STAGES=["lead","contacted","proposal","won","lost"];
const PROB={lead:0.1,contacted:0.3,proposal:0.6,won:1,lost:0};
function forecast(clients){return Math.round(clients.reduce((a,c)=>a+c.value*PROB[c.stage],0))}
function pipelineValue(clients){return clients.filter(c=>!["won","lost"].includes(c.stage))
 .reduce((a,c)=>a+c.value,0)}
function conversion(clients){const closed=clients.filter(c=>["won","lost"].includes(c.stage));
 return closed.length?Math.round(clients.filter(c=>c.stage==="won").length/closed.length*100):null}
function overdue(clients,today=new Date().toISOString().slice(0,10)){
 return clients.filter(c=>c.followUp&&c.followUp<today&&!["won","lost"].includes(c.stage))}
function sample(){const d=n=>new Date(Date.now()+n*86400000).toISOString().slice(0,10);
 const C=(name,company,stage,value,followUp,notes)=>({id:Math.random().toString(36).slice(2,8),name,company,stage,value,followUp,notes,email:""});
 return{selected:null,clients:[
  C("Mara Lopez","Café du Port","proposal",1200,d(2),"Menu shoot + social pack. Waiting on budget sign-off."),
  C("Tomas Rey","Bookshop Lumen","won",600,d(-20),"Delivered. Ask for testimonial."),
  C("Ines Park","Bakery Sol","contacted",450,d(-1),"Sent portfolio; follow up with seasonal idea."),
  C("Jonas Feld","Gym Atlas","lead",900,d(5),"Met at networking; needs launch video."),
  C("Awa Diop","Hotel Brume","lost",2000,d(-30),"Chose in-house. Revisit in spring.")]}}
function test(){const s=sample();
 return pipelineValue(s.clients)===2550&&conversion(s.clients)===50
 &&overdue(s.clients).length===1&&forecast(s.clients)>1500}
return{STAGES,PROB,forecast,pipelineValue,conversion,overdue,sample,test};
""",
 init=r"""
const money=n=>"€"+n.toLocaleString();
function render(){const q=($("#search").value||"").toLowerCase();
 const conv=Core.conversion(S.clients);
 $("#dash").innerHTML=[["Open pipeline",money(Core.pipelineValue(S.clients))],
  ["Weighted forecast",money(Core.forecast(S.clients))],
  ["Conversion",conv===null?"—":conv+"%"],
  ["Clients",S.clients.length]]
  .map(([k,v])=>`<div><div class="stat">${v}</div><div class="muted small">${k}</div></div>`).join("");
 const od=Core.overdue(S.clients);
 $("#followups").innerHTML=od.length?`<p>⚠ <strong>${od.length} overdue follow-up(s):</strong> ${od.map(c=>esc(c.name)+" ("+esc(c.company)+")").join(", ")}</p>`
  :"<p class='muted small'>No overdue follow-ups. ✓</p>";
 $("#board").innerHTML=Core.STAGES.map(stage=>`<div>
  <h3 style="text-transform:capitalize">${stage} <span class="pill">${S.clients.filter(c=>c.stage===stage).length}</span></h3>
  ${S.clients.filter(c=>c.stage===stage&&(!q||(c.name+" "+c.company).toLowerCase().includes(q)))
   .map(c=>`<button data-client="${c.id}" style="display:block;width:100%;text-align:left;margin:8px 0;padding:12px;border:1px solid var(--line);border-radius:10px;background:var(--surface);cursor:pointer">
   <strong>${esc(c.name)}</strong><br><span class="small muted">${esc(c.company)} · ${money(c.value)}</span>
   ${c.followUp?`<br><span class="small">↻ ${c.followUp}</span>`:""}</button>`).join("")||"<p class='small muted'>—</p>"}
 </div>`).join("");
 $$("[data-client]").forEach(b=>b.onclick=()=>{S.selected=b.dataset.client;save();render()});
 const c=S.clients.find(x=>x.id===S.selected);
 $("#editor").innerHTML=c?`<div class="grid">
  <label>Name<input id="e-name" type="text" value="${esc(c.name)}"></label>
  <label>Company<input id="e-company" type="text" value="${esc(c.company)}"></label>
  <label>Email<input id="e-email" type="email" value="${esc(c.email||"")}"></label>
  <label>Deal value €<input id="e-value" type="number" value="${c.value}"></label>
  <label>Stage<select id="e-stage">${Core.STAGES.map(s=>`<option ${s===c.stage?"selected":""}>${s}</option>`).join("")}</select></label>
  <label>Follow-up date<input id="e-followUp" type="date" value="${c.followUp||""}"></label></div>
  <label>Notes<textarea id="e-notes">${esc(c.notes||"")}</textarea></label>
  <div class="row"><button class="btn danger" id="e-del">Delete client</button></div>`
  :"<p class='muted'>Select a client card to edit.</p>";
 if(c){["name","company","email","stage","followUp","notes"].forEach(f=>{
   $("#e-"+f).onchange=e=>{c[f]=e.target.value;save();render()}});
  $("#e-value").onchange=e=>{c.value=+e.target.value||0;save();render()};
  $("#e-del").onclick=()=>{S.clients=S.clients.filter(x=>x.id!==c.id);S.selected=null;save();render()}}}
$("#search").addEventListener("input",render);
$("#add").onclick=()=>{const c={id:uid(),name:"New client",company:"Company",stage:"lead",
 value:500,followUp:new Date(Date.now()+3*86400000).toISOString().slice(0,10),notes:"",email:""};
 S.clients.push(c);S.selected=c.id;save();render()};
"""),

dict(slug="stockroom-pro", name="StockRoom Pro", category="Work · Inventory",
 tagline="Know what you have: SKUs, stock levels, low-stock alerts, valuation and a movement log — fully offline.",
 features=["Products with SKU, category, cost/price, reorder point","Stock movements: in / out / adjustment with history log","Low-stock alerts and total inventory valuation (cost & retail)","Search, category filter, margin per product","CSV export for spreadsheets"],
 limits="Single-location stockroom; no barcode scanning or multi-warehouse sync.",
 body="""<section class="card"><h2>Overview</h2><div id="dash" class="grid"></div><div id="alerts"></div></section>
 <div class="grid-side" style="margin-top:16px"><section class="card"><h2>Add product</h2>
 <label>Name<input id="name" type="text"></label><label>SKU<input id="sku" type="text"></label>
 <label>Category<input id="cat" type="text" value="General"></label>
 <div class="row"><label>Cost €<input id="cost" type="number" step="any"></label>
 <label>Price €<input id="price" type="number" step="any"></label></div>
 <div class="row"><label>Initial stock<input id="stock" type="number"></label>
 <label>Reorder at<input id="reorder" type="number"></label></div>
 <button class="btn" id="add">Add product</button>
 <h3>Movement log</h3><div id="log" style="max-height:260px;overflow:auto"></div></section>
 <section class="card"><h2>Stock</h2><div class="row">
 <label>Search<input id="search" type="search"></label>
 <button class="btn ghost" id="csv">Export CSV</button></div>
 <div id="table" style="overflow:auto;margin-top:12px"></div></section></div>""",
 core=r"""
function valuation(products){return{
 cost:Math.round(products.reduce((a,p)=>a+p.stock*p.cost,0)*100)/100,
 retail:Math.round(products.reduce((a,p)=>a+p.stock*p.price,0)*100)/100,
 units:products.reduce((a,p)=>a+p.stock,0)}}
function lowStock(products){return products.filter(p=>p.stock<=p.reorder)}
function margin(p){return p.price?Math.round((p.price-p.cost)/p.price*100):0}
function move(products,log,id,delta,reason){const p=products.find(x=>x.id===id);
 if(!p)return null;p.stock=Math.max(0,p.stock+delta);
 const entry={at:new Date().toISOString(),sku:p.sku,delta,reason,after:p.stock};
 log.unshift(entry);return entry}
function sample(){const P=(name,sku,cat,cost,price,stock,reorder)=>
 ({id:Math.random().toString(36).slice(2,8),name,sku,cat,cost,price,stock,reorder});
 return{log:[],products:[
  P("Canvas tote bag","BAG-001","Merch",4.2,14,86,20),
  P("A3 poster — Harbour","POS-014","Prints",2.1,12,14,25),
  P("Enamel pin — Gull","PIN-007","Merch",1.3,8,240,50),
  P("Photo book Vol.1","BOK-101","Books",11,29,9,10)]}}
function test(){const s=sample();const v=valuation(s.products);
 const log=[];move(s.products,log,s.products[0].id,-6,"sale");
 return v.units===349&&lowStock(s.products).length===2&&margin(s.products[0])===70
 &&s.products[0].stock===80&&log[0].after===80}
return{valuation,lowStock,margin,move,sample,test};
""",
 init=r"""
const money=n=>"€"+n.toLocaleString(undefined,{maximumFractionDigits:2});
function render(){const v=Core.valuation(S.products);const low=Core.lowStock(S.products);
 $("#dash").innerHTML=[["Units in stock",v.units],["Value at cost",money(v.cost)],
  ["Value at retail",money(v.retail)],["Products",S.products.length]]
  .map(([k,x])=>`<div><div class="stat">${x}</div><div class="muted small">${k}</div></div>`).join("");
 $("#alerts").innerHTML=low.length?`<p>⚠ <strong>Low stock:</strong> ${low.map(p=>esc(p.name)+" ("+p.stock+" left, reorder at "+p.reorder+")").join(" · ")}</p>`
  :"<p class='muted small'>All stock levels healthy. ✓</p>";
 const q=($("#search").value||"").toLowerCase();
 const rows=S.products.filter(p=>!q||(p.name+p.sku+p.cat).toLowerCase().includes(q));
 $("#table").innerHTML=`<table><tr><th>Product</th><th>SKU</th><th>Stock</th><th>Margin</th><th>Move</th><th></th></tr>
 ${rows.map(p=>`<tr><td><strong>${esc(p.name)}</strong><br><span class="small muted">${esc(p.cat)} · cost ${money(p.cost)} → ${money(p.price)}</span></td>
 <td>${esc(p.sku)}</td>
 <td><strong ${p.stock<=p.reorder?'style="color:#c62828"':""}>${p.stock}</strong></td>
 <td>${Core.margin(p)}%</td>
 <td><button class="btn ghost small" data-move="-1" data-id="${p.id}" aria-label="Remove one ${esc(p.name)}">−1</button>
 <button class="btn ghost small" data-move="1" data-id="${p.id}" aria-label="Add one ${esc(p.name)}">+1</button>
 <button class="btn ghost small" data-move="10" data-id="${p.id}">+10</button></td>
 <td><button class="btn danger small" data-del="${p.id}" aria-label="Delete ${esc(p.name)}">✕</button></td></tr>`).join("")}</table>`;
 $$("[data-move]").forEach(b=>b.onclick=()=>{const d=+b.dataset.move;
  Core.move(S.products,S.log,b.dataset.id,d,d>0?"restock":"sale");save();render()});
 $$("[data-del]").forEach(b=>b.onclick=()=>{S.products=S.products.filter(p=>p.id!==b.dataset.del);save();render()});
 $("#log").innerHTML=S.log.length?"<ul class='clean'>"+S.log.slice(0,20).map(e=>
  `<li class="small">${new Date(e.at).toLocaleString()} · ${esc(e.sku)} ${e.delta>0?"+":""}${e.delta} (${esc(e.reason)}) → ${e.after}</li>`).join("")+"</ul>"
  :"<p class='small muted'>No movements yet.</p>"}
$("#search").addEventListener("input",render);
$("#add").onclick=()=>{const name=$("#name").value.trim();if(!name)return;
 S.products.push({id:uid(),name,sku:$("#sku").value.trim()||"SKU-"+uid().slice(0,4).toUpperCase(),
  cat:$("#cat").value.trim()||"General",cost:+$("#cost").value||0,price:+$("#price").value||0,
  stock:Math.max(0,+$("#stock").value||0),reorder:Math.max(0,+$("#reorder").value||5)});
 $("#name").value=$("#sku").value="";save();render();toast("Product added ✓")};
$("#csv").onclick=()=>download("stock.csv","name,sku,category,cost,price,stock,reorder\n"+
 S.products.map(p=>[p.name,p.sku,p.cat,p.cost,p.price,p.stock,p.reorder]
 .map(v=>'"'+String(v).replace(/"/g,'""')+'"').join(",")).join("\n"),"text/csv");
"""),

dict(slug="meetingroom", name="MeetingRoom", category="Work · Meetings",
 tagline="Meetings that end with decisions: timed agenda, live notes, action items with owners, and clean minutes export.",
 features=["Agenda items with minute budgets and a running timer","Decisions log separate from discussion notes","Action items with owner + due date, carried to a checklist","Meeting cost calculator (people × rate × time) — eye-opening","Export minutes as Markdown"],
 limits="Facilitation aid for one device; no video, recording or shared live editing.",
 body="""<div class="grid2"><section class="card"><h2>Meeting</h2>
 <label>Title<input id="title" type="text"></label>
 <div class="row"><label>Attendees (count)<input id="people" type="number" min="1"></label>
 <label>Avg hourly cost €<input id="rate" type="number" min="0"></label></div>
 <div class="row"><span class="stat" id="clock">00:00</span>
 <button class="btn" id="start">Start</button><button class="btn ghost" id="reset-t">Reset</button></div>
 <p class="small" id="cost"></p>
 <h3>Agenda</h3><div id="agenda"></div>
 <div class="row"><input id="newitem" type="text" placeholder="Agenda item" aria-label="Agenda item">
 <input id="newmins" type="number" value="10" min="1" style="max-width:90px" aria-label="Minutes">
 <button class="btn" id="additem">Add</button></div></section>
 <section class="card"><h2>Decisions &amp; actions</h2>
 <label>Decision made<input id="decision" type="text"></label>
 <button class="btn ghost" id="adddec">Log decision</button><ul class="clean" id="decisions"></ul>
 <h3>Action items</h3><div class="row"><label style="flex:2">Task<input id="task" type="text"></label>
 <label>Owner<input id="owner" type="text"></label>
 <label>Due<input id="due" type="date"></label></div>
 <button class="btn ghost" id="addaction">Add action</button><div id="actions"></div>
 <h3>Notes</h3><label for="notes">Discussion notes</label><textarea id="notes"></textarea>
 <button class="btn" id="minutes">Download minutes (.md)</button></section></div>""",
 core=r"""
function agendaMinutes(agenda){return agenda.reduce((a,i)=>a+i.mins,0)}
function meetingCost(people,rate,minutes){return Math.round(people*rate*minutes/60*100)/100}
function minutesMarkdown(s){return `# ${s.title}\n\nAttendees: ${s.people} · Planned: ${agendaMinutes(s.agenda)} min\n\n`+
 `## Agenda\n${s.agenda.map(i=>`- [${i.done?"x":" "}] ${i.text} (${i.mins} min)`).join("\n")}\n\n`+
 `## Decisions\n${s.decisions.map(d=>"- "+d).join("\n")||"- (none)"}\n\n`+
 `## Action items\n${s.actions.map(a=>`- [${a.done?"x":" "}] ${a.task} — @${a.owner} by ${a.due}`).join("\n")||"- (none)"}\n\n`+
 `## Notes\n${s.notes||""}\n`}
function sample(){return{title:"Harbour film — weekly sync",people:4,rate:45,notes:"",
 agenda:[{id:"a1",text:"Review rough cut",mins:20,done:false},
         {id:"a2",text:"Sound mix feedback",mins:10,done:false},
         {id:"a3",text:"Release plan",mins:10,done:false}],
 decisions:["Release on the first Friday of next month"],
 actions:[{id:"x1",task:"Export final subtitles",owner:"Mara",due:new Date(Date.now()+4*86400000).toISOString().slice(0,10),done:false}]}}
function test(){const s=sample();
 return agendaMinutes(s.agenda)===40&&meetingCost(4,45,60)===180
 &&minutesMarkdown(s).includes("## Decisions")&&minutesMarkdown(s).includes("@Mara")}
return{agendaMinutes,meetingCost,minutesMarkdown,sample,test};
""",
 init=r"""
let timer=null,elapsed=0;
function fmtClock(s){return String(Math.floor(s/60)).padStart(2,"0")+":"+String(s%60).padStart(2,"0")}
function render(){$("#title").value=S.title;$("#people").value=S.people;$("#rate").value=S.rate;
 if($("#notes").value!==S.notes)$("#notes").value=S.notes;
 const planned=Core.agendaMinutes(S.agenda);
 $("#cost").innerHTML=`Planned <strong>${planned} min</strong> · estimated cost at plan: <strong>€${Core.meetingCost(S.people,S.rate,planned)}</strong>
 ${elapsed?` · so far: <strong>€${Core.meetingCost(S.people,S.rate,elapsed/60)}</strong>`:""}`;
 $("#agenda").innerHTML="<ul class='clean'>"+S.agenda.map(i=>`<li class="row">
  <input type="checkbox" data-agenda="${i.id}" ${i.done?"checked":""} style="flex:0" aria-label="Done: ${esc(i.text)}">
  <span style="flex:2;${i.done?"text-decoration:line-through":""}">${esc(i.text)}</span>
  <span class="pill">${i.mins} min</span>
  <button class="btn danger small" data-delagenda="${i.id}" aria-label="Delete agenda item">✕</button></li>`).join("")+"</ul>";
 $$("[data-agenda]").forEach(c=>c.onchange=()=>{S.agenda.find(i=>i.id===c.dataset.agenda).done=c.checked;save();render()});
 $$("[data-delagenda]").forEach(b=>b.onclick=()=>{S.agenda=S.agenda.filter(i=>i.id!==b.dataset.delagenda);save();render()});
 $("#decisions").innerHTML=S.decisions.map((d,i)=>`<li class="row"><span style="flex:2">✓ ${esc(d)}</span>
  <button class="btn danger small" data-deldec="${i}" aria-label="Delete decision">✕</button></li>`).join("");
 $$("[data-deldec]").forEach(b=>b.onclick=()=>{S.decisions.splice(+b.dataset.deldec,1);save();render()});
 const today=new Date().toISOString().slice(0,10);
 $("#actions").innerHTML="<ul class='clean'>"+S.actions.map(a=>`<li class="row">
  <input type="checkbox" data-action="${a.id}" ${a.done?"checked":""} style="flex:0" aria-label="Done: ${esc(a.task)}">
  <span style="flex:2;${a.done?"text-decoration:line-through":""}">${esc(a.task)}</span>
  <span class="small">@${esc(a.owner)} · ${a.due}${!a.done&&a.due<today?" ⚠ overdue":""}</span></li>`).join("")+"</ul>";
 $$("[data-action]").forEach(c=>c.onchange=()=>{S.actions.find(a=>a.id===c.dataset.action).done=c.checked;save();render()})}
$("#title").addEventListener("input",e=>{S.title=e.target.value;save()});
$("#people").onchange=e=>{S.people=Math.max(1,+e.target.value||1);save();render()};
$("#rate").onchange=e=>{S.rate=Math.max(0,+e.target.value||0);save();render()};
$("#notes").addEventListener("input",e=>{S.notes=e.target.value;save()});
$("#additem").onclick=()=>{const t=$("#newitem").value.trim();if(!t)return;
 S.agenda.push({id:uid(),text:t,mins:Math.max(1,+$("#newmins").value||10),done:false});
 $("#newitem").value="";save();render()};
$("#adddec").onclick=()=>{const t=$("#decision").value.trim();if(!t)return;
 S.decisions.push(t);$("#decision").value="";save();render()};
$("#addaction").onclick=()=>{const t=$("#task").value.trim();if(!t)return;
 S.actions.push({id:uid(),task:t,owner:$("#owner").value.trim()||"me",
  due:$("#due").value||new Date().toISOString().slice(0,10),done:false});
 $("#task").value="";save();render()};
$("#start").onclick=e=>{if(timer){clearInterval(timer);timer=null;e.target.textContent="Resume";return}
 e.target.textContent="Pause";
 timer=setInterval(()=>{elapsed++;$("#clock").textContent=fmtClock(elapsed);
  if(elapsed%15===0)render()},1000)};
$("#reset-t").onclick=()=>{clearInterval(timer);timer=null;elapsed=0;
 $("#clock").textContent="00:00";$("#start").textContent="Start";render()};
$("#minutes").onclick=()=>download("minutes.md",Core.minutesMarkdown(S),"text/markdown");
"""),

dict(slug="timeledger", name="TimeLedger", category="Work · Time",
 tagline="Track billable time by project: one-tap timer, manual entries, weekly totals and invoice-ready summaries.",
 features=["Live timer per project with start/stop","Manual entries for forgotten sessions","Billable amounts from per-project hourly rates","Week view totals and CSV export for invoicing","Rounding rules (exact / 6-min / 15-min)"],
 limits="Personal time tracking; no team timesheets, approvals or payroll.",
 body="""<section class="card"><h2>Timer</h2><div class="row">
 <label style="flex:2">Project<select id="project"></select></label>
 <label style="flex:2">What are you doing?<input id="task" type="text" placeholder="Editing chapter 2…"></label>
 <button class="btn" id="toggle">▶ Start</button><span class="stat" id="clock">0:00:00</span></div>
 <div id="projects" style="margin-top:14px"></div>
 <div class="row"><input id="newproj" type="text" placeholder="New project" aria-label="New project">
 <input id="newrate" type="number" placeholder="€/hour" style="max-width:110px" aria-label="Hourly rate">
 <button class="btn ghost" id="addproj">Add project</button></div></section>
 <section class="card" style="margin-top:16px"><h2>Entries</h2><div id="summary" class="grid"></div>
 <div class="row"><label>Manual entry (minutes)<input id="manual" type="number" min="1"></label>
 <button class="btn ghost" id="addmanual">Add to selected project</button>
 <label>Rounding<select id="rounding"><option value="1">Exact</option><option value="6">6 minutes</option><option value="15">15 minutes</option></select></label>
 <button class="btn ghost" id="csv">Export CSV</button></div>
 <div id="entries" style="margin-top:12px"></div></section>""",
 core=r"""
function roundMinutes(min,step){return step<=1?Math.round(min):Math.ceil(min/step)*step}
function entryAmount(entry,project,rounding=1){
 return Math.round(roundMinutes(entry.minutes,rounding)/60*project.rate*100)/100}
function summarise(entries,projects,rounding=1){const byProject={};let totalMin=0,totalAmt=0;
 for(const e of entries){const p=projects.find(x=>x.id===e.projectId);if(!p)continue;
  const amt=entryAmount(e,p,rounding);
  byProject[p.name]=byProject[p.name]||{minutes:0,amount:0};
  byProject[p.name].minutes+=roundMinutes(e.minutes,rounding);
  byProject[p.name].amount=Math.round((byProject[p.name].amount+amt)*100)/100;
  totalMin+=roundMinutes(e.minutes,rounding);totalAmt+=amt}
 return{byProject,totalMinutes:totalMin,totalAmount:Math.round(totalAmt*100)/100}}
function fmtDuration(min){const h=Math.floor(min/60),m=Math.round(min%60);
 return h?`${h}h ${String(m).padStart(2,"0")}m`:`${m}m`}
function sample(){const today=new Date().toISOString().slice(0,10);
 return{rounding:6,running:null,projects:[
  {id:"p1",name:"Harbour film",rate:45,color:"#0e7c61"},
  {id:"p2",name:"Café du Port — social",rate:40,color:"#c2185b"}],
 entries:[
  {id:"e1",projectId:"p1",task:"Rough cut v3",minutes:95,date:today},
  {id:"e2",projectId:"p1",task:"Sound mix",minutes:50,date:today},
  {id:"e3",projectId:"p2",task:"Menu shoot prep",minutes:35,date:today}]}}
function test(){const s=sample();const r=summarise(s.entries,s.projects,6);
 return roundMinutes(95,6)===96&&r.totalMinutes===186&&r.byProject["Harbour film"].amount>100
 &&fmtDuration(95)==="1h 35m"}
return{roundMinutes,entryAmount,summarise,fmtDuration,sample,test};
""",
 init=r"""
let tick=null;
function fmtClock(sec){const h=Math.floor(sec/3600),m=Math.floor(sec%3600/60),s=sec%60;
 return h+":"+String(m).padStart(2,"0")+":"+String(s).padStart(2,"0")}
function render(){$("#rounding").value=String(S.rounding);
 $("#project").innerHTML=S.projects.map(p=>`<option value="${p.id}">${esc(p.name)} (€${p.rate}/h)</option>`).join("");
 const sum=Core.summarise(S.entries,S.projects,S.rounding);
 $("#projects").innerHTML=S.projects.map(p=>{const s=sum.byProject[p.name]||{minutes:0,amount:0};
  return `<div class="row" style="margin:6px 0"><span style="flex:0 0 16px;height:16px;border-radius:4px;background:${p.color}"></span>
  <strong style="flex:2">${esc(p.name)}</strong><span>${Core.fmtDuration(s.minutes)}</span>
  <span class="pill">€${s.amount.toLocaleString()}</span></div>`}).join("");
 $("#summary").innerHTML=[["Total time",Core.fmtDuration(sum.totalMinutes)],
  ["Billable", "€"+sum.totalAmount.toLocaleString()],["Entries",S.entries.length]]
  .map(([k,v])=>`<div><div class="stat">${v}</div><div class="muted small">${k}</div></div>`).join("");
 $("#entries").innerHTML="<ul class='clean'>"+[...S.entries].reverse().map(e=>{
  const p=S.projects.find(x=>x.id===e.projectId);
  return `<li class="row"><span style="flex:2"><strong>${esc(e.task)}</strong>
  <span class="muted small">${esc(p?p.name:"")} · ${e.date}</span></span>
  <span>${Core.fmtDuration(e.minutes)}</span>
  <span class="pill">€${p?Core.entryAmount(e,p,S.rounding):0}</span>
  <button class="btn danger small" data-del="${e.id}" aria-label="Delete entry">✕</button></li>`}).join("")+"</ul>";
 $$("[data-del]").forEach(b=>b.onclick=()=>{S.entries=S.entries.filter(e=>e.id!==b.dataset.del);save();render()});
 if(S.running){$("#toggle").textContent="■ Stop";
  clearInterval(tick);tick=setInterval(()=>{$("#clock").textContent=
   fmtClock(Math.floor((Date.now()-S.running.since)/1000))},500)}
 else{$("#toggle").textContent="▶ Start";$("#clock").textContent="0:00:00";clearInterval(tick)}}
$("#toggle").onclick=()=>{if(S.running){const mins=Math.max(1,Math.round((Date.now()-S.running.since)/60000));
  S.entries.push({id:uid(),projectId:S.running.projectId,task:S.running.task||"Work session",
   minutes:mins,date:new Date().toISOString().slice(0,10)});
  S.running=null;save();render();toast("Logged "+Core.fmtDuration(mins)+" ✓")}
 else{S.running={projectId:$("#project").value,task:$("#task").value.trim(),since:Date.now()};
  save();render()}};
$("#addproj").onclick=()=>{const n=$("#newproj").value.trim();if(!n)return;
 S.projects.push({id:uid(),name:n,rate:+$("#newrate").value||40,
  color:["#1565d8","#b7791f","#1b8a43","#6d4c2f"][S.projects.length%4]});
 $("#newproj").value="";save();render()};
$("#addmanual").onclick=()=>{const mins=+$("#manual").value;if(!mins)return;
 S.entries.push({id:uid(),projectId:$("#project").value,
  task:$("#task").value.trim()||"Manual entry",minutes:mins,
  date:new Date().toISOString().slice(0,10)});save();render()};
$("#rounding").onchange=e=>{S.rounding=+e.target.value;save();render()};
$("#csv").onclick=()=>download("time-entries.csv","date,project,task,minutes,amount_eur\n"+
 S.entries.map(e=>{const p=S.projects.find(x=>x.id===e.projectId);
  return[e.date,p?p.name:"",e.task,e.minutes,p?Core.entryAmount(e,p,S.rounding):0]
  .map(v=>'"'+String(v).replace(/"/g,'""')+'"').join(",")}).join("\n"),"text/csv");
"""),

dict(slug="accesscheck", name="AccessCheck", category="Work · Accessibility",
 tagline="Audit any HTML for accessibility basics: headings, alt text, labels, contrast pairs and keyboard traps — locally.",
 features=["Paste HTML → instant checks (lang, title, headings order, alt, labels)","Colour-contrast tester with WCAG AA/AAA verdicts","Link-text and button-name quality checks","Score with prioritised fix list","Sample broken page included to learn from"],
 limits="Static checks catch common issues only — they cannot replace keyboard/screen-reader testing with real users.",
 body="""<div class="grid2"><section class="card"><h2>HTML to audit</h2>
 <label for="src">Paste page HTML</label><textarea id="src" style="min-height:320px;font-family:ui-monospace,Menlo,monospace"></textarea>
 <div class="row"><button class="btn" id="audit">Run audit</button>
 <button class="btn ghost" id="sample">Load broken sample</button></div>
 <div id="report" style="margin-top:14px"></div></section>
 <section class="card"><h2>Contrast tester</h2><div class="row">
 <label>Text colour<input id="fg" type="color" style="width:100%;height:48px"></label>
 <label>Background<input id="bg" type="color" style="width:100%;height:48px"></label></div>
 <div id="preview" style="border-radius:12px;padding:22px;margin-top:14px">
 <p style="font-size:20px;font-weight:700;margin:0">The harbour light turns</p>
 <p style="margin:6px 0 0">Normal body text at 16px — this is what AA judges.</p></div>
 <div id="verdict" style="margin-top:12px"></div>
 <h3>Quick wins checklist</h3><ul class="clean small">
 <li>✓ One h1, headings in order, never skip levels for size</li>
 <li>✓ Every image: alt text (or alt="" if decorative)</li>
 <li>✓ Every input has a visible label</li>
 <li>✓ Links describe their destination (“click here” fails)</li>
 <li>✓ Focus visible, full keyboard path, 44px touch targets</li></ul></section></div>""",
 core=r"""
function audit(html){const issues=[];const doc=html;
 const add=(level,msg)=>issues.push({level,msg});
 if(!/<html[^>]*\blang=/i.test(doc))add("error","<html> has no lang attribute — screen readers need it.");
 if(!/<title>[^<]+<\/title>/i.test(doc))add("error","Missing or empty <title>.");
 const h1=(doc.match(/<h1[\s>]/gi)||[]).length;
 if(h1===0)add("error","No <h1> heading.");
 if(h1>1)add("warn",h1+" <h1> elements — usually one main heading is clearer.");
 const levels=[...doc.matchAll(/<h([1-6])[\s>]/gi)].map(m=>+m[1]);
 for(let i=1;i<levels.length;i++)if(levels[i]>levels[i-1]+1)
  add("warn",`Heading level jumps h${levels[i-1]} → h${levels[i]} (skipped level).`);
 const imgs=doc.match(/<img\b[^>]*>/gi)||[];
 imgs.forEach((tag,i)=>{if(!/\balt\s*=/i.test(tag))add("error",`Image ${i+1} has no alt attribute.`)});
 const inputs=doc.match(/<input\b[^>]*>/gi)||[];
 inputs.forEach((tag,i)=>{const type=(tag.match(/type=["']?(\w+)/i)||[])[1]||"text";
  if(["hidden","submit","button"].includes(type))return;
  const id=(tag.match(/id=["']([^"']+)/i)||[])[1];
  const labelled=id&&new RegExp(`<label[^>]*for=["']${id}["']`,"i").test(doc);
  if(!labelled&&!/aria-label=/i.test(tag))add("error",`Input ${i+1} (${type}) has no associated label.`)});
 const links=[...doc.matchAll(/<a\b[^>]*>(.*?)<\/a>/gis)];
 links.forEach((m,i)=>{const text=m[1].replace(/<[^>]+>/g,"").trim();
  if(!text)add("error",`Link ${i+1} has no text.`);
  else if(/^(click here|here|link|more)$/i.test(text))add("warn",`Link text "${text}" does not describe its destination.`)});
 if(/tabindex=["']?[1-9]/i.test(doc))add("warn","Positive tabindex found — it usually breaks natural keyboard order.");
 if(!/<meta[^>]*name=["']viewport/i.test(doc))add("warn","No viewport meta — mobile zoom/layout may suffer.");
 const errors=issues.filter(i=>i.level==="error").length;
 const warns=issues.filter(i=>i.level==="warn").length;
 const score=Math.max(0,100-errors*15-warns*6);
 return{issues,errors,warns,score}}
function luminance(hex){const c=[1,3,5].map(i=>parseInt(hex.slice(i,i+2),16)/255)
 .map(v=>v<=0.03928?v/12.92:Math.pow((v+0.055)/1.055,2.4));
 return 0.2126*c[0]+0.7152*c[1]+0.0722*c[2]}
function contrast(a,b){const x=luminance(a),y=luminance(b);
 return Math.round(((Math.max(x,y)+0.05)/(Math.min(x,y)+0.05))*100)/100}
const BROKEN=`<html><head></head><body>
<h2>Welcome</h2><h4>Deals</h4>
<img src="boat.jpg">
<p>Best prices <a href="/x">click here</a></p>
<input type="email" placeholder="Email">
<div tabindex="3">Menu</div>
</body></html>`;
function sample(){return{src:BROKEN,fg:"#777777",bg:"#ffffff"}}
function test(){const r=audit(BROKEN);
 const good=audit('<html lang="en"><head><title>Hi</title><meta name="viewport" content="width=device-width"></head><body><h1>Hi</h1><img src="x" alt="Boat"><label for="e">Email</label><input id="e" type="email"><a href="/about">About us</a></body></html>');
 return r.errors>=4&&good.score===100&&contrast("#000000","#ffffff")===21}
return{audit,contrast,BROKEN,sample,test};
""",
 init=r"""
function report(){const r=Core.audit(S.src);
 $("#report").innerHTML=`<div class="stat">${r.score}/100</div>
 <p class="small muted">${r.errors} error(s) · ${r.warns} warning(s)</p>
 ${r.issues.length?"<ul class='clean'>"+r.issues.map(i=>
  `<li class="small">${i.level==="error"?"🔴":"🟠"} ${esc(i.msg)}</li>`).join("")+"</ul>"
  :"<p>✓ No issues found by these checks. Now test with keyboard + screen reader.</p>"}`}
function render(){if($("#src").value!==S.src)$("#src").value=S.src;
 $("#fg").value=S.fg;$("#bg").value=S.bg;
 const pv=$("#preview");pv.style.background=S.bg;pv.style.color=S.fg;
 const ratio=Core.contrast(S.fg,S.bg);
 $("#verdict").innerHTML=`<p>Contrast ratio: <strong>${ratio}:1</strong></p>
 <p class="small">${ratio>=7?"✓ AAA for normal text":ratio>=4.5?"✓ AA for normal text (AAA for large)":
  ratio>=3?"△ Only AA for large text (≥24px / bold 19px)":"✕ Fails WCAG — darken text or lighten background"}</p>
 <div class="bar"><i style="width:${Math.min(100,ratio/21*100)}%"></i></div>`;
 report()}
$("#src").addEventListener("input",e=>{S.src=e.target.value;save()});
$("#audit").onclick=report;
$("#sample").onclick=()=>{S.src=Core.BROKEN;save();render()};
$("#fg").oninput=e=>{S.fg=e.target.value;save();render()};
$("#bg").oninput=e=>{S.bg=e.target.value;save();render()};
"""),

dict(slug="seolocal", name="SeoLocal", category="Work · SEO",
 tagline="Optimise a page before publishing: title/meta checks, keyword density, heading structure and a Google-style preview.",
 features=["SERP preview (desktop + mobile truncation)","Title / meta description length and keyword checks","Heading outline and keyword density analysis","Readability + internal-link suggestions from your text","Local-business checklist (NAP, hours, reviews prompts)"],
 limits="On-page guidance only — rankings depend on far more (links, intent, competition). No tracking or crawling.",
 body="""<div class="grid2"><section class="card"><h2>Page content</h2>
 <label>Target keyword<input id="keyword" type="text"></label>
 <label>Page title<input id="title" type="text"></label>
 <label>Meta description<textarea id="meta" style="min-height:70px"></textarea></label>
 <label>URL slug<input id="slug" type="text"></label>
 <label>Body text (use # for headings)<textarea id="body" style="min-height:220px"></textarea></label></section>
 <section class="card"><h2>Search preview</h2><div id="serp" style="border:1px solid var(--line);border-radius:12px;padding:18px;background:#fff;color:#202124"></div>
 <h3>Checks</h3><div id="checks"></div>
 <h3>Local checklist</h3><div id="local"></div></section></div>""",
 core=r"""
function truncate(text,max){return text.length<=max?text:text.slice(0,max-1).trim()+"…"}
function density(body,keyword){const words=body.toLowerCase().match(/[a-zà-ÿ0-9]+/g)||[];
 if(!words.length||!keyword)return{count:0,pct:0,words:words.length};
 const kw=keyword.toLowerCase();let count=0;
 const hay=" "+words.join(" ")+" ";
 let idx=0;while((idx=hay.indexOf(" "+kw+" ",idx))>=0){count++;idx+=kw.length}
 return{count,pct:Math.round(count/words.length*1000)/10,words:words.length}}
function headings(body){return body.split("\n").filter(l=>/^#{1,3}\s/.test(l))
 .map(l=>({level:l.match(/^#+/)[0].length,text:l.replace(/^#+\s*/,"")}))}
function checks(s){const out=[];const kw=s.keyword.toLowerCase();
 const add=(ok,msg)=>out.push({ok,msg});
 add(s.title.length>=30&&s.title.length<=60,`Title length ${s.title.length} chars (aim 30–60)`);
 add(s.title.toLowerCase().includes(kw),"Keyword appears in the title");
 add(s.meta.length>=120&&s.meta.length<=160,`Meta description ${s.meta.length} chars (aim 120–160)`);
 add(s.meta.toLowerCase().includes(kw),"Keyword appears in the meta description");
 add(s.slug.toLowerCase().includes(kw.replace(/\s+/g,"-")),"Keyword in URL slug");
 const hs=headings(s.body);
 add(hs.filter(h=>h.level===1).length===1,"Exactly one H1 heading");
 add(hs.some(h=>h.level===1&&h.text.toLowerCase().includes(kw)),"Keyword in H1");
 const d=density(s.body,s.keyword);
 add(d.words>=300,`Body length ${d.words} words (aim 300+ for a service page)`);
 add(d.pct>=0.5&&d.pct<=2.5,`Keyword density ${d.pct}% (${d.count} mentions; natural range ~0.5–2.5%)`);
 return{checks:out,score:Math.round(out.filter(c=>c.ok).length/out.length*100),density:d,headings:hs}}
function sample(){return{keyword:"harbour photography",title:"Harbour Photography in Lyon — Studio Nord",
 meta:"Harbour photography for cafés, hotels and brands in Lyon: dawn shoots, menu stories and social packs. See recent work and book a session.",
 slug:"harbour-photography-lyon",
 body:"# Harbour photography that sells the morning\n\nOur harbour photography sessions start before dawn, when the light is honest.\n\n## What is included\n\nTwo hours on location, retouched gallery within 72 hours, and crops for every platform. Harbour photography works because guests decide with their eyes first.\n\n## Recent work\n\nCafés, a bookshop and two hotels trusted our harbour photography this season. " +
 "Every shoot includes a shot list, weather backup plan and usage rights for web and social. ".repeat(6)}}
function test(){const s=sample();const r=checks(s);
 return r.score>=70&&density("cat cat dog","cat").count===2
 &&truncate("a".repeat(80),60).endsWith("…")&&headings("# A\n## B").length===2}
return{truncate,density,headings,checks,sample,test};
""",
 init=r"""
const LOCAL=["Business name, address, phone identical everywhere (NAP)",
 "Opening hours up to date on your Google profile",
 "City + service in title and H1 (done above?)",
 "Ask happy clients for reviews; reply to every one",
 "Photos of the real place, updated each season",
 "Embedded map + directions link on contact page"];
function render(){["keyword","title","meta","slug","body"].forEach(id=>{
  if($("#"+id).value!==S[id])$("#"+id).value=S[id]});
 $("#serp").innerHTML=`<div class="small" style="color:#4d5156">studio-nord.example › ${esc(S.slug)}</div>
 <div style="color:#1a0dab;font-size:20px;line-height:1.3">${esc(Core.truncate(S.title,60))}</div>
 <div class="small" style="color:#4d5156">${esc(Core.truncate(S.meta,155))}</div>`;
 const r=Core.checks(S);
 $("#checks").innerHTML=`<p>On-page score: <strong>${r.score}%</strong></p>
 <div class="bar"><i style="width:${r.score}%"></i></div>
 <ul class="clean">${r.checks.map(c=>`<li class="small">${c.ok?"✓":"✕"} ${esc(c.msg)}</li>`).join("")}</ul>
 <p class="small muted">Headings: ${r.headings.map(h=>"H"+h.level+" "+esc(h.text)).join(" · ")||"none"}</p>`;
 S.local=S.local||{};
 $("#local").innerHTML=LOCAL.map((item,i)=>`<label class="row" style="font-weight:400">
  <input type="checkbox" data-local="${i}" ${S.local[i]?"checked":""} style="flex:0"> ${item}</label>`).join("");
 $$("[data-local]").forEach(c=>c.onchange=()=>{S.local[c.dataset.local]=c.checked;save()})}
["keyword","title","meta","slug","body"].forEach(id=>
 $("#"+id).addEventListener("input",e=>{S[id]=e.target.value;save();render()}));
"""),
]
