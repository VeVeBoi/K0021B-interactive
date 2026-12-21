"use strict";
const $=id=>document.getElementById(id);
const E=window.F3_EXAMPLES;
const FILES=window.F3_DATA;
const OUT=window.F3_OUTPUTS;
const modeSelect=$("mode"), target=$("content");
const q=new URLSearchParams(location.search);
const modes={runner:"Kör Pythonkod",plots:"Välj diagramtyp",beam:"Beräkning och observation",time:"Tid och sampling",quality:"Undersök en mätserie",repair:"Luckor och interpolation"};
let worker=null, ready=false, busy=false, pending=null, timer=null;
function esc(s){return String(s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));}
function status(s){const el=$("status");if(el)el.textContent=s}
function stop(message="Körningen avbröts. Du kan starta om."){
  if(worker)worker.terminate();worker=null;ready=false;busy=false;pending=null;clearTimeout(timer);
  if($("run"))$("run").disabled=false;
  if($("stop"))$("stop").disabled=true;
  status(message);
}
function pick(id){return E.find(e=>e.id===id)||E[0]}
function showMode(m){
  stop("");modeSelect.value=m;$("title").textContent=modes[m];
  ({runner,plots,beam,time,quality,repair}[m]||runner)();
}
modeSelect.addEventListener("change",()=>showMode(modeSelect.value));
function bind(id,func){$(id).addEventListener("input",func);func()}
function runner(){
  target.innerHTML=`<p>Välj ett exempel och ändra koden. När du trycker på <strong>Kör kod</strong> hämtas Python första gången. Därefter körs koden lokalt i din webbläsare. Första starten kan ta en stund; internetuppkoppling krävs.</p>
  <div class="control"><label for="ex">Kodexempel</label><select id="ex">${E.map(e=>`<option value="${e.id}">${esc(e.title)}</option>`).join("")}</select></div>
  <p class="note" id="task"></p><div class="workspace"><div><label for="code">Pythonkod (redigerbar)</label><textarea id="code" spellcheck="false" aria-label="Redigerbar Pythonkod"></textarea>
  <div class="controls"><button id="run">Kör kod</button><button id="stop" class="secondary" disabled>Avbryt</button><button id="reset" class="secondary">Återställ kod</button><button id="download" class="secondary">Spara .py</button></div><div id="status" role="status">Redo att starta. Python hämtas när du kör.</div></div>
  <div><h3>Utskrift och felmeddelanden</h3><pre id="stdout" aria-live="polite">Ingen körning ännu.</pre><h3>Figurer från körningen</h3><div id="results" class="card"><p class="muted">Dina figurer visas här efter körningen.</p></div></div></div>
  <details class="card"><summary>Förväntat resultat från originalkoden</summary><p class="muted">Förgenererat med Python. Resultatet här ändras inte när du redigerar koden.</p><div id="expected"></div></details><p class="muted">Varje körning får nya variabler. Kursens CSV-filer finns i mappen <code>data/</code>. Om kodlabbet inte startar, använd <a href="F3_ovningar.ipynb">notebooken</a> eller <a href="examples.json">exemplen</a> i din vanliga Pythonmiljö. Kör endast egen eller betrodd kod.</p>`;
  $("ex").value=pick(q.get("example")).id;
  function setExample(){
    const e=pick($("ex").value);$("code").value=e.code;$("task").textContent=e.task;
    $("expected").innerHTML=(e.figure?`<img class="figure" src="${esc(e.figure)}" alt="${esc(e.title)} – förväntat resultat">`:"")+(OUT[e.id]?`<pre>${esc(OUT[e.id])}</pre>`:"");
    if(!busy){$("stdout").textContent="Ingen körning ännu.";$("results").innerHTML='<p class="muted">Dina figurer visas här efter körningen.</p>'}
  }
  $("ex").onchange=setExample;$("reset").onclick=setExample;setExample();
  $("download").onclick=()=>{const a=document.createElement("a");const u=URL.createObjectURL(new Blob([$("code").value],{type:"text/x-python"}));a.href=u;a.download=pick($("ex").value).id+".py";a.click();setTimeout(()=>URL.revokeObjectURL(u),1000)};
  $("stop").onclick=()=>stop();
  $("run").onclick=()=>{
    if(busy)return;
    pending=$("code").value;busy=true;$("run").disabled=true;$("stop").disabled=false;
    $("stdout").textContent="";$("results").innerHTML="";
    timer=setTimeout(()=>stop("Tidsgränsen nåddes. Öppna sidan separat eller kör i lokal Python."),180000);
    if(ready){status("Kör Pythonkod …");worker.postMessage({type:"run",code:pending});return}
    try{worker=new Worker("python-worker.js")}catch(e){stop("Kodlabbet behöver öppnas via HTTPS eller lokal webbserver. "+e);return}
    worker.onerror=e=>stop("Python kunde inte starta. Kontrollera uppkoppling eller prova notebooken. "+e.message);
    worker.onmessage=({data})=>{
      if(data.type==="status")status(data.text);
      else if(data.type==="ready"){ready=true;status("Kör Pythonkod …");worker.postMessage({type:"run",code:pending})}
      else if(data.type==="fatal"){stop("Körningen kunde inte slutföras: "+data.text)}
      else if(data.type==="result"){
        clearTimeout(timer);busy=false;$("run").disabled=false;$("stop").disabled=true;
        const r=data.result;$("stdout").textContent=(r.stdout||"")+(r.error? "\n"+r.error:"")||"Ingen textutskrift.";
        if(!r.figures.length)$("results").textContent="Ingen figur skapades.";
        for(const [i,img] of r.figures.entries()){
          const im=document.createElement("img");im.src="data:image/png;base64,"+img;im.alt="Figur "+(i+1)+" från din körning";$("results").append(im);
          const a=document.createElement("a");a.href=im.src;a.download="figur-"+(i+1)+".png";a.textContent="Spara figur "+(i+1)+" (PNG)";$("results").append(a);
        }
        status(r.error?"Körningen innehöll ett fel. Läs meddelandet och försök igen.":"Klar. Ändra koden och kör igen.");
      }
    };
    worker.postMessage({type:"init",files:FILES});
  };
}
function plots(){
  const ex=E.filter(e=>/^0[3-8]_/.test(e.id));
  const answer={"03_line":"Visa utveckling längs en ordnad variabel. Linjen förbinder punkterna i den ordning du skickar dem.","04_scatter":"Visa relation mellan två numeriska variabler. Varje punkt är en observation.","05_bar":"Jämför ett värde per kategori. Staplarnas höjder har redan beräknats.","06_hist":"Visa hur många observationer som hamnar i varje värdeintervall. Intervallen styr upplösningen.","07_boxplot":"Jämför median, kvartiler och spridning. En punkt utanför lådan är inte automatiskt ett fel.","08_errorbar":"Visa ett mått och ett uttryckligen angivet spridningsmått. Här är det standardavvikelse, inte konfidensintervall."};
  target.innerHTML=`<p>Välj diagram efter den fråga du vill besvara. Figurerna har genererats av Matplotlib med koden nedan.</p><label for="plotType">Diagramtyp</label><select id="plotType">${ex.map(e=>`<option value="${e.id}">${esc(e.title)}</option>`).join("")}</select><div class="card"><p id="why"></p><img id="plotImg" class="figure" alt=""><h3>Pythonkod</h3><pre id="plotCode"></pre><a id="openCode" class="button" href="">Ändra och kör Pythonkoden</a></div>`;
  bind("plotType",()=>{const e=pick($("plotType").value);$("why").textContent=answer[e.id];$("plotImg").src=e.figure;$("plotImg").alt=e.title;$("plotCode").textContent=e.code;$("openCode").href="interactive.html?mode=runner&example="+e.id});
}
// SVG-diagram för de snabba simulatorerna. Axlar och enheter är alltid synliga.
function graph(series, xLabel, yLabel, bounds, opts={}){
  const W=720,H=335, m={l:75,r:25,t:20,b:62};
  const [x0,x1,y0,y1]=bounds;const X=x=>m.l+(x-x0)/(x1-x0)*(W-m.l-m.r),Y=y=>H-m.b-(y-y0)/(y1-y0)*(H-m.t-m.b);
  const c="#cbd5e1", d="#15365b";const fmt=v=>Math.abs(v)>=100?String(Math.round(v)):String(Math.round(v*10)/10);
  let s=`<svg class="chart" viewBox="0 0 ${W} ${H}" role="img" aria-label="${esc(opts.alt||xLabel+" mot "+yLabel)}" xmlns="http://www.w3.org/2000/svg"><defs><clipPath id="plotClip"><rect x="${m.l}" y="${m.t}" width="${W-m.l-m.r}" height="${H-m.t-m.b}"/></clipPath></defs><rect width="${W}" height="${H}" fill="white"/>`;
  if(opts.band){const [a,b]=opts.band;s+=`<rect x="${X(a)}" y="${m.t}" width="${X(b)-X(a)}" height="${H-m.t-m.b}" fill="#f3e5d5" opacity=".8"/>`}
  for(let i=0;i<=5;i++){const yy=y0+(y1-y0)*i/5;s+=`<path d="M${m.l} ${Y(yy)}H${W-m.r}" stroke="${c}" stroke-width="1"/><text x="${m.l-9}" y="${Y(yy)+4}" text-anchor="end" fill="${d}" font-size="12">${fmt(yy)}</text>`}
  const ticks=opts.xticks||Array.from({length:6},(_,i)=>[x0+(x1-x0)*i/5,fmt(x0+(x1-x0)*i/5)]);
  for(const [v,label] of ticks)s+=`<path d="M${X(v)} ${m.t}V${H-m.b}" stroke="${c}" stroke-width="1"/><text x="${X(v)}" y="${H-m.b+19}" text-anchor="middle" fill="${d}" font-size="12">${esc(label)}</text>`;
  s+=`<path d="M${m.l} ${m.t}V${H-m.b}H${W-m.r}" fill="none" stroke="${d}" stroke-width="1.5"/><g clip-path="url(#plotClip)">`;
  for(const line of series){let path="",started=false;for(const [x,y] of line.points){if(y===null||!Number.isFinite(y)){started=false;continue}path+=(started?"L":"M")+X(x).toFixed(2)+" "+Y(y).toFixed(2)+" ";started=true;}
    if(line.line!==false)s+=`<path d="${path}" fill="none" stroke="${line.color}" stroke-width="2.6" ${line.dash?'stroke-dasharray="6 5"':""}/>`;
    if(line.markers)for(const [x,y] of line.points)if(y!==null&&Number.isFinite(y))s+=`<circle cx="${X(x)}" cy="${Y(y)}" r="3.5" fill="${line.color}"/>`;
  }
  return s+`</g><text x="${(m.l+W-m.r)/2}" y="${H-13}" text-anchor="middle" fill="${d}" font-size="14">${esc(xLabel)}</text><text x="18" y="${(H-m.b+m.t)/2}" text-anchor="middle" transform="rotate(-90 18 ${(H-m.b+m.t)/2})" fill="${d}" font-size="14">${esc(yLabel)}</text></svg>`;
}
const BLUE="#27658f", ORANGE="#c17b38", GREY="#a1afbc";
const lin=(n,f)=>Array.from({length:n},(_,i)=>f(i));
function beam(){
  target.innerHTML=`<p>Ändra last och spännvidd för en fritt upplagd balk med jämnt utbredd last. Simulatorn räknar M(x) = qx(L−x)/2 och ritar kurvan i webbläsaren.</p><div class="controls"><div class="control"><label for="length">Spännvidd L [m]: <span id="lv"></span></label><input id="length" type="range" min="6" max="14" step="1" value="10"></div><div class="control"><label for="load">Last q [kN/m]: <span id="qv"></span></label><input id="load" type="range" min="2" max="12" step=".5" value="8"></div></div><label><input type="checkbox" id="obs" checked> Visa syntetiska momentobservationer från referensförsöket (L = 10 m)</label><div id="graph"></div><p id="metric" class="note"></p><a class="button" href="interactive.html?mode=runner&example=13_overlay">Prova motsvarande Matplotlibkod</a>`;
  function update(){const L=+$("length").value, Q=+$("load").value;$("lv").textContent=L;$("qv").textContent=Q;const points=lin(101,i=>{const x=L*i/100;return [x,Q*x*(L-x)/2]});const obs=FILES["moment_obs.csv"].trim().split(/\r?\n/).slice(1).map(l=>l.split(",").map(Number));const series=[{points,color:BLUE}];let show=$("obs").checked&&L===10;
    if(show)series.push({points:obs,color:ORANGE,markers:true,line:false});$("graph").innerHTML=graph(series,"Position [m]","Böjmoment [kNm]",[0,L,0,Math.max(Q*L*L/8,show?103:0)*1.13]);$("metric").textContent="Beräknat maxmoment: "+(Q*L*L/8).toFixed(1)+" kNm, vid x = "+(L/2).toFixed(1)+" m. "+(show?"Blå: beräkning. Orange: observationer.":($("obs").checked?"Observationerna döljs eftersom försöket avser L = 10 m.":"Endast beräknad kurva."));}
  ["length","load","obs"].forEach(id=>$(id).addEventListener("input",update));update();
}
function time(){
  target.innerHTML=`<p>Växla mellan två principer: tidsstämplar som text eller fysisk tid, respektive olika samplingsfrekvenser för en kort lastrespons.</p><label for="timeMode">Exempel</label><select id="timeMode"><option value="category">Tid som text / datetime</option><option value="sampling">Samplingsfrekvens</option></select><div id="timeControls" class="controls"></div><div id="graph"></div><p class="note" id="metric"></p><a class="button" href="interactive.html?mode=runner&example=15_datetime">Kör datetime-exemplet i Python</a>`;
  function render(){let cat=$("timeMode").value==="category";$("timeControls").innerHTML=cat?'<div class="control"><label for="axis">Tolkning av x-axeln</label><select id="axis"><option value="text">Text (kategori)</option><option value="time">Tid (minuter)</option></select></div>':'<div class="control"><label for="rate">Samplingsfrekvens</label><select id="rate"><option>1</option><option>2</option><option>5</option><option>20</option></select></div>';bind(cat?"axis":"rate",update);}
  function update(){if($("timeMode").value==="category"){let actual=$("axis").value==="time";let t=[0,1,10,12], lab=["08:00","08:01","08:10","08:12"], y=[12.5,13,12,12.8], a=actual?t:[0,1,2,3];$("graph").innerHTML=graph([{points:a.map((x,i)=>[x,y[i]]),color:BLUE,markers:true}],"Klockslag","Flöde [L/s]",[0,actual?12:3,11.8,13.2],{xticks:a.map((x,i)=>[x,lab[i]])});$("metric").textContent=actual?"Den nio minuter långa luckan mellan 08:01 och 08:10 syns genom avståndet på axeln.":"Textvärden får lika stora kategoriavstånd, även om tidsintervallen är olika."}
    else{const rate=+$("rate").value,f=x=>4+60*Math.exp(-(((x-2.37)/.38)**2)),dense=lin(301,i=>[i/50,f(i/50)]),sample=lin(6*rate+1,i=>[i/rate,f(i/rate)]);$("graph").innerHTML=graph([{points:dense,color:GREY},{points:sample,color:BLUE,markers:true}],"Tid [s]","Töjning [µε]",[0,6,0,70]);$("metric").textContent="Högsta observerade värde: "+Math.max(...sample.map(p=>p[1])).toFixed(1)+" µε. Grå: underliggande syntetisk signal. Blå: observationer vid "+rate+" Hz."}}
  $("timeMode").onchange=render;render();
}
function quality(){
  const cases={normal:["Övergående last","Kan vara normal respons när last passerar. Kontrollera mot händelse och övriga givare."],spike:["Enstaka topp","Kan vara en verklig impuls eller ett mätfel. Undersök annan sensor och mätlogg."],shift:["Nivåskifte","Kan vara en ny lastnivå, temperaturpåverkan eller förändrad sensorreferens. Kontrollera när förändringen uppstår."],drift:["Långsam drift","Kan bero på miljön eller sensorn. Jämför mot temperatur och referens."],flat:["Konstant nivå","Kan vara stabilt tillstånd eller en fastlåst sensor. Kontrollera upplösning och variation i andra kanaler."],gap:["Lucka","Saknade observationer; kontrollera förväntat samplingsintervall, logg och NaN."],noise:["Oscillation","Kan vara dynamisk respons eller störning; avgör genom mätningens syfte och jämförelser."]};
  target.innerHTML=`<p>Välj ett signalmönster. Beskriv först vad du ser och föreslå minst två möjliga förklaringar. Klicka därefter på vägledningen.</p><label for="pattern">Signalmönster</label><select id="pattern">${Object.entries(cases).map(([v,c])=>`<option value="${v}">${c[0]}</option>`).join("")}</select><div id="graph"></div><button id="reveal">Visa möjliga förklaringar</button><p class="note" id="reason" hidden></p>`;
  function update(){const type=$("pattern").value;const f=x=>({normal:5+50*Math.exp(-(((x-15)/3.7)**2)),spike:5+72*Math.exp(-(((x-14)/.22)**2)),shift:5+25*(x>=15),drift:5+.75*x,flat:17,gap:(x>12&&x<18)?null:5+50*Math.exp(-(((x-15)/3.7)**2)),noise:5+12*Math.sin(x*3)*Math.exp(-(((x-15)/5.5)**2))})[type];$("graph").innerHTML=graph([{points:lin(301,i=>[i/10,f(i/10)]),color:BLUE}],"Tid [s]","Töjning [µε]",[0,30,-10,85]);$("reason").hidden=true;}
  $("reveal").onclick=()=>{$("reason").textContent=cases[$("pattern").value][1];$("reason").hidden=false};bind("pattern",update)
}
function repair(){
  target.innerHTML=`<p>Simulera en lucka i en långsamt varierande signal eller en kort lastrespons. Jämför observerade värden med linjär interpolation och den dolda syntetiska signalen.</p><div class="controls"><div class="control"><label for="signal">Signal</label><select id="signal"><option value="slow">Långsam variation</option><option value="event">Lastpassage</option></select></div><div class="control"><label for="gapWidth">Luckans längd [observationer]: <span id="widthVal"></span></label><input id="gapWidth" type="range" min="1" max="7" step="2" value="3"></div></div><label><input type="checkbox" id="truth"> Visa syntetiskt facit (finns inte i verkliga mätdata)</label><div id="graph"></div><p id="metric" class="note"></p><a class="button" href="interactive.html?mode=runner&example=18_interpolate">Interpolera med Pandas i Python</a>`;
  function update(){const type=$("signal").value,n=+$("gapWidth").value;$("widthVal").textContent=n;const start=6-Math.floor(n/2),end=start+n-1;const event=type==="event";const v=lin(13,i=>event?5+45*Math.exp(-(((i-6)/1.35)**2)):8+.16*i+.18*Math.sin(i/2));const raw=v.map((y,i)=>i>=start&&i<=end?null:y);const est=raw.map((y,i)=>y===null?v[start-1]+(v[end+1]-v[start-1])*(i-start+1)/(n+1):y);const err=Math.max(...est.slice(start,end+1).map((y,i)=>Math.abs(y-v[start+i])));const series=[{points:raw.map((y,i)=>[i,y]),color:BLUE,markers:true},{points:est.map((y,i)=>[i,i>=start-1&&i<=end+1?y:null]),color:ORANGE,dash:true,markers:true}];if($("truth").checked)series.unshift({points:v.map((y,i)=>[i,y]),color:GREY,dash:true});$("graph").innerHTML=graph(series,"Tid ["+(event?"s":"min")+"]",event?"Töjning [µε]":"Temperatur [°C]",[0,12,event?0:7.8,event?55:10.3],{band:[start-.5,end+.5]});$("metric").textContent="Blå: observerat. Orange: interpolation. "+($("truth").checked?"Max absolut avvikelse i luckan: "+err.toFixed(2)+(event?" µε.":" °C."):"I verkliga data är värdena i luckan okända. Visa facit för att undersöka detta syntetiska fall.");}
  ["signal","gapWidth","truth"].forEach(id=>$(id).addEventListener("input",update));update();
}
showMode(modes[q.get("mode")]?q.get("mode"):"runner");
