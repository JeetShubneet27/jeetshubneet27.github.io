{
/* mobile menu */
const mb=document.getElementById("menu"),nav=document.getElementById("nav");
if(mb&&nav)mb.addEventListener("click",()=>{const o=nav.classList.toggle("open");mb.setAttribute("aria-expanded",o)});

/* publication filters */
const F=document.getElementById("filters"),Q=document.getElementById("q"),L=document.getElementById("publist"),E=document.getElementById("empty");
if(F&&L){
  let cur="All",q="";
  const apply=()=>{let n=0;for(const li of L.querySelectorAll("li[data-tags]")){const ok=(cur==="All"||li.dataset.tags.split("|").includes(cur))&&li.textContent.toLowerCase().includes(q);li.hidden=!ok;if(ok)n++}for(const s of L.querySelectorAll(".yr"))s.hidden=!s.querySelector("li:not([hidden])");E.hidden=n>0};
  F.addEventListener("click",ev=>{const b=ev.target.closest("button");if(!b)return;cur=b.dataset.t;for(const x of F.children)x.setAttribute("aria-pressed",x===b);apply()});
  Q.addEventListener("input",()=>{q=Q.value.trim().toLowerCase();apply()});
}

/* copy email */
const cp=document.getElementById("copy");
if(cp)cp.addEventListener("click",async()=>{try{await navigator.clipboard.writeText("jeetshubneet27@gmail.com");cp.textContent="Copied"}catch(err){cp.textContent="Select to copy"}setTimeout(()=>cp.textContent="Copy",2200)});

/* home: an image cut into patch tokens; tokens near the cursor merge 2x2 */
const cv=document.getElementById("tok");
if(cv){
  const cx=cv.getContext("2d"),still=matchMedia("(prefers-reduced-motion: reduce)").matches;
  let W=0,H=0,S=20,C=0,R=0,cells=[],mx=-1e4,my=-1e4,last=0,t0=performance.now(),running=false;
  const mix=(a,b,t)=>a.map((v,i)=>v+(b[i]-v)*t);
  const sky1=[226,233,244],sky2=[196,210,232],sun=[238,196,118],h1=[120,145,190],h2=[72,98,148],h3=[170,188,218];
  /* the "image": sky gradient, a sun, three layers of hills */
  const colourAt=(u,v)=>{
    let c=mix(sky1,sky2,v);
    const d=Math.hypot(u-.68,v-.34);if(d<.13)c=sun;else if(d<.2)c=mix(sun,c,(d-.13)/.07);
    if(v>.62+.07*Math.sin(u*7+1))c=h3;
    if(v>.70+.06*Math.sin(u*5.3+2.4))c=h1;
    if(v>.80+.05*Math.sin(u*9+.5))c=h2;
    return c;
  };
  const build=()=>{
    const dpr=Math.min(devicePixelRatio||1,2);W=cv.clientWidth;H=cv.clientHeight;cv.width=W*dpr;cv.height=H*dpr;cx.setTransform(dpr,0,0,dpr,0,0);
    S=Math.max(14,Math.round(Math.min(W,H)/18));C=Math.ceil(W/S);R=Math.ceil(H/S);let seed=11;const rnd=()=>(seed=seed*16807%2147483647)/2147483647;
    cells=[];for(let j=0;j<R;j++)for(let i=0;i<C;i++){const c=colourAt((i+.5)/C,(j+.5)/R);cells.push({i,j,c,dl:(i+j)/(C+R)*.9+rnd()*.15})}
    t0=performance.now();
  };
  const rgb=(c,a)=>`rgba(${c[0]|0},${c[1]|0},${c[2]|0},${a})`;
  const draw=now=>{
    const t=still?9:(now-t0)/1000;cx.clearRect(0,0,W,H);
    let px=mx,py=my;if(!still&&now-last>2500){const k=now/1000;px=W*(.5+.33*Math.sin(k*.5));py=H*(.5+.28*Math.sin(k*.83))}
    const rad=S*3.6,done=new Set(),gap=Math.max(2,S*.12);
    if(t>1.2)for(let j=0;j<R-1;j+=2)for(let i=0;i<C-1;i+=2){const d=Math.hypot((i+1)*S-px,(j+1)*S-py);if(d>=rad)continue;done.add(j*C+i);
      const q=[cells[j*C+i],cells[j*C+i+1],cells[(j+1)*C+i],cells[(j+1)*C+i+1]],avg=[0,1,2].map(k=>q.reduce((s,x)=>s+x.c[k],0)/4);
      cx.fillStyle=rgb(avg,1);cx.beginPath();cx.roundRect(i*S+gap/2,j*S+gap/2,S*2-gap,S*2-gap,S*.3);cx.fill();
      cx.strokeStyle=`rgba(20,52,110,${.5+.5*(1-d/rad)})`;cx.lineWidth=2;cx.stroke()}
    for(const c of cells){const b=(c.j-c.j%2)*C+(c.i-c.i%2);if(done.has(b))continue;
      const p=Math.min(1,Math.max(0,(t-c.dl)/.5)),s=(S-gap)*(.4+.6*p);
      cx.fillStyle=rgb(c.c,.15+.85*p);cx.beginPath();cx.roundRect(c.i*S+(S-s)/2,c.j*S+(S-s)/2,s,s,S*.18);cx.fill()}
  };
  const loop=now=>{if(!running)return;draw(now);requestAnimationFrame(loop)};
  const io=new IntersectionObserver(es=>{const v=es[0].isIntersecting;if(v&&!running&&!still){running=true;requestAnimationFrame(loop)}else if(!v)running=false});
  cv.addEventListener("pointermove",ev=>{const r=cv.getBoundingClientRect();mx=ev.clientX-r.left;my=ev.clientY-r.top;last=performance.now()});
  cv.addEventListener("pointerleave",()=>{last=0});
  const ro=new ResizeObserver(()=>{if(Math.abs(cv.clientWidth-W)>2||Math.abs(cv.clientHeight-H)>2){build();if(still)draw(performance.now())}});
  build();if(still)draw(performance.now());io.observe(cv);ro.observe(cv);
}
}
