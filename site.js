/* Shared by every page: words that rise in, soft reveals, menu, clock, back to top, reading list, email copy */
(()=>{const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)],D=document,calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
$$('[data-r]').forEach(h=>{let n=0;const cut=e=>[...e.childNodes].forEach(c=>{if(c.nodeType===3){const f=D.createDocumentFragment();c.textContent.split(/(\s+)/).forEach(t=>{if(!t.trim()){if(t)f.append(' ');return}const w=D.createElement('span'),i=D.createElement('i');w.className='w';i.style.setProperty('--n',n++);i.textContent=t;w.append(i);f.append(w)});c.replaceWith(f)}else if(c.nodeType===1&&!c.matches('u,em'))cut(c)});cut(h)});
const num=n=>{const s=n.textContent.trim(),o=s.match(/^([^\d]*)([\d,]+(?:\.\d+)?)(.*)$/);if(!o||calm)return;const r=parseFloat(o[2].replace(/,/g,'')),i=(o[2].split('.')[1]||'').length,c=o[2].includes(','),t0=performance.now(),l=t=>{const p=Math.min(1,(t-t0)/1300),v=r*(1-Math.pow(1-p,3));n.textContent=p<1?o[1]+(c?v.toLocaleString('en-US',{minimumFractionDigits:i,maximumFractionDigits:i}):v.toFixed(i))+o[3]:s;if(p<1)requestAnimationFrame(l)};requestAnimationFrame(l)};
const seen=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('go');seen.unobserve(e.target);if(e.target.matches('.cu,.kp b'))num(e.target)}}),{threshold:.2,rootMargin:'0px 0px -6% 0px'});
$$('[data-r],.fade,.qa,.fan,.ru,.cu,.kp b').forEach(e=>seen.observe(e));
const bar=D.createElement('div');bar.className='sprog';bar.setAttribute('aria-hidden','true');D.body.prepend(bar);
const up=D.createElement('button');up.className='totop';up.type='button';up.setAttribute('aria-label','Back to top');up.innerHTML='<svg viewBox="0 0 24 24"><path d="M12 19V5M5 12l7-7 7 7"/></svg>';up.onclick=()=>scrollTo({top:0,behavior:calm?'auto':'smooth'});D.body.append(up);
/* menu: steps aside while you scroll down, comes back when you scroll up */
const menu=$('#menu'),links=$('#links');let py=0,q=false;
const draw=()=>{q=false;const h=D.documentElement.scrollHeight-innerHeight,y=scrollY;bar.style.transform=`scaleX(${h>0?Math.min(1,y/h):0})`;up.classList.toggle('on',y>1.2*innerHeight&&y<h-360);if(menu&&Math.abs(y-py)>6){menu.classList.toggle('hid',y>py&&y>innerHeight*.4&&!links.classList.contains('open'));py=y}};
addEventListener('scroll',()=>{if(!q){q=true;requestAnimationFrame(draw)}},{passive:true});draw();
if(menu){const tog=o=>{links.classList.toggle('open',o);links.inert=!o;menu.setAttribute('aria-expanded',o)};menu.onclick=()=>tog(!links.classList.contains('open'));D.addEventListener('click',e=>{if(links.classList.contains('open')&&!menu.contains(e.target)&&(!links.contains(e.target)||e.target.closest('a')))tog(false)});D.addEventListener('keydown',e=>{if(e.key==='Escape'&&links.classList.contains('open')){tog(false);menu.focus()}})}
/* clocks */
const tf=(z,o)=>new Intl.DateTimeFormat('en-US',{timeZone:z||undefined,...o}).format(new Date),tick=()=>{$$('[data-tz]').forEach(e=>e.textContent=tf(e.dataset.tz,{hour:'numeric',minute:'2-digit'}));const d=$('#date');if(d)d.textContent=tf('Asia/Dhaka',{day:'numeric',month:'short',year:'numeric'})};tick();setInterval(tick,10000);
/* ===== motion: one loop drives everything here and sleeps when nothing moves ===== */
if(!calm){const root=D.documentElement,fine=matchMedia('(hover:hover) and (pointer:fine)').matches,jobs=new Set;let rf=0,lt=0;
const loop=t=>{const dt=Math.min(48,Math.max(1,t-lt));lt=t;jobs.forEach(j=>j(dt)===false&&jobs.delete(j));rf=jobs.size?requestAnimationFrame(loop):0},go=j=>{jobs.add(j);if(!rf){lt=performance.now();rf=requestAnimationFrame(loop)}},cl=(v,a,b)=>Math.max(a,Math.min(b,v));
/* a spring without wobble: w sets how quickly it follows */
const spring=w=>({x:0,v:0,t:0,step(dt){const e=Math.exp(-w*dt),d=this.x-this.t,c=this.v+w*d;this.x=this.t+(d+c*dt)*e;this.v=(this.v-w*c*dt)*e;if(Math.abs(this.x-this.t)<.0006&&Math.abs(this.v)<.00002){this.x=this.t;this.v=0;return false}return true}});
/* follow the pointer inside el; put(x,y) gets eased values */
const follow=(w,put)=>{const X=spring(w),Y=spring(w),j=dt=>{const a=X.step(dt),b=Y.step(dt);put(X.x,Y.x);if(!a&&!b)return false};return{X,Y,to(x,y){X.t=x;Y.t=y;go(j)},at(x,y){X.x=X.t=x;Y.x=Y.t=y;X.v=Y.v=0}}};
/* scroll speed in px per ms, also read by the homepage */
let sy=scrollY,sv=0;window.sv=0;const speed=dt=>{const y=scrollY;sv+=((y-sy)/dt-sv)*(1-Math.exp(-dt/90));sy=y;if(Math.abs(sv)<.004&&!gl)sv=0;window.sv=sv;return sv!==0};
/* mouse wheels move in steps, so glide between them; trackpads, touch and keys keep their own feel */
let gl=null,cy=0;const glide=dt=>{if(gl===null)return false;if(Math.abs(scrollY-cy)>3){gl=null;return false}const n=cy+(gl-cy)*(1-Math.exp(-dt/105));cy=Math.abs(gl-n)<.5?gl:n;scrollTo({top:cy,behavior:'instant'});if(cy===gl){gl=null;return false}cy=scrollY};
if(fine){addEventListener('wheel',e=>{if(e.defaultPrevented||!e.cancelable||e.ctrlKey||e.metaKey||e.shiftKey||e.altKey||Math.abs(e.deltaX)>=Math.abs(e.deltaY))return;
if(!(e.deltaMode===1||Math.abs(e.deltaY)>=50&&Math.abs(e.wheelDeltaY)%120===0)){gl=null;return}
for(let n=e.target;n&&n!==D.body&&n!==root;n=n.parentElement)if(n.scrollHeight>n.clientHeight+1&&/auto|scroll/.test(getComputedStyle(n).overflowY))return;
e.preventDefault();if(gl===null)cy=gl=scrollY;gl=cl(gl+e.deltaY*(e.deltaMode===1?36:1),0,root.scrollHeight-innerHeight);go(glide)},{passive:false});['pointerdown','keydown','touchstart','hashchange'].forEach(n=>addEventListener(n,()=>gl=null,{passive:true}))}
/* moving rows speed up with the scroll and ease to a stop under the pointer */
const rows=$$('.mq p,.tick p,.rw>div').map(e=>({b:e.closest('.mq,.tick,.rw'),a:e.getAnimations()[0]})).filter(r=>r.a),held=new Map;rows.forEach(r=>held.set(r.b,1));let hold={};
const pace=dt=>{let more=sv!==0;held.forEach((v,b)=>{const t=b.dataset.grab?0:fine&&b.matches('.tick,.rw')&&b.matches(':hover')?0:1;let n=v+(t-v)*(1-Math.exp(-dt/160));if(Math.abs(t-n)<.01)n=t;else more=true;held.set(b,n)});rows.forEach(r=>{const n=Math.round(held.get(r.b)*(1+Math.min(5,Math.abs(sv)*1.6))*20)/20;if(n!==r.n){r.a.playbackRate=n;r.n=n}});return more};
if(rows.length&&fine)$$('.tick,.rw').forEach(b=>['pointerenter','pointerleave'].forEach(n=>b.addEventListener(n,()=>go(pace))));
/* reviews can be dragged */
const rw=$('.rw');if(rw){const an=rows.filter(r=>r.b===rw).map(r=>r.a),W=()=>rw.firstElementChild.offsetWidth,push=px=>{const d=an[0].effect.getTiming().duration,c=((an[0].currentTime-px/W()*d)%d+d)%d;an.forEach(a=>a.currentTime=c)};let x=null,v=0,tt=0;
const slip=dt=>{if(x!==null)return false;push(v*dt);v*=Math.exp(-dt/320);return Math.abs(v)>.01};
rw.addEventListener('pointerdown',e=>{if(e.button)return;x=e.clientX;tt=e.timeStamp;v=0;rw.dataset.grab=1;rw.setPointerCapture(e.pointerId);go(pace)});rw.addEventListener('pointermove',e=>{if(x===null)return;const d=e.clientX-x,t=Math.max(1,e.timeStamp-tt);v=v*.6+d/t*.4;x=e.clientX;tt=e.timeStamp;push(d)});
const end=e=>{if(x===null)return;x=null;if(e.timeStamp-tt>90)v=0;v=cl(v,-2,2);delete rw.dataset.grab;go(slip);go(pace)};rw.addEventListener('pointerup',end);rw.addEventListener('pointercancel',end)}
/* opening section: layers move apart with the pointer and with the scroll */
const hero=$('.hero');const part=()=>{const p=cl(scrollY/innerHeight,0,1);if(p!==hold.p){hold.p=p;hero.style.setProperty('--sc',p.toFixed(4))}};
$$('.hero,.op').forEach(h=>{if(!fine)return;const f=follow(.0065,(x,y)=>{h.style.setProperty('--hx',x.toFixed(4));h.style.setProperty('--hy',y.toFixed(4))});h.addEventListener('pointermove',e=>{const r=h.getBoundingClientRect();f.to((e.clientX-r.left)/r.width-.5,cl((e.clientY-r.top)/r.height,0,1)-.5)});h.addEventListener('pointerleave',()=>f.to(0,0))});
addEventListener('scroll',()=>{if(hero)part();go(speed);if(rows.length)go(pace)},{passive:true});if(hero)part();
if(fine){
/* cards lean towards the pointer */
$$('.bx article,.tile,.pc:not(.feat),.wc').forEach(c=>{let r,on=false;const f=follow(.012,(x,y)=>{c.style.setProperty('--px',x.toFixed(4));c.style.setProperty('--py',y.toFixed(4))}),h=spring(.012),hj=dt=>{const m=h.step(dt);c.style.setProperty('--ph',h.x.toFixed(4));if(!m&&!on)c.classList.remove('tl');return m};
c.addEventListener('pointerenter',()=>{if(c.matches('.fade')&&getComputedStyle(c).opacity<1)return;on=true;r=c.getBoundingClientRect();r={x:r.left+scrollX,y:r.top+scrollY,w:r.width,h:r.height};c.classList.add('tl');h.t=1;go(hj)});
c.addEventListener('pointermove',e=>{if(on)f.to(cl((e.pageX-r.x)/r.w-.5,-.5,.5),cl((e.pageY-r.y)/r.h-.5,-.5,.5))});c.addEventListener('pointerleave',()=>{if(!on)return;on=false;h.t=0;go(hj);f.to(0,0)})});
/* buttons pull towards the pointer */
$$('.b.ar,.b.ac,.totop').forEach(b=>{let r;const f=follow(.014,(x,y)=>b.style.transform=x||y?`translate(${x.toFixed(2)}px,${y.toFixed(2)}px)`:'');b.addEventListener('pointerenter',()=>{const q=b.getBoundingClientRect();r={x:q.left-f.X.x+q.width/2,y:q.top-f.Y.x+q.height/2,w:q.width}});b.addEventListener('pointermove',e=>r&&f.to(cl((e.clientX-r.x)*.16,-14,14),cl((e.clientY-r.y)*.28,-8,8)));b.addEventListener('pointerleave',()=>f.to(0,0))});
/* a small label follows the pointer where things can be dragged */
const zones=$$('.stage,.rw');if(zones.length){let cz=null;const c=D.createElement('div');c.className='cur';c.setAttribute('aria-hidden','true');D.body.append(c);const f=follow(.018,(x,y)=>c.style.transform=`translate3d(${x.toFixed(1)}px,${y.toFixed(1)}px,0)`);
zones.forEach(z=>{const say=e=>{const g=z.matches('.stage')&&z.querySelector('figure');c.textContent=g&&!e.buttons&&Math.abs(e.clientX-innerWidth/2)<g.offsetWidth*.5?'Open':'Drag'};z.addEventListener('pointerenter',e=>{f.at(e.clientX,e.clientY);c.style.transform=`translate3d(${e.clientX}px,${e.clientY}px,0)`;say(e);cz=z;c.classList.add('on')});z.addEventListener('pointermove',e=>{f.to(e.clientX,e.clientY);say(e)});z.addEventListener('pointerdown',()=>c.classList.add('dn'));z.addEventListener('pointerup',()=>c.classList.remove('dn'));z.addEventListener('pointerleave',()=>c.classList.remove('on','dn'))});addEventListener('scroll',()=>{if(cz&&!cz.matches(':hover')){cz=null;c.classList.remove('on')}},{passive:true})}
}
window.follow=follow}
/* footer: tiles and the big name light up around the pointer; the line shows how far the day is in Dhaka */
const fg=$('.ft-grid'),fw=$('.ft-word'),fd=$('.ft-day');if(fg&&fw){const day=()=>{const[h,m]=new Intl.DateTimeFormat('en-GB',{timeZone:'Asia/Dhaka',hour:'2-digit',minute:'2-digit',hourCycle:'h23'}).format(new Date).split(':');fd.style.setProperty('--t',((+h*60+ +m)/1440).toFixed(4))};day();setInterval(day,30000);
const at=(e,el,x,y,u)=>{const r=el.getBoundingClientRect();el.style.setProperty(x,u?(e.clientX-r.left)/r.width*100+'%':e.clientX-r.left+'px');el.style.setProperty(y,u?(e.clientY-r.top)/r.height*100+'%':e.clientY-r.top+'px')},tiles=[...fg.children];
if(matchMedia('(hover:hover)').matches){fg.addEventListener('pointermove',e=>{fg.classList.add('pt');tiles.forEach(t=>at(e,t,'--mx','--my'))});fg.addEventListener('pointerleave',()=>fg.classList.remove('pt'));if(window.follow){let on=false;const f=follow(.009,(x,y)=>{fw.style.setProperty('--wx',x.toFixed(2)+'%');fw.style.setProperty('--wy',y.toFixed(2)+'%')}),pos=e=>{const r=fw.getBoundingClientRect();return[(e.clientX-r.left)/r.width*100,(e.clientY-r.top)/r.height*100]};fw.addEventListener('pointermove',e=>{const p=pos(e);if(!on){on=true;f.at(parseFloat(getComputedStyle(fw).getPropertyValue('--wx'))||p[0],50);fw.classList.add('pt')}f.to(...p)})}}
new IntersectionObserver(es=>es.forEach(e=>fw.classList.toggle('lit',e.isIntersecting))).observe(fw)}
/* long reads: mark where you are */
const toc=$$('.toc a');if(toc.length){const by={};toc.forEach(a=>by[decodeURIComponent(a.hash.slice(1))]=a);const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){toc.forEach(a=>a.classList.remove('on'));by[e.target.id].classList.add('on')}}),{rootMargin:'-12% 0px -72% 0px'});Object.keys(by).forEach(i=>{const h=D.getElementById(i);h&&io.observe(h)})}
/* email links also copy the address, for people without a mail app */
let toast=$('#toast'),tt;if(!toast){toast=D.createElement('div');toast.id='toast';toast.setAttribute('role','status');D.body.append(toast)}
const show=m=>{toast.textContent=m;toast.classList.add('on');clearTimeout(tt);tt=setTimeout(()=>toast.classList.remove('on'),3500)},copy=a=>{const no=()=>show('Email me at '+a);try{navigator.clipboard.writeText(a).then(()=>show('Email address copied: '+a),no)}catch(_){no()}};
$$('a[href^="mailto:"]').forEach(a=>a.addEventListener('click',()=>copy(a.getAttribute('href').slice(7).split('?')[0])));$$('.em').forEach(b=>b.addEventListener('click',()=>copy('hello@rashedrahman.com')));
})();
