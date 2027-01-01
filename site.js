/* Shared by every page: menu, your lead card, clock, soft reveals, reading list, email copy */
(()=>{const D=document,$=s=>D.querySelector(s),$$=s=>[...D.querySelectorAll(s)],calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
const seen=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('go','in');seen.unobserve(e.target)}}),{threshold:.12,rootMargin:'0px 0px -6% 0px'});$$('.fade,.viz').forEach(e=>seen.observe(e));
/* header: steps aside while you scroll down, comes back when you scroll up */
const top=$('.top'),menu=$('#menu'),links=$('#links'),small=matchMedia('(max-width:960px)');let py=0,q=false;
const draw=()=>{q=false;const y=scrollY;top.classList.toggle('solid',y>40);if(Math.abs(y-py)>6){top.classList.toggle('hid',y>py&&y>innerHeight*.5&&!links.classList.contains('open'));py=y}};
addEventListener('scroll',()=>{if(!q){q=true;requestAnimationFrame(draw)}},{passive:true});draw();
const tog=o=>{links.classList.toggle('open',o);links.inert=small.matches&&!o;menu.setAttribute('aria-expanded',o);menu.textContent=o?'Close':'Menu';D.documentElement.classList.toggle('lock',o)};tog(false);small.addEventListener('change',()=>tog(false));
menu.onclick=()=>tog(!links.classList.contains('open'));links.addEventListener('click',e=>{if(e.target.closest('a'))tog(false)});D.addEventListener('keydown',e=>{if(e.key==='Escape'&&links.classList.contains('open')){tog(false);menu.focus()}});
/* clocks */
const tf=(z,o)=>new Intl.DateTimeFormat('en-US',{timeZone:z||undefined,...o}).format(new Date),now=()=>tf('',{hour:'numeric',minute:'2-digit'}),tick=()=>$$('[data-tz]').forEach(e=>e.textContent=tf(e.dataset.tz,{hour:'numeric',minute:'2-digit'}));tick();setInterval(tick,10000);
/* your own lead card: a log of this visit that stays in this tab */
const me=$('#me');if(me){let log=[];try{log=JSON.parse(sessionStorage.getItem('lead471')||'[]')}catch(_){}
const stg=me.querySelector('.ms'),ol=me.querySelector('ol'),bt=me.querySelector('button');
const paint=()=>{ol.textContent='';log.slice(-7).forEach(([t,x])=>{const l=D.createElement('li'),b=D.createElement('time');b.textContent=t;l.append(b,x);ol.append(l)})};
const add=x=>{if(log.some(l=>l[1]===x))return;log.push([now(),x]);log=log.slice(-20);try{sessionStorage.setItem('lead471',JSON.stringify(log))}catch(_){}paint()};
const set=s=>{if(stg.textContent===s)return;stg.textContent=s;me.classList.remove('bump');void me.offsetWidth;me.classList.add('bump')};
window.lead={add,set};add(me.dataset.open);set(me.dataset.stage);
bt.onclick=()=>{const o=me.classList.toggle('open');bt.setAttribute('aria-expanded',o)};
D.addEventListener('keydown',e=>{if(e.key==='Escape'&&me.classList.contains('open')){bt.click();bt.focus()}});
const ss=$$('[data-stage][data-log]').filter(e=>e!==me);if(ss.length){const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){set(e.target.dataset.stage);add(e.target.dataset.log)}}),{rootMargin:'-45% 0px -50% 0px'});ss.forEach(s=>io.observe(s))}
const aw=new Set;new IntersectionObserver(es=>{es.forEach(e=>e.isIntersecting?aw.add(e.target):aw.delete(e.target));me.classList.toggle('away',aw.size>0)},{rootMargin:'0px 0px -12% 0px'}).observe($('.ff'));const fm=$('#form');if(fm&&small.matches)new IntersectionObserver(es=>me.classList.toggle('away',es[0].isIntersecting)).observe(fm)}
/* long reads: mark where you are */
const toc=$$('.toc a');if(toc.length){const by={};toc.forEach(a=>by[decodeURIComponent(a.hash.slice(1))]=a);const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){toc.forEach(a=>a.classList.remove('on'));by[e.target.id].classList.add('on')}}),{rootMargin:'-12% 0px -72% 0px'});Object.keys(by).forEach(i=>{const h=D.getElementById(i);h&&io.observe(h)})}
/* links to one project or section open its details */
const open=()=>{const t=location.hash.length>1&&D.getElementById(decodeURIComponent(location.hash.slice(1)));if(t){const d=t.matches('details')?t:t.closest('details');if(d){d.open=true;t.scrollIntoView()}}};addEventListener('hashchange',open);open();
/* email links also copy the address, for people without a mail app */
let toast=$('#toast'),tt;if(!toast){toast=D.createElement('div');toast.id='toast';toast.setAttribute('role','status');D.body.append(toast)}
const show=m=>{toast.textContent=m;toast.classList.add('on');clearTimeout(tt);tt=setTimeout(()=>toast.classList.remove('on'),3500)},copy=a=>{const no=()=>show('Email me at '+a);try{navigator.clipboard.writeText(a).then(()=>show('Email address copied: '+a),no)}catch(_){no()}};
$$('a[href^="mailto:"]').forEach(a=>a.addEventListener('click',()=>copy(a.getAttribute('href').slice(7).split('?')[0])));$$('.em').forEach(b=>b.addEventListener('click',()=>copy('hello@rashedrahman.com')));
})();
/* ===== the dots: 470 real leads and you. One canvas sits behind the text on every page.
   Each [data-f] box names a shape; the dots fly to the box nearest the middle of the screen. ===== */
