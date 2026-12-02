/* Interactive tools: practice lists, adaptive quiz, mocks, flashcards, mistake log, progress. */
(function(){
const T=SQ.tools={};const LS=SQ.LS;const $=s=>document.querySelector(s);const base=document.body.dataset.base||'';
const byId=id=>SQ_BANK.find(q=>q.id===id);
function shuffleArr(a){a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]];}return a;}
/* ---------- practice list ---------- */
T.practice=function(w){
  const list=$('#plist');const params=new URLSearchParams(location.search);if(params.get('sub'))$('#fsub').value=params.get('sub');
  function draw(){const s=$('#fsub').value,d=$('#fd').value;let qs=SQ_BANK.filter(q=>q.w===w&&(!s||q.sub===s)&&(!d||q.d==d));
    if(!s){ /* interleave topics: round-robin across subtopics */ const g={};qs.forEach(q=>(g[q.sub]=g[q.sub]||[]).push(q));const ks=Object.keys(g);const out=[];let i=0;while(out.length<qs.length){const k=ks[i%ks.length];if(g[k].length)out.push(g[k].shift());i++;}qs=out;}
    list.innerHTML='';qs.forEach((q,i)=>{const el=document.createElement('div');list.appendChild(el);SQ.render(el,Object.assign({},q,{q:`<b>Q${i+1}.</b> `+q.q}));});
    if(!qs.length)list.innerHTML='<p class="muted">No questions match this filter.</p>';}
  $('#fsub').onchange=draw;$('#fd').onchange=draw;draw();};
/* ---------- adaptive ---------- */
T.adaptive=function(){
  const box=$('#adq'),info=$('#adinfo');let level=+LS.get('sq-ad-level',1);let seen=new Set();let run={n:0,c:0,subs:{}};
  const wf=$('#adweeks');
  function pick(){const ws=[...wf.querySelectorAll('input:checked')].map(i=>+i.value);if(!ws.length)return null;
    const hi=ws.filter(w=>w>=5),lo=ws.filter(w=>w<5);let pool=(hi.length&&lo.length)?(Math.random()<0.7?hi:lo):ws;
    let c=SQ_BANK.filter(q=>pool.includes(q.w)&&q.d===level&&!seen.has(q.id));
    if(!c.length)c=SQ_BANK.filter(q=>pool.includes(q.w)&&!seen.has(q.id)).sort((a,b)=>Math.abs(a.d-level)-Math.abs(b.d-level)).slice(0,6);
    if(!c.length){seen.clear();return pick();}
    /* bias toward weak subtopics */ const st=LS.get('sq-stats',{});c.sort((a,b)=>acc(st[a.sub])-acc(st[b.sub])+(Math.random()-.5)*0.6);return c[0];}
  function acc(s){return s&&s.n?s.c/s.n:0.5;}
  function paint(){info.innerHTML=`Level <span class="lvl">${[1,2,3].map(i=>`<i class="${i<=level?'on':''}"></i>`).join('')}</span> &nbsp; This session: <b>${run.c}/${run.n}</b> correct`;}
  function next(){const q=pick();if(!q){box.innerHTML='<p>Tick at least one week.</p>';return;}seen.add(q.id);const el=document.createElement('div');box.innerHTML='';box.appendChild(el);
    SQ.render(el,q,{onAnswer:(ok)=>{run.n++;if(ok)run.c++;const s=run.subs[q.sub]=run.subs[q.sub]||{n:0,c:0};s.n++;if(ok)s.c++;
      level=Math.max(1,Math.min(3,level+(ok?1:-1)));LS.set('sq-ad-level',level);paint();report();
      const nb=document.createElement('button');nb.className='btn primary';nb.textContent='Next question →';nb.style.marginTop='10px';nb.onclick=next;el.appendChild(nb);nb.focus();}});paint();}
  function report(){const st=LS.get('sq-stats',{});const rows=Object.entries(st).filter(([k,v])=>v.n>=2&&SQ_SUBS[k]).map(([k,v])=>[k,v.c/v.n,v.n]).sort((a,b)=>a[1]-b[1]);
    $('#adweak').innerHTML=rows.length?'<table><tr><th>Subtopic</th><th>Accuracy</th><th>Tries</th><th></th></tr>'+rows.slice(0,8).map(([k,a,n])=>`<tr><td>${SQ_SUBS[k].name} <span class="small muted">(W${SQ_SUBS[k].w})</span></td><td>${Math.round(a*100)}%${a<0.7?' ⚠️':''}</td><td>${n}</td><td><a href="${base}${SQ_SUBS[k].href}">Re-learn</a></td></tr>`).join('')+'</table>':'<p class="muted">Answer a few questions and your weakest subtopics appear here (all-time, across the site).</p>';SQ.math($('#adweak'));}
  wf.onchange=next;report();next();};
