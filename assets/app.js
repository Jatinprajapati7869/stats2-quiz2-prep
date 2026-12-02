/* Stats 2 Quiz 2 prep: shared engine. No build step; plain JS. */
(function(){
const LS={get:(k,d)=>{try{return JSON.parse(localStorage.getItem(k))??d}catch(e){return d}},set:(k,v)=>localStorage.setItem(k,JSON.stringify(v))};
const SQ=window.SQ={LS};
const DELIMS=[{left:'$$',right:'$$',display:true},{left:'\\[',right:'\\]',display:true},{left:'\\(',right:'\\)',display:false}];
SQ.math=function(el){if(window.renderMathInElement&&el){renderMathInElement(el,{delimiters:DELIMS,throwOnError:false,ignoredTags:['script','noscript','style','textarea','pre','code','option','input']});}};
const root=document.documentElement;
root.dataset.theme=LS.get('sq-theme',matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light');
SQ.esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
/* ---------- progress ---------- */
SQ.done=()=>LS.get('sq-done',{});
SQ.setDone=(id,v)=>{const d=SQ.done();if(v)d[id]=Date.now();else delete d[id];LS.set('sq-done',d);paintTicks();SQ.streak();};
function paintTicks(){const d=SQ.done();document.querySelectorAll('[data-pid]').forEach(a=>{const t=a.querySelector('.tick');if(t)t.textContent=d[a.dataset.pid]?'✓':'';});}
SQ.streak=function(){const days=LS.get('sq-days',{});days[new Date().toISOString().slice(0,10)]=1;LS.set('sq-days',days);};
SQ.streakCount=function(){const days=LS.get('sq-days',{});let n=0,d=new Date();for(;;){const k=d.toISOString().slice(0,10);if(days[k]){n++;d.setDate(d.getDate()-1);}else break;}return n;};
/* ---------- answer stats + mistake log ---------- */
SQ.record=function(q,ok,given){
  const st=LS.get('sq-stats',{});const k=q.sub||'general';st[k]=st[k]||{n:0,c:0,w:q.w};st[k].n++;if(ok)st[k].c++;LS.set('sq-stats',st);
  const m=LS.get('sq-mist',{});
  if(!ok){m[q.id]={id:q.id,w:q.w,sub:q.sub,t:Date.now(),given:String(given),n:((m[q.id]||{}).n||0)+1,fixed:false,href:q.href||location.pathname.split('/').slice(-2).join('/')};}
  else if(m[q.id]){m[q.id].fixed=true;}
  LS.set('sq-mist',m);SQ.streak();
};
/* ---------- question renderer ---------- */
function parseNum(s){s=String(s).trim().replace(/,/g,'');if(!s)return NaN;if(!/^[0-9+\-*/(). eE]+$/.test(s))return NaN;try{const v=Function('"use strict";return ('+s+')')();return typeof v==='number'?v:NaN}catch(e){return NaN}}
SQ.check=function(q,val){
  if(q.t==='num'){const v=parseNum(val);const tol=q.tol!=null?q.tol:Math.max(0.011,Math.abs(q.a)*0.005);return !isNaN(v)&&Math.abs(v-q.a)<=tol+1e-12;}
  if(q.t==='msq'){const a=[...q.a].sort().join(),b=[...val].sort().join();return a===b;}
  return val===q.a;
};
SQ.fmtAns=function(q){if(q.t==='num')return q.ans_tex||String(q.a);const L='ABCDEFGH';return q.t==='msq'?q.a.map(i=>L[i]).join(', '):L[q.a];};
SQ.render=function(el,q,opt){
  opt=opt||{};const L='ABCDEFGH';const name='q'+Math.random().toString(36).slice(2);
  const head=`<div class="qh">${q.w?`<span class="tag">Week ${q.w}</span>`:''}${q.subname?`<span class="tag">${SQ.esc(q.subname)}</span>`:''}${q.d?`<span class="lvl" title="difficulty ${q.d}/3">${[1,2,3].map(i=>`<i class="${i<=q.d?'on':''}"></i>`).join('')}</span>`:''}${q.t==='msq'?'<span class="tag hi">Select all that apply</span>':''}${q.t==='num'?'<span class="tag">Type a number</span>':''}</div>`;
  let body='';
  if(q.t==='num'){body=`<div class="numrow"><input type="text" inputmode="decimal" aria-label="your answer" placeholder="e.g. 0.25 or 1/4"><span class="small muted">${q.unit||''}</span></div>`;}
  else{body=q.o.map((o,i)=>`<label class="o"><input type="${q.t==='msq'?'checkbox':'radio'}" name="${name}" value="${i}"><span><b class="L">${L[i]}.</b> ${o}</span></label>`).join('');}
  el.classList.add('q');
  el.innerHTML=head+`<div class="stem">${q.q}</div>`+body+(opt.exam?'':`<div class="acts"><button class="btn primary chk">Check</button>${q.hint?'<button class="btn hintb">Hint</button>':''}</div><div class="hintbox box note" style="display:none">${q.hint||''}</div><div class="fb"></div>`);
  const labels=[...el.querySelectorAll('label.o')];
  labels.forEach(l=>l.querySelector('input').addEventListener('change',()=>{labels.forEach(x=>x.classList.toggle('sel',x.querySelector('input').checked));if(opt.onChange)opt.onChange(SQ.value(el,q));}));
  const ni=el.querySelector('.numrow input');if(ni){ni.addEventListener('input',()=>opt.onChange&&opt.onChange(ni.value));ni.addEventListener('keydown',e=>{if(e.key==='Enter'&&!opt.exam)el.querySelector('.chk').click();});}
  if(!opt.exam){
    const hb=el.querySelector('.hintb');if(hb)hb.onclick=()=>{el.querySelector('.hintbox').style.display='block';};
    el.querySelector('.chk').onclick=()=>{const v=SQ.value(el,q);if(v===null||(Array.isArray(v)&&!v.length)||v===''){return;}SQ.reveal(el,q,v,opt);};
  }
  SQ.math(el);return el;
};
SQ.value=function(el,q){if(q.t==='num'){return el.querySelector('.numrow input').value;}const c=[...el.querySelectorAll('label.o input')].filter(i=>i.checked).map(i=>+i.value);return q.t==='msq'?c:(c.length?c[0]:null);};
SQ.reveal=function(el,q,v,opt){
  opt=opt||{};const ok=SQ.check(q,v);const L='ABCDEFGH';
  el.querySelectorAll('label.o').forEach((l,i)=>{const isA=q.t==='msq'?q.a.includes(i):q.a===i;l.classList.toggle('right',isA);l.classList.toggle('wrong',!isA&&l.querySelector('input').checked);l.querySelector('input').disabled=true;});
  const fb=el.querySelector('.fb')||el.appendChild(Object.assign(document.createElement('div'),{className:'fb'}));
  fb.className='fb show '+(ok?'ok':'no');
  fb.innerHTML=`<div class="verdict">${ok?'Correct!':'Not quite.'} <span class="small muted">Answer: ${q.t==='num'?(q.ans_tex||q.a):SQ.fmtAns(q)}</span></div><div>${q.e||''}</div>`;
  SQ.math(fb);
  if(!opt.norecord)SQ.record(q,ok,Array.isArray(v)?v.map(i=>L[i]).join(''):(q.t==='num'?v:L[v]));
  if(opt.onAnswer)opt.onAnswer(ok,v);return ok;
};
/* auto-init embedded questions */
function initEmbedded(){document.querySelectorAll('[data-q]').forEach(el=>{try{const q=JSON.parse(el.getAttribute('data-q'));SQ.render(el,q);}catch(e){console.warn('bad q',e)}});}
/* ---------- search ---------- */
function initSearch(){const inp=document.getElementById('search');if(!inp||!window.SQ_INDEX)return;const box=document.getElementById('hits');let sel=-1;
  const base=document.body.dataset.base||'';
  function run(){const t=inp.value.toLowerCase().trim();if(!t){box.style.display='none';return;}const ws=t.split(/\s+/);
    const r=SQ_INDEX.map(x=>{const hay=(x.t+' '+x.x).toLowerCase();let s=0;for(const w of ws){if(!hay.includes(w))return null;if(x.t.toLowerCase().includes(w))s+=5;s+=1;}return [s,x]}).filter(Boolean).sort((a,b)=>b[0]-a[0]).slice(0,12);
    box.innerHTML=r.length?r.map(([s,x])=>`<a href="${base}${x.u}"><b>${SQ.esc(x.t)}</b><small>${SQ.esc(x.k)}</small></a>`).join(''):'<a><small>No matches</small></a>';box.style.display='block';sel=-1;}
  inp.addEventListener('input',run);inp.addEventListener('keydown',e=>{const as=[...box.querySelectorAll('a')];if(e.key==='ArrowDown'){sel=Math.min(sel+1,as.length-1);}else if(e.key==='ArrowUp'){sel=Math.max(sel-1,0);}else if(e.key==='Enter'&&as[Math.max(sel,0)]&&as[Math.max(sel,0)].href){location.href=as[Math.max(sel,0)].href;return;}else if(e.key==='Escape'){box.style.display='none';inp.blur();return;}else return;e.preventDefault();as.forEach((a,i)=>a.classList.toggle('on',i===sel));});
  document.addEventListener('click',e=>{if(!box.contains(e.target)&&e.target!==inp)box.style.display='none';});
}
/* ---------- toc ---------- */
function initToc(){const toc=document.querySelector('.toc');if(!toc)return;const hs=[...document.querySelectorAll('main h2[id]')];if(!hs.length){toc.style.visibility='hidden';return;}
  toc.innerHTML='<div class="small muted" style="padding:0 8px 6px">On this page</div>'+hs.map(h=>`<a href="#${h.id}">${h.textContent}</a>`).join('');SQ.math(toc);
  const as=[...toc.querySelectorAll('a')];const io=new IntersectionObserver(es=>{es.forEach(e=>{if(e.isIntersecting){as.forEach(a=>a.classList.toggle('on',a.getAttribute('href')==='#'+e.target.id));}});},{rootMargin:'-60px 0px -70% 0px'});hs.forEach(h=>io.observe(h));}
/* ---------- boot ---------- */
document.addEventListener('DOMContentLoaded',()=>{
  const tb=document.getElementById('theme');if(tb)tb.onclick=()=>{const t=root.dataset.theme==='dark'?'light':'dark';root.dataset.theme=t;LS.set('sq-theme',t);};
  const mb=document.getElementById('menu');const side=document.querySelector('.side');if(mb&&side)mb.onclick=()=>side.classList.toggle('open');
  if(side){const cur=side.querySelector('a.current');if(cur){side.scrollTop=cur.offsetTop-side.clientHeight/3;}}
  paintTicks();initSearch();initToc();initEmbedded();
  const md=document.getElementById('markdone');if(md){const id=md.dataset.id;const upd=()=>{const d=SQ.done()[id];md.textContent=d?'✓ Marked as done':'Mark as done';md.classList.toggle('ok',!!d);};upd();md.onclick=()=>{SQ.setDone(id,!SQ.done()[id]);upd();};}
  document.addEventListener('keydown',e=>{if(['INPUT','TEXTAREA'].includes(document.activeElement.tagName))return;if(e.key==='/'){e.preventDefault();const s=document.getElementById('search');s&&s.focus();}
    if(e.key==='ArrowLeft'){const a=document.querySelector('.pager a.prev');a&&(location.href=a.href);}if(e.key==='ArrowRight'){const a=document.querySelector('.pager a.next');a&&(location.href=a.href);}});
  SQ.math(document.body);root.classList.add('math-ready');
  if(window.SQ_PAGE)window.SQ_PAGE();
});
})();