(()=>{const D=document,$$=(s,r=D)=>[...r.querySelectorAll(s)],calm=matchMedia('(prefers-reduced-motion:reduce)').matches,wide=matchMedia('(min-width:961px)');
const boxes=$$('.st[data-f]');if(!boxes.length)return;
const N=470,M=N+1,G=Math.PI*(3-Math.sqrt(5)),F32=n=>new Float32Array(n),cv=D.createElement('canvas'),cx=cv.getContext('2d');cv.className='dotc';cv.setAttribute('aria-hidden','true');D.body.append(cv);
const X=F32(M),Y=F32(M),VX=F32(M),VY=F32(M),R=F32(M),A=F32(M),S=F32(M),K=F32(M),PH=F32(M),sd=F32(M),s2=F32(M);
let q=7;const rnd=()=>(q=(q*16807)%2147483647)/2147483647;for(let i=0;i<M;i++){sd[i]=rnd();s2[i]=rnd();K[i]=34+46*rnd()}K[N]=46;
const ease=t=>t<=0?0:t>=1?1:t*t*(3-2*t);
/* helpers that lay out counted dots */
const disc=(n,x,y,rad)=>{const o=[];for(let i=0;i<n;i++){const r=rad*Math.sqrt((i+.5)/n),a=i*G;o.push([x+r*Math.cos(a),y+r*Math.sin(a)])}return o};
const stack=(n,x,base,cols,p)=>{const o=[];for(let i=0;i<n;i++)o.push([x+(i%cols+.5)*p,base-(Math.floor(i/cols)+.5)*p]);return o};
const fill=(w,h,n)=>{let p=Math.sqrt(w*h/n),c,r;do{c=Math.floor(w/p);r=Math.ceil(n/c);if(r*p<=h)break;p*=.985}while(p>2);return{p,c,r}};
/* any drawing turned into exactly 470 dots */
const shape=(W,H,draw)=>{const c=D.createElement('canvas');c.width=W;c.height=H;const g=c.getContext('2d',{willReadFrequently:true});g.fillStyle='#000';draw(g,W,H);const d=g.getImageData(0,0,W,H).data;let lo=2,hi=60,best;for(let k=0;k<22;k++){const p=(lo+hi)/2,o=[];let row=0;for(let y=p/2;y<H;y+=p*.866,row++)for(let x=(row%2?p:p/2);x<W;x+=p)if(d[((y|0)*W+(x|0))*4+3]>128)o.push([x,y]);if(o.length>=N){lo=p;best={o,p}}else hi=p}/* spare dots come off the outline, never from inside, so the drawing has no holes */
const o=best.o,near=([x,y])=>{let n=0;for(let k=1;k<4;k++)for(let a=0;a<12;a++){const u=x+Math.cos(a*.5236)*best.p*.45*k|0,v=y+Math.sin(a*.5236)*best.p*.45*k|0;if(u>=0&&v>=0&&u<W&&v<H&&d[(v*W+u)*4+3]>128)n++}return n};if(o.length>N){const w=o.map((z,i)=>[near(z),i]).sort((a,b)=>a[0]-b[0]).slice(0,o.length-N).map(z=>z[1]);best.o=o.filter((z,i)=>!w.includes(i))}return{o:best.o,p:best.p,W,H}};
const fit=(s,w,h)=>{const k=Math.min(w/s.W,h/s.H),dx=(w-s.W*k)/2,dy=(h-s.H*k)/2;return{o:s.o.map(([x,y])=>[x*k+dx,y*k+dy]),p:s.p*k}};
const LOGO='M204.7 357V356a12 12 0 0 1 12-12H314.900a26.100 26.100 0 0 1 26.100 26.100v8a26.100 26.100 0 0 1-26.100 26.100H308L264.800 361.400c-6.500-6.500-17.500-1.800-17.500 7.300l.1 18.800c0 6.200-7.400 9.300-11.900 4.900L208.200 365.400a12 12 0 0 1-3.500-8.400ZM327.900 456H303a8.500 8.500 0 0 1-5.900-2.400L264.700 421.500c-6.300-6.300-17.100-1.800-17.100 7.100v20.900a6.600 6.600 0 0 1-6.600 6.500H211a6.300 6.300 0 0 1-6.300-6.300v-.9a5.300 5.300 0 0 1 1.600-3.700L238.700 412.900a29.600 29.600 0 0 1 20.900-8.700H308L338 434.100a10.400 10.400 0 0 1 3 7.400v1.400A13.100 13.100 0 0 1 327.900 456Z';
const SH={logo:[410,338,g=>{g.setTransform(3,0,0,3,-204.7*3+1,-344*3+1);g.fill(new Path2D(LOGO))}],
tick:[400,320,(g)=>{g.lineWidth=74;g.lineCap=g.lineJoin='round';g.beginPath();g.moveTo(52,170);g.lineTo(150,262);g.lineTo(348,56);g.stroke()}],
lost:[620,270,(g,W,H)=>{g.font='700 300px "Funnel Display",sans-serif';g.textAlign='center';g.textBaseline='alphabetic';g.fillText('404',W/2,H-28)}],
lock:[320,400,g=>{g.lineWidth=42;g.beginPath();g.arc(160,130,82,Math.PI,0);g.moveTo(78,128);g.lineTo(78,190);g.moveTo(242,128);g.lineTo(242,190);g.stroke();g.beginPath();g.roundRect(22,178,276,206,36);g.fill();g.globalCompositeOperation='destination-out';g.beginPath();g.arc(160,262,28,0,7);g.roundRect(148,270,24,62,10);g.fill()}],
shop:[520,400,g=>{g.beginPath();g.arc(170,150,140,0,7);g.fill();g.globalCompositeOperation='destination-out';g.lineWidth=13;g.beginPath();g.ellipse(170,150,58,140,0,0,7);g.moveTo(30,150);g.lineTo(310,150);g.stroke();g.beginPath();g.roundRect(196,184,324,216,30);g.fill();g.globalCompositeOperation='source-over';g.beginPath();g.roundRect(214,202,296,188,26);g.fill();g.globalCompositeOperation='destination-out';g.fillRect(214,242,296,34);g.fillRect(244,330,90,18)}]};
const sc={},shp=k=>sc[k]||(sc[k]=shape(...SH[k]));
/* f(box) -> {at(i,t) writes T, lab:[[x,y,text,big]], cap, live} ; T = x y radius alpha solid phase */
const T=F32(6),put=(x,y,r,a=1,s=1,p=0)=>{T[0]=x;T[1]=y;T[2]=r;T[3]=a;T[4]=s;T[5]=p},gone=(i,w,h)=>{const a=sd[i]*6.283;put(w/2+Math.cos(a)*w*.3,h/2+Math.sin(a)*h*.3,0,0)};
const list=(o,r,w,h,on,you)=>({at(i){if(i===N)return put(you?you[0]:w*.03,you?you[1]:h*.04,8);i<o.length?put(o[i][0],o[i][1],r,1,on?on(i):1):gone(i,w,h)}});
let mark=null,sim=0,into=0;
const FM={
sun(w,h,b){const R0=w*.262,R1=w*.5,st=D.getElementById('stop');return{live:1,at(i,t){if(i===N){let x=w*.05,y=h*.3,r=11;if(st){const a=st.getBoundingClientRect(),c=b.getBoundingClientRect();x=a.left+a.width/2-c.left;y=a.top+a.height/2-c.top;r=a.width/2}return put(x,y,r)}const f=(i+.5)/N,r=Math.sqrt(R0*R0+(R1*R1-R0*R0)*f),a=i*G+t*.035,v=.5+.5*Math.sin(r*.034-t*1.15);put(w/2+r*Math.cos(a),h/2+r*Math.sin(a),w*(.0035+.0062*v)*(.75+.5*f),.55+.45*v)}}},
fall(w,h){const r=Math.max(3,w*.0085);return{live:1,at(i,t){if(i===N)return put(w*.5,h*.13,11);const p=(sd[i]+t*(.035+.03*s2[i]))%1,x=((i*.61803)%1)*w;put(x+Math.sin(t*.5+i)*7*p,h*.02+h*.96*p*p,r,1-ease((p-.72)/.28),1-ease((p-.3)/.25),p)}}},
board(w,h){const g=w*.03,cw=(w-g*3)/4,n=[150,128,104,88],p=Math.max(5,Math.min(cw/9,(h-74)/17)),c=Math.floor(cw/p),o=[];n.forEach((k,j)=>{for(let i=0;i<k;i++)o.push([j*(cw+g)+(i%c+.5)*p,66+(Math.floor(i/c)+.5)*p])});return{live:1,at(i,t){if(i===N)return put(Math.max(0,sim)*(cw+g)+12,sim<0?h-16:46,9,1,sim<0?0:1);put(o[i][0],o[i][1],p*.33,.55+.3*Math.sin(t*1.4+i*.6))}}},
stream(w,h){return{live:1,at(i,t){const you=i===N,p=you?(t*.03+.35)%1:(sd[i]+t*.03)%1,e=ease(p/.62),k=i%3-1,y0=(you?.5:s2[i])*h,y1=h*.5+(you?0:k*h*.075);const e2=Math.min(ease(p/.05),ease((1-p)/.05));put(p*w,y0+(y1-y0)*e,(you?10:w*.0078*(.75+.5*e)),e2*(you?1:.45+.55*e),1,p)}}},
growth(w,h){const H=h*.74,f=fill(w*.6,H,N),b=h*.9,o=[...stack(16,w*.06,b,4,f.p),...stack(454,w*.38,b,f.c,f.p)];return{...list(o,f.p*.36,w,h),lab:[[.06,.95,'Under 500'],[.38,.95,'14.6K now']],cap:'1 dot = about 31 Facebook followers'}},
flows(w,h){const f=fill(w*.84,h*.72,134),o=stack(134,w*.08,h*.9,f.c,f.p);return{...list(o,f.p*.36,w,h,i=>i<26?1:0),cap:'1 dot = 1 workflow. The 26 solid ones are live.'}},
spa(w,h){const a=Math.min(w*.3,h*.36);return{...list([...disc(322,w*.36,h*.47,a),...disc(148,w*.8,h*.58,a*.678)],a*.041,w,h),lab:[[.36,.95,'Facebook 20.7K',1],[.8,.95,'Instagram 9.5K',1]],cap:'1 dot = about 64 followers'}},
views(w,h){const a=Math.min(w*.29,h*.37);return{...list([...disc(127,w*.2,h*.6,a*.621),...disc(329,w*.66,h*.46,a)],a*.042,w,h),lab:[[.2,.95,'Before: ≈57K',1],[.66,.95,'2026: 148K',1]],cap:'1 dot = 450 Instagram views'}},
five(w,h){const k=Math.min(w,h)*.0212,P=[[137,.28,.33,'Google form 137'],[99,.74,.29,'Window tint 99'],[25,.17,.77,'Paint film 25'],[20,.5,.8,'Nano ceramic 20'],[13,.82,.77,'Website 13']],o=[];P.forEach(([n,x,y])=>o.push(...disc(n,x*w,y*h,k*Math.sqrt(n))));return{...list(o,k*.36,w,h),lab:P.map(([n,x,y,t])=>[x,(y*h+k*Math.sqrt(n)+18)/h,t,1]),cap:'1 dot = 1 workflow enrollment, 294 in total'}},
opens(w,h){const f=fill(w*.88,h*.78,N),o=stack(N,w*.06,h*.9,f.c,f.p);return{...list(o,f.p*.35,w,h,i=>i<147?1:0),cap:'Solid: the 31.3% who opened the email'}},
each(w,h){const m=Math.min(w,h),R0=m*.2,R1=m*.45;return{live:1,at(i,t){if(i===N)return put(w*.03,h*.04,8);const f=(i+.5)/N,r=Math.sqrt(R0*R0+(R1*R1-R0*R0)*f),a=i*G-t*.03;put(w/2+r*Math.cos(a),h*.48+r*Math.sin(a),m*.0098,1)},lab:[[.5,.48,'470 leads',2]],cap:'1 dot = 1 dentist lead. All 470 are here.'}},
sites(w,h){const o=[],X=[.5,.64,.78,.92],L=['Dentallab.com','iScan32.com','theunderground<br>customs.com','3dwebmasters.com','clawthex.com'];for(let r=0;r<5;r++)for(let c=0;c<4;c++)o.push([X[c]*w,h*(.24+r*.145)]);return{...list(o,Math.min(w*.045,h*.045),w,h),lab:[...['GTM','GA4','GSC','Bing'].map((t,i)=>[X[i],.12,t,1]),...L.map((t,i)=>[.03,.24+i*.145,t,3])],cap:'1 dot = 1 tracking tool set up'}},
bell(w,h){const n=[2,2,3,4,5,7,8,10,12,14,17,19,21,23,24,25,26,26,26,25,24,23,21,19,17,14,12,10,8,7,5,4,3,2,2],H=26,q=Math.min(w/35,h/H),p=Math.min(h/H,q*1.18),x0=(w-35*q)/2,o=[];n.forEach((k,j)=>{for(let i=0;i<k;i++)o.push([x0+(j+.5)*q,h-(i+.5)*p])});return list(o,Math.min(p,q)*.4,w,h,null,[x0+31.5*q,h-(n[31]+1.4)*p])},
text(w,h){const p=Math.min(w/48,h/32),L=[[0,30],[1,30],[2,22],[3,22],[6,48],[8,46],[10,47],[12,29],[15,48],[17,45],[19,47],[21,18],[24,38]],o=[];L.forEach(([y,n])=>{for(let i=0;i<n;i++)o.push([(i+.5)*p,(y*1.16+1.2)*p])});return list(o,p*.4,w,h,null,[39.6*p+6,29.05*p])},
slot(w,h,b){const f=fill(w*.94,h*.94,M),o=stack(M,(w-f.c*f.p)/2,h/2+f.r*f.p/2,f.c,f.p),H=Math.floor(f.r/2)*f.c+Math.floor(f.c*.5),z=o.splice(H,1)[0];b.style.setProperty('--sx',z[0]+'px');b.style.setProperty('--sy',z[1]+'px');b.style.setProperty('--sr',f.p*.5+'px');const at=list(o,f.p*.34,w,h).at;return{at(i,t){if(i<N)return at(i);const k=b.dataset.go?1:ease(into),x0=w*.5,y0=-h*.07;put(x0+(z[0]-x0)*k,y0+(z[1]-y0)*k,Math.max(9,f.p*.42))}}}};
['logo','tick','lost','lock','shop'].forEach(k=>FM[k]=(w,h)=>{const s=fit(shp(k),w,h),you={logo:[w*.97,h*.05],tick:[w*.5,h*1.02],lost:[w*.94,h*1.06],lock:[w*.9,h*.1],shop:[w*.82,h*.18]}[k];return list(s.o,s.p*.38,w,h,null,you)});
/* ---- with a mouse, the orange dot is the cursor. It leaves the hand only when it has a part to play:
   running through the example workflow, or taking its place once the form is being filled in. ---- */
let simT=-1e9,hot=false,held=false,cu=null,bl=0,b0=0,sx=0,sy=0;
const root=D.documentElement,part=()=>cur&&(cur.f==='board'?performance.now()-simT<2600:cur.f==='slot'?into>0||!!cur.b.dataset.go:false);
const place=()=>{bl=0;let x=mx,y=my;const k=calm?1:ease((performance.now()-b0)/380);if(k<1){x=sx+(mx-sx)*k;y=sy+(my-sy)*k;bl=requestAnimationFrame(place)}cu.style.transform=`translate(${x}px,${y}px)`;cu.classList.toggle('l',mx>W-76)};
function sync(){const on=hot&&!part();if(on===held){if(on&&!bl)place();return}held=on;if(!cu){cu=D.createElement('div');cu.id='you';cu.setAttribute('aria-hidden','true');cu.innerHTML='<i></i><b>You</b>';D.body.append(cu)}
if(cur)bx=host(cur).getBoundingClientRect();if(on){sx=X[N]+bx.left;sy=Y[N]+bx.top;if(!cur||sy<-40||sy>H+40||sx<-40||sx>W+40){sx=mx;sy=my}b0=performance.now();if(!bl)place()}else{X[N]=mx-bx.left;Y[N]=my-bx.top;VX[N]=VY[N]=0;wake()}root.classList.toggle('youc',on)}
/* ---- which box is in charge ---- */
const pin=D.querySelector('.pin'),st=boxes.filter(b=>b!==pin).map(b=>({b,step:b.closest('.pstep'),f:b.dataset.f,dark:b.closest('.dk')}));
const host=s=>s.step&&pin&&wide.matches?pin:s.b;
let cur=null,fm=null,W=0,H=0,dpr=1,bx={left:0,top:0,width:1,height:1},t0=0,raf=0,last=0,mx=-999,my=-999,boot=true;
const COL={l:['#35854A','#35854A'],d:['#93D38B','#93D38B']},YOU='#E5670A';
function size(){dpr=Math.min(2,devicePixelRatio||1);W=innerWidth;H=D.documentElement.clientHeight&&innerHeight;cv.width=W*dpr;cv.height=H*dpr;cv.style.width=W+'px';cv.style.height=H+'px'}
function label(s,h){let o=h.querySelector(':scope>.labs');if(!o){o=D.createElement('div');o.className='labs';o.setAttribute('aria-hidden','true');h.append(o)}o.innerHTML=(fm.lab||[]).map(([x,y,t,k])=>`<span class="l${k||0}" style="left:${x*100}%;top:${y*100}%">${t}</span>`).join('')+(fm.cap?`<p>${fm.cap}</p>`:'')}
function build(s){const h=host(s);bx=h.getBoundingClientRect();fm=FM[s.f](bx.width,bx.height,h);if(s.step)label(s,h);fm.w=bx.width;fm.h=bx.height}
function pick(){let b=null,bd=1e9;const c=H*.5;for(const s of st){const r=(s.step&&wide.matches?s.step:s.b).getBoundingClientRect();if(!r.height)continue;const d=r.top>c?r.top-c:r.bottom<c?c-r.bottom:0;if(d<bd){bd=d;b=s}}
if(b&&b!==cur){const o=bx;cur=b;build(b);if(boot){boot=false;for(let i=0;i<M;i++){fm.at(i,0);const a=sd[i]*6.283;X[i]=i===N?T[0]:T[0]+Math.cos(a)*W*.25;Y[i]=i===N?T[1]:T[1]+Math.sin(a)*W*.25;R[i]=0;PH[i]=T[5]}}else{const dx=o.left-bx.left,ot=Math.max(-H*.55,Math.min(H*.9,o.top)),dy=ot-bx.top;for(let i=0;i<M;i++){X[i]+=dx;Y[i]+=dy;VX[i]+=(s2[i]-.5)*700;VY[i]+=(sd[i]-.5)*500;PH[i]=-1}}window.onstage&&onstage(b.f);if(cu)sync()}}
function frame(t){raf=0;if(hot)sync();const dt=Math.min(.034,(t-last)/1000||.016);last=t;t0+=dt;const h=host(cur);bx=h.getBoundingClientRect();if(Math.abs(bx.width-fm.w)>1||Math.abs(bx.height-fm.h)>1)build(cur);
const vis=bx.bottom>-60&&bx.top<H*(cur.f==='sun'?2:1)+60;cx.setTransform(dpr,0,0,dpr,0,0);cx.clearRect(0,0,W,H);
const col=cur.dark?COL.d[0]:COL.l[0],px=mx-bx.left,py=my-bx.top;cx.fillStyle=cx.strokeStyle=col;
for(let i=0;i<M;i++){fm.at(i,t0);if(calm){X[i]=T[0];Y[i]=T[1];R[i]=T[2];A[i]=T[3];S[i]=T[4]}else{
if(T[5]<PH[i]-.5){X[i]=T[0];Y[i]=T[1];VX[i]=VY[i]=0;A[i]=0}PH[i]=T[5];
let k=K[i],c=1.72*Math.sqrt(k),ax=(T[0]-X[i])*k-VX[i]*c,ay=(T[1]-Y[i])*k-VY[i]*c;
if(i<N){const dx=X[i]-px,dy=Y[i]-py,d2=dx*dx+dy*dy;if(d2<11000&&d2>1){const d=Math.sqrt(d2),f=(1-d/105)*5200;ax+=dx/d*f;ay+=dy/d*f}}
VX[i]+=ax*dt;VY[i]+=ay*dt;X[i]+=VX[i]*dt;Y[i]+=VY[i]*dt;const e=1-Math.exp(-dt*6);R[i]+=(T[2]-R[i])*e;A[i]+=(T[3]-A[i])*e;S[i]+=(T[4]-S[i])*e}
if(i===N&&held){X[i]=px;Y[i]=py;VX[i]=VY[i]=0;continue}if(!vis)continue;const x=X[i]+bx.left,y=Y[i]+bx.top,r=R[i];if(r<.2||A[i]<.02||y<-30||y>H+30||x<-30||x>W+30)continue;
if(i<N){cx.globalAlpha=A[i];if(S[i]>.5){cx.beginPath();cx.arc(x,y,r,0,6.2832);cx.fill()}else{cx.lineWidth=1.3;cx.beginPath();cx.arc(x,y,Math.max(.5,r-.65),0,6.2832);cx.stroke()}}
else{const u=calm?0:(t0*.55)%1;cx.globalAlpha=(1-u)*.5;cx.strokeStyle=cx.fillStyle=YOU;cx.lineWidth=2;cx.beginPath();cx.arc(x,y,r+u*16,0,6.2832);cx.stroke();cx.globalAlpha=1;cx.beginPath();cx.arc(x,y,r,0,6.2832);S[i]>.5?cx.fill():cx.stroke();if(!(cur.f==='slot'&&into>.5)){cx.font='600 15px "Funnel Sans",sans-serif';cx.fillStyle=cur.dark?'#FFC79A':'#9A3F00';const left=x+r+44>W;cx.textAlign=left?'right':'left';cx.textBaseline='middle';left?cx.fillText('You',Math.min(W-6,x+r+4),y-r-13):cx.fillText('You',x+r+8,y+1)}}}
cx.globalAlpha=1;if(vis&&!D.hidden&&!calm){raf=requestAnimationFrame(frame)}}
const wake=()=>{if(!raf&&cur){last=performance.now();raf=requestAnimationFrame(frame)}};
const upd=()=>{pick();wake()};
function init(){size();addEventListener('scroll',upd,{passive:true});let rz;addEventListener('resize',()=>{const w=W;size();if(cur)build(cur);upd()});wide.addEventListener('change',()=>{cur=null;upd()});D.addEventListener('visibilitychange',wake);if(matchMedia('(hover:hover)').matches){const off=()=>{if(!hot)return;hot=false;sync();mx=my=-999};addEventListener('pointermove',e=>{if(e.pointerType==='touch')return off();mx=e.clientX;my=e.clientY;hot=true;sync();wake()},{passive:true});root.addEventListener('pointerleave',off);addEventListener('blur',off);
addEventListener('pointerover',e=>{if(!cu||!e.target.closest)return;const a=e.target.closest('input,textarea,a,button,label,summary'),f=a&&a.matches('textarea,input:not([type=radio],[type=checkbox])');cu.classList.toggle('on',!!a&&!f);cu.classList.toggle('tx',!!f)},{passive:true});
['pointerdown','pointerup','pointercancel'].forEach((n,i)=>addEventListener(n,()=>cu&&cu.classList.toggle('dn',!i),{passive:true}))}upd()}
window.dots={sim(c){sim=c;simT=performance.now();wake()},into(v){into=v;if(hot)sync();wake()}};
(D.fonts&&D.fonts.ready||Promise.resolve()).then(()=>requestAnimationFrame(init))})();
/* measurement: which contact route people choose. Nothing personal is sent. The footer icons, service links, affiliate links and the form report themselves. */
document.addEventListener('click',e=>{const a=e.target.closest('a,.em');if(!a||a.closest('.ft-soc,.ft-ai')||a.dataset.svc||a.dataset.aff)return;const h=a.getAttribute('href')||'',p=o=>(window.dataLayer=window.dataLayer||[]).push({...o,page_path:location.pathname}),t=a.textContent.trim().slice(0,60);
if(a.classList.contains('em'))p({event:'contact_click',contact_method:'email_copy'});else if(h.startsWith('mailto:'))p({event:'contact_click',contact_method:'email'});else if(h.includes('//wa.me/'))p({event:'contact_click',contact_method:'whatsapp'});else if(/Resume\.pdf/.test(h))p({event:'resume_download'});else if(h.endsWith('#contact'))p({event:'cta_click',cta_text:t});else if(a.relList&&a.relList.contains('me'))p({event:'social_click',social_network:t})});