/* ---------- mock ---------- */
T.mock=function(){
  const pid=+(new URLSearchParams(location.search).get('paper')||1);const M=SQ_MOCKS.find(m=>m.id===pid)||SQ_MOCKS[0];
  const qs=M.items.map(byId).filter(Boolean);const ans={};let t0=null,timer=null,done=false;
  $('#mtitle').textContent=M.title;$('#mmeta').innerHTML=`${qs.length} questions · ${M.mins} minutes · about 70% from weeks 5 to 8 · numeric answers accept fractions like 7/8`;
  const area=$('#marea');
  $('#mstart').onclick=()=>{$('#mstart').style.display='none';t0=Date.now();$('#mbar').style.display='flex';
    qs.forEach((q,i)=>{const el=document.createElement('div');el.id='mq'+i;area.appendChild(el);SQ.render(el,Object.assign({},q,{q:`<b>Q${i+1}.</b> `+q.q}),{exam:true,onChange:v=>{ans[i]=v;upd();}});});
    const sb=document.createElement('button');sb.className='btn primary';sb.textContent='Submit paper';sb.onclick=()=>{if(confirm('Submit now?'))finish();};area.appendChild(sb);
    timer=setInterval(tick,1000);tick();};
  function upd(){$('#mans').textContent=Object.values(ans).filter(v=>v!==null&&v!==''&&!(Array.isArray(v)&&!v.length)).length+' / '+qs.length+' answered';}
  function tick(){const left=M.mins*60-Math.floor((Date.now()-t0)/1000);if(left<=0){finish();return;}$('#mclock').textContent=`⏱ ${Math.floor(left/60)}:${String(left%60).padStart(2,'0')}`;}
  function finish(){if(done)return;done=true;clearInterval(timer);let sc=0;const byW={},bySub={};
    qs.forEach((q,i)=>{const el=$('#mq'+i);const v=ans[i];const answered=v!==undefined&&v!==null&&v!==''&&!(Array.isArray(v)&&!v.length);
      const ok=answered?SQ.reveal(el,q,v,{}):false;if(!answered){SQ.reveal(el,q,q.t==='msq'?[]:(q.t==='num'?'':-1),{norecord:true});SQ.record(q,false,'blank');}
      if(ok)sc++;const w=byW[q.w]=byW[q.w]||{n:0,c:0};w.n++;if(ok)w.c++;const s=bySub[q.sub]=bySub[q.sub]||{n:0,c:0};s.n++;if(ok)s.c++;});
    const mins=Math.round((Date.now()-t0)/60000);const hist=LS.get('sq-mocks',[]);hist.push({p:pid,sc,n:qs.length,at:Date.now(),mins});LS.set('sq-mocks',hist);
    const hiN=qs.filter(q=>q.w>=5),hiC=hiN.filter((q,i)=>0).length;
    $('#mres').innerHTML=`<div class="card"><h2 id="result">Score: ${sc} / ${qs.length} (${Math.round(100*sc/qs.length)}%)</h2><p>Time used: ${mins} min.</p><table><tr><th>Week</th><th>Score</th></tr>${Object.entries(byW).map(([w,v])=>`<tr><td>Week ${w}${w>=5?' (70% block)':''}</td><td>${v.c}/${v.n}</td></tr>`).join('')}</table><h3>By subtopic</h3><table><tr><th>Subtopic</th><th>Score</th><th></th></tr>${Object.entries(bySub).sort((a,b)=>a[1].c/a[1].n-b[1].c/b[1].n).map(([s,v])=>`<tr><td>${SQ_SUBS[s].name}</td><td>${v.c}/${v.n}${v.c<v.n?' ⚠️':''}</td><td><a href="${base}${SQ_SUBS[s].href}">Lesson</a></td></tr>`).join('')}</table><p>Every question below now shows the answer and explanation. Wrong ones were added to your <a href="mistakes.html">mistake log</a>.</p></div>`;
    $('#mres').scrollIntoView();$('#mbar').style.display='none';SQ.math($('#mres'));}
};
/* ---------- flashcards (Leitner boxes = spaced repetition) ---------- */
T.flash=function(){
  const sel=$('#fweek');const w0=new URLSearchParams(location.search).get('w');if(w0)sel.value=w0;let deck=[],i=0;const card=$('#fcard');
  const box=LS.get('sq-leit',{});const key=c=>c.w+'|'+c.f;
  function build(){const w=sel.value;const due=$('#fdue').checked;deck=SQ_FLASH.filter(c=>(!w||c.w==w));if(due){const now=Date.now();deck=deck.filter(c=>{const b=box[key(c)];return !b||b.due<=now;});}
    deck=$('#fshuf').checked?shuffleArr(deck):deck;i=0;show();}
  function show(){card.classList.remove('flip');if(!deck.length){$('#ffront').innerHTML='<p>Nothing due. Untick "only due cards" to review everything.</p>';$('#fback').innerHTML='';$('#fpos').textContent='0/0';return;}
    const c=deck[i];$('#ffront').innerHTML=`<div><div class="small muted">Week ${c.w}</div>${c.f}</div>`;$('#fback').innerHTML=`<div>${c.b}</div>`;$('#fpos').textContent=`${i+1}/${deck.length}`;SQ.math(card);
    const b=box[key(c)];$('#fbox').textContent=b?`Box ${b.box}`:'New card';}
  card.onclick=()=>card.classList.toggle('flip');
  $('#fprev').onclick=()=>{i=(i-1+deck.length)%deck.length;show();};$('#fnext').onclick=()=>{i=(i+1)%deck.length;show();};
  const DAYS=[0,1,2,4,7,15];
  function grade(ok){if(!deck.length)return;const c=deck[i];const b=box[key(c)]||{box:1};b.box=ok?Math.min(5,b.box+1):1;b.due=Date.now()+DAYS[b.box]*864e5*(ok?1:0);box[key(c)]=b;LS.set('sq-leit',box);SQ.streak();i=(i+1)%deck.length;show();}
  $('#fknow').onclick=()=>grade(true);$('#fagain').onclick=()=>grade(false);
  document.addEventListener('keydown',e=>{if(e.target.tagName==='INPUT'||e.target.tagName==='SELECT')return;if(e.key===' '){e.preventDefault();card.classList.toggle('flip');}if(e.key==='j')grade(true);if(e.key==='k')grade(false);});
  sel.onchange=build;$('#fdue').onchange=build;$('#fshuf').onchange=build;
  $('#fcsv').onclick=()=>{const rows=[['week','front','back']].concat(SQ_FLASH.filter(c=>!sel.value||c.w==sel.value).map(c=>[c.w,c.f,c.b]));
    const csv=rows.map(r=>r.map(v=>'"'+String(v).replace(/"/g,'""')+'"').join(',')).join('\n');const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([csv],{type:'text/csv'}));a.download='stats2-quiz2-flashcards'+(sel.value?'-week'+sel.value:'')+'.csv';a.click();};
  build();};
/* ---------- mistake log ---------- */
T.mistakes=function(){const m=LS.get('sq-mist',{});const rows=Object.values(m).sort((a,b)=>(a.fixed-b.fixed)||b.t-a.t);const el=$('#mlist');
  if(!rows.length){el.innerHTML='<p class="muted">No mistakes logged yet. Every wrong answer anywhere on the site lands here automatically.</p>';return;}
  const open=rows.filter(r=>!r.fixed);$('#msum').innerHTML=`<b>${open.length}</b> open · <b>${rows.length-open.length}</b> fixed (answered right later)`;
  el.innerHTML='';rows.forEach(r=>{const q=byId(r.id);const d=document.createElement('div');d.className='card';
    d.innerHTML=`<div class="small muted">Week ${r.w} · ${(SQ_SUBS[r.sub]||{}).name||''} · wrong ${r.n}× · last ${new Date(r.t).toLocaleDateString()} ${r.fixed?'· <b style="color:var(--ok)">fixed</b>':''} · you answered: ${SQ.esc(r.given)}</div>`;
    if(q){const qd=document.createElement('div');d.appendChild(qd);SQ.render(qd,q);}else{d.innerHTML+=`<p><a href="${base}${r.href}">Open the question again →</a></p>`;}
    el.appendChild(d);});
  $('#mclear').onclick=()=>{if(confirm('Clear fixed items?')){const m2=LS.get('sq-mist',{});for(const k in m2)if(m2[k].fixed)delete m2[k];LS.set('sq-mist',m2);location.reload();}};};
/* ---------- progress ---------- */
T.progress=function(){const d=SQ.done();const st=LS.get('sq-stats',{});const ids=window.SQ_ALLPAGES||[];const by={};
  ids.forEach(([id,w,kind])=>{const b=by[w]=by[w]||{L:[0,0],Q:[0,0]};b[kind][1]++;if(d[id])b[kind][0]++;});
  let tn=0,tc=0;Object.values(st).forEach(v=>{tn+=v.n;tc+=v.c;});const mk=LS.get('sq-mocks',[]);
  $('#pstats').innerHTML=`<div><b>${Object.keys(d).length}</b><small>pages marked done</small></div><div><b>${tn}</b><small>questions answered</small></div><div><b>${tn?Math.round(100*tc/tn):0}%</b><small>accuracy</small></div><div><b>${SQ.streakCount()}</b><small>day streak</small></div><div><b>${mk.length?Math.max(...mk.map(m=>Math.round(100*m.sc/m.n)))+'%':'–'}</b><small>best mock</small></div>`;
  $('#pweeks').innerHTML='<table><tr><th>Week</th><th>Lessons</th><th>Solved questions read</th><th>Practice accuracy</th></tr>'+Object.entries(by).map(([w,b])=>{let n=0,c=0;Object.entries(st).forEach(([k,v])=>{if(v.w==w){n+=v.n;c+=v.c;}});const pct=b.L[1]?b.L[0]/b.L[1]:0;
    return `<tr><td><a href="weeks/w${w}.html">Week ${w}</a>${w>=5?' <span class="wtag">70%</span>':''}</td><td><div class="bar"><i style="width:${100*pct}%"></i></div><span class="small">${b.L[0]}/${b.L[1]}</span></td><td>${b.Q[0]}/${b.Q[1]}</td><td>${n?Math.round(100*c/n)+'% of '+n:'–'}</td></tr>`}).join('')+'</table>';
  $('#pmocks').innerHTML=mk.length?'<ul>'+mk.map(m=>`<li>Paper ${m.p}: ${m.sc}/${m.n} on ${new Date(m.at).toLocaleString()} (${m.mins} min)</li>`).join('')+'</ul>':'<p class="muted">No mock attempts yet.</p>';
  $('#preset').onclick=()=>{if(confirm('Erase ALL progress, stats, mistakes and flashcard boxes on this device?')){['sq-done','sq-stats','sq-mist','sq-mocks','sq-leit','sq-days','sq-plan','sq-ad-level'].forEach(k=>localStorage.removeItem(k));location.reload();}};};
/* ---------- study plan checkboxes ---------- */
T.plan=function(){const p=LS.get('sq-plan',{});document.querySelectorAll('input[data-plan]').forEach(c=>{c.checked=!!p[c.dataset.plan];c.onchange=()=>{const q=LS.get('sq-plan',{});q[c.dataset.plan]=c.checked;LS.set('sq-plan',q);SQ.streak();};});};
/* ---------- home dashboard ---------- */
T.home=function(){const d=SQ.done();const st=LS.get('sq-stats',{});let tn=0,tc=0;Object.values(st).forEach(v=>{tn+=v.n;tc+=v.c;});const ids=window.SQ_ALLPAGES||[];const L=ids.filter(x=>x[2]==='L');
  const el=$('#hstats');if(el)el.innerHTML=`<div><b>${L.filter(x=>d[x[0]]).length}/${L.length}</b><small>lessons done</small></div><div><b>${tn}</b><small>questions tried</small></div><div><b>${tn?Math.round(100*tc/tn):0}%</b><small>accuracy</small></div><div><b>${SQ.streakCount()}</b><small>day streak</small></div><div><b>${Object.values(LS.get('sq-mist',{})).filter(m=>!m.fixed).length}</b><small>mistakes to fix</small></div>`;
  const nx=L.find(x=>!d[x[0]]);const c=$('#hcontinue');if(c&&nx){c.href='lessons/'+nx[0]+'.html';c.textContent=d&&Object.keys(d).length?'Continue where you left off →':'Start lesson 1 →';}};

/* ---------- high-yield focused quiz ---------- */
T.highyield=function(){
  const box=$('#yquiz'), start=$('#ystart'); if(!box||!start) return;
  const subs=new Set((window.SQ_YIELD&&SQ_YIELD.subs)||[]);
  function pool(){
    let p=SQ_BANK.filter(q=>subs.has(q.sub));
    const hard=shuffleArr(p.filter(q=>q.d>=2)), easy=shuffleArr(p.filter(q=>q.d<2));
    p=hard.concat(easy);
    const g={}; p.forEach(q=>(g[q.sub]=g[q.sub]||[]).push(q));
    const ks=shuffleArr(Object.keys(g)); const out=[]; let j=0;
    while(out.length<20 && j<800){const k=ks[j%ks.length]; if(g[k]&&g[k].length) out.push(g[k].shift()); j++;}
    return out;
  }
  let qs=[], i=0, run={n:0,c:0};
  function paint(){const el=document.createElement('div'); box.innerHTML=''; box.appendChild(el);
    const q=qs[i]; if(!q){const st=LS.get('sq-stats',{});
      const rows=Object.entries(st).filter(([k,v])=>subs.has(k)&&v.n>=1&&SQ_SUBS[k]).map(([k,v])=>[k,v.c/v.n,v.n,SQ_SUBS[k].name]).sort((a,b)=>a[1]-b[1]);
      box.innerHTML=`<div class="card"><p>Score: <b>${run.c}/${run.n}</b> on this set.</p>` +
        (rows.length?('<p>How you are doing on these subtopics (this browser):</p><ul>'+rows.map(r=>`<li><a href="lessons/${r[0]}.html">${r[3]}</a> — ${Math.round(100*r[1])}% of ${r[2]}</li>`).join('')+'</ul>'):'') +
        '<p><button class="btn" type="button" id="yagain">Try another set</button></p></div>';
      const a=$('#yagain'); if(a)a.onclick=begin; SQ.math(box); return;}
    SQ.render(el, Object.assign({}, q, {q:`<b>${i+1} / ${qs.length}.</b> `+q.q}), {onAnswer(ok){run.n++; if(ok)run.c++; const b=document.createElement('p'); b.innerHTML=`<button class="btn primary" type="button">${i+1===qs.length?'See my score':'Next question'}</button>`; el.appendChild(b); b.querySelector('button').onclick=()=>{i++; paint();};}});
  }
  function begin(){qs=pool(); i=0; run={n:0,c:0}; start.disabled=true; paint();}
  start.onclick=begin;
};

})();
