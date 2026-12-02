/* Small teaching widgets. Labels are typeset with KaTeX (no ASCII math). */
(function(){
function tex(el,s,disp){if(window.katex)katex.render(s,el,{throwOnError:false,displayMode:!!disp});else el.textContent=s;}
function erf(x){const s=Math.sign(x);x=Math.abs(x);const t=1/(1+0.3275911*x);const y=1-(((((1.061405429*t-1.453152027)*t)+1.421413741)*t-0.284496736)*t+0.254829592)*t*Math.exp(-x*x);return s*y;}
const Phi=z=>0.5*(1+erf(z/Math.SQRT2));
const D={
 uniform:{name:'\\text{Uniform}[a,b]',p:[['a',-5,5,0,0.5],['b',-4,10,2,0.5]],pdf:(x,P)=>P.b>P.a&&x>=P.a&&x<=P.b?1/(P.b-P.a):0,cdf:(x,P)=>P.b<=P.a?0:Math.min(1,Math.max(0,(x-P.a)/(P.b-P.a))),mean:P=>(P.a+P.b)/2,vr:P=>(P.b-P.a)**2/12,rng:[-5,10],mt:'\\mathbb{E}[X]=\\tfrac{a+b}{2},\\ \\operatorname{Var}(X)=\\tfrac{(b-a)^2}{12}'},
 exp:{name:'\\text{Exp}(\\lambda)',p:[['λ',0.2,3,1,0.1]],pdf:(x,P)=>x<0?0:P['λ']*Math.exp(-P['λ']*x),cdf:(x,P)=>x<0?0:1-Math.exp(-P['λ']*x),mean:P=>1/P['λ'],vr:P=>1/P['λ']**2,rng:[-0.5,8],mt:'\\mathbb{E}[X]=\\tfrac1\\lambda,\\ \\operatorname{Var}(X)=\\tfrac1{\\lambda^2}'},
 normal:{name:'\\text{Normal}(\\mu,\\sigma^2)',p:[['μ',-3,3,0,0.1],['σ',0.3,3,1,0.1]],pdf:(x,P)=>Math.exp(-((x-P['μ'])**2)/(2*P['σ']**2))/(P['σ']*Math.sqrt(2*Math.PI)),cdf:(x,P)=>Phi((x-P['μ'])/P['σ']),mean:P=>P['μ'],vr:P=>P['σ']**2,rng:[-8,8],mt:'\\mathbb{E}[X]=\\mu,\\ \\operatorname{Var}(X)=\\sigma^2'}
};
const TEXN={'a':'a','b':'b','λ':'\\lambda','μ':'\\mu','σ':'\\sigma','lo':'\\text{from }c','hi':'\\text{to }d'};
function axes(ctx,W,H,x0,x1,y1,fn,shade,col){ctx.clearRect(0,0,W,H);const css=getComputedStyle(document.body);const ink=css.getPropertyValue('--mute');const pad=28;
  const X=v=>pad+(v-x0)/(x1-x0)*(W-2*pad),Y=v=>H-pad-(v/y1)*(H-2*pad);ctx.strokeStyle=ink;ctx.lineWidth=1;ctx.beginPath();ctx.moveTo(pad,H-pad);ctx.lineTo(W-pad,H-pad);ctx.stroke();
  ctx.fillStyle=ink;ctx.font='12px system-ui';for(let v=Math.ceil(x0);v<=x1;v+=Math.max(1,Math.round((x1-x0)/10))){ctx.fillText(String(v),X(v)-4,H-pad+15);}
  if(shade){ctx.fillStyle='rgba(255,122,26,.35)';ctx.beginPath();ctx.moveTo(X(shade[0]),Y(0));for(let i=0;i<=200;i++){const v=shade[0]+(shade[1]-shade[0])*i/200;ctx.lineTo(X(v),Y(fn(v)));}ctx.lineTo(X(shade[1]),Y(0));ctx.fill();}
  ctx.strokeStyle=col;ctx.lineWidth=2.4;ctx.beginPath();for(let i=0;i<=600;i++){const v=x0+(x1-x0)*i/600;const yy=Y(Math.min(fn(v),y1*1.2));i?ctx.lineTo(X(v),yy):ctx.moveTo(X(v),yy);}ctx.stroke();return {X,Y};}
function setupCanvas(c){const r=window.devicePixelRatio||1;const w=c.clientWidth,h=c.clientHeight;c.width=w*r;c.height=h*r;const ctx=c.getContext('2d');ctx.setTransform(r,0,0,r,0,0);return [ctx,w,h];}
function dist(el){
  el.innerHTML=`<h3>Distribution explorer</h3><p class="small muted">Move the sliders. The orange area on the PDF equals the height jump on the CDF. Both are \\(\\Pr(c\\lt X\\le d)\\).</p>
  <div class="ctrl"><label>Family <select class="fam"><option value="uniform">Uniform</option><option value="exp">Exponential</option><option value="normal" selected>Normal</option></select></label></div><div class="ctrl pars"></div>
  <div class="grid" style="grid-template-columns:1fr 1fr"><div><div class="small center lab1"></div><canvas class="plot pdf"></canvas></div><div><div class="small center lab2"></div><canvas class="plot cdf"></canvas></div></div><div class="out" style="margin-top:8px"></div>`;
  const fam=el.querySelector('.fam');let P={};
  function pars(){const d=D[fam.value];const box=el.querySelector('.pars');box.innerHTML='';P={};
    const all=d.p.concat([['lo',d.rng[0],d.rng[1],d===D.exp?0.5:-1,0.1],['hi',d.rng[0],d.rng[1],d===D.exp?2:1,0.1]]);
    all.forEach(([n,a,b,v,s])=>{P[n]=v;const lab=document.createElement('label');const sp=document.createElement('span');tex(sp,TEXN[n]);const inp=Object.assign(document.createElement('input'),{type:'range',min:a,max:b,step:s,value:v});const val=document.createElement('span');val.textContent=v;
      inp.oninput=()=>{P[n]=+inp.value;val.textContent=inp.value;draw();};lab.append(sp,inp,val);box.appendChild(lab);});draw();}
  function draw(){const d=D[fam.value];const [c1,w1,h1]=setupCanvas(el.querySelector('.pdf'));const [c2,w2,h2]=setupCanvas(el.querySelector('.cdf'));
    const [x0,x1]=d.rng;let ym=0;for(let i=0;i<=400;i++)ym=Math.max(ym,d.pdf(x0+(x1-x0)*i/400,P));ym=Math.min(ym*1.15||1,3);
    const lo=Math.min(P.lo,P.hi),hi=Math.max(P.lo,P.hi);const brand=getComputedStyle(document.body).getPropertyValue('--brand');
    axes(c1,w1,h1,x0,x1,ym,v=>d.pdf(v,P),[lo,hi],brand);const g=axes(c2,w2,h2,x0,x1,1.05,v=>d.cdf(v,P),null,brand);
    c2.strokeStyle='rgba(255,122,26,.9)';c2.setLineDash([4,4]);[lo,hi].forEach(v=>{c2.beginPath();c2.moveTo(g.X(x0),g.Y(d.cdf(v,P)));c2.lineTo(g.X(v),g.Y(d.cdf(v,P)));c2.lineTo(g.X(v),g.Y(0));c2.stroke();});c2.setLineDash([]);
    tex(el.querySelector('.lab1'),'\\text{PDF } f_X(x)\\text{ of }X\\sim '+d.name);tex(el.querySelector('.lab2'),'\\text{CDF } F_X(x)=\\Pr(X\\le x)');
    const pr=d.cdf(hi,P)-d.cdf(lo,P);
    tex(el.querySelector('.out'),`\\Pr(${lo.toFixed(1)}\\lt X\\le ${hi.toFixed(1)})=F_X(${hi.toFixed(1)})-F_X(${lo.toFixed(1)})\\approx ${pr.toFixed(4)},\\qquad ${d.mt}=${d.mean(P).toFixed(3)},\\ ${d.vr(P).toFixed(3)}`,true);}
  fam.onchange=pars;pars();if(window.SQ)SQ.math(el.querySelector('p'));window.addEventListener('resize',draw);
}
function clt(el){
  el.innerHTML=`<h3>Central Limit Theorem simulator</h3><p class="small muted">Each run draws \\(n\\) i.i.d. values, takes their average \\(\\overline{X}\\), and repeats 4000 times. The bars are the histogram of those averages. The curve is the CLT prediction \\(\\text{Normal}\\big(\\mu,\\tfrac{\\sigma^2}{n}\\big)\\).</p>
  <div class="ctrl"><label>Base distribution <select class="base"><option value="u">Uniform[0,1]</option><option value="e" selected>Exponential(1) (skewed)</option><option value="b">Bernoulli(0.2)</option><option value="d">Fair die {1,...,6}</option></select></label><label><span class="nl"></span><input class="n" type="range" min="1" max="60" value="1"><b class="nv">1</b></label><button class="btn go">Resample</button></div>
  <canvas class="plot h" style="height:300px"></canvas><div class="out"></div>`;
  tex(el.querySelector('.nl'),'n');
  const B={u:{m:0.5,v:1/12,r:()=>Math.random(),lo:0,hi:1},e:{m:1,v:1,r:()=>-Math.log(1-Math.random()),lo:0,hi:4},b:{m:0.2,v:0.16,r:()=>Math.random()<0.2?1:0,lo:0,hi:1},d:{m:3.5,v:35/12,r:()=>1+Math.floor(6*Math.random()),lo:1,hi:6}};
  function run(){const b=B[el.querySelector('.base').value];const n=+el.querySelector('.n').value;el.querySelector('.nv').textContent=n;const R=4000,xs=new Float64Array(R);
    for(let i=0;i<R;i++){let s=0;for(let j=0;j<n;j++)s+=b.r();xs[i]=s/n;}
    const [ctx,W,H]=setupCanvas(el.querySelector('.h'));const sd=Math.sqrt(b.v/n);let lo=Math.min(b.lo,b.m-4*sd),hi=Math.max(b.m+4*sd,lo+0.1);if(b===B.e)hi=Math.max(b.m+4*sd,1.5);
    const bins=50,cnt=new Array(bins).fill(0),bw=(hi-lo)/bins;xs.forEach(v=>{const k=Math.floor((v-lo)/bw);if(k>=0&&k<bins)cnt[k]++;});
    const dens=cnt.map(c=>c/(R*bw));const nd=x=>Math.exp(-((x-b.m)**2)/(2*b.v/n))/Math.sqrt(2*Math.PI*b.v/n);let ym=Math.max(...dens,nd(b.m))*1.1;
    const css=getComputedStyle(document.body);const g=axes(ctx,W,H,lo,hi,ym,nd,null,css.getPropertyValue('--hi'));
    ctx.fillStyle='rgba(59,91,253,.45)';dens.forEach((d,i)=>{const x0=g.X(lo+i*bw),x1=g.X(lo+(i+1)*bw);ctx.fillRect(x0,g.Y(d),Math.max(1,x1-x0-1),g.Y(0)-g.Y(d));});
    axes; ctx.strokeStyle=css.getPropertyValue('--hi');ctx.lineWidth=2.4;ctx.beginPath();for(let i=0;i<=400;i++){const v=lo+(hi-lo)*i/400;i?ctx.lineTo(g.X(v),g.Y(nd(v))):ctx.moveTo(g.X(v),g.Y(nd(v)));}ctx.stroke();
    let m=0;xs.forEach(v=>m+=v);m/=R;let s2=0;xs.forEach(v=>s2+=(v-m)**2);s2/=R-1;
    tex(el.querySelector('.out'),`n=${n}:\\quad \\text{average of the }\\overline{X}\\text{'s}\\approx ${m.toFixed(3)}\\ (\\mu=${b.m.toFixed(3)}),\\qquad \\text{their variance}\\approx ${s2.toFixed(4)}\\ \\big(\\tfrac{\\sigma^2}{n}=${(b.v/n).toFixed(4)}\\big)`,true);}
  el.querySelector('.n').oninput=run;el.querySelector('.base').onchange=run;el.querySelector('.go').onclick=run;run();if(window.SQ)SQ.math(el.querySelector('p'));
}
function init(){document.querySelectorAll('[data-widget]').forEach(el=>{const w=el.dataset.widget;if(w==='dist')dist(el);if(w==='clt')clt(el);});}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',()=>setTimeout(init,0));else init();
})();
