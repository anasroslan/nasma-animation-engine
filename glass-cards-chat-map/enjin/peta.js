// Peta gaya Google Maps dari data OpenStreetMap (jalan sebenar). kam(x,y,z,ax,ay): titik dunia (meter) duduk di (ax,ay) pada skrin, z = px semeter 
const M=null,mc=document.querySelector('#pt'),mg=mc.getContext('2d');mc.width=1080;mc.height=1920;
const jln=M.R.map(r=>({k:r.k[0],l:r.k[1]=='l',n:r.n,p:r.p,x0:Math.min(...r.p.filter((_,i)=>i%2==0)),x1:Math.max(...r.p.filter((_,i)=>i%2==0)),y0:Math.min(...r.p.filter((_,i)=>i%2)),y1:Math.max(...r.p.filter((_,i)=>i%2))}));
const LW={m:22,t:17,p:16,s:14,u:8,r:7},LV=M.L,LD=[0];for(let i=2;i<LV.length;i+=2)LD.push(LD[LD.length-1]+Math.hypot(LV[i]-LV[i-2],LV[i+1]-LV[i-1]));const LT=LD[LD.length-1];
const diLaluan=d=>{let i=1;while(i<LD.length-1&&LD[i]<d)i++;const k=Math.min(1,Math.max(0,(d-LD[i-1])/(LD[i]-LD[i-1]||1)));return[LV[2*i-2]+(LV[2*i]-LV[2*i-2])*k,LV[2*i-1]+(LV[2*i+1]-LV[2*i-1])*k,i]};
// label: satu nama satu tempat setiap jarak tertentu, pilih ruas paling lurus
const lbl=[];{const c={};for(const r of jln){if(!r.n||r.l)continue;let b=null,bl=0;for(let i=2;i<r.p.length;i+=2){const l=Math.hypot(r.p[i]-r.p[i-2],r.p[i+1]-r.p[i-1]);if(l>bl){bl=l;b=[(r.p[i]+r.p[i-2])/2,(r.p[i+1]+r.p[i-1])/2,Math.atan2(r.p[i+1]-r.p[i-1],r.p[i]-r.p[i-2])]}}const bs='mtps'.includes(r.k),g=bs?700:260;(c[r.n]=c[r.n]||[]);if(c[r.n].some(q=>Math.hypot(q[0]-b[0],q[1]-b[1])<g))continue;c[r.n].push(b);let a=b[2];if(a>Math.PI/2)a-=Math.PI;if(a<-Math.PI/2)a+=Math.PI;lbl.push({n:r.n,x:b[0],y:b[1],a,bs,l:bl})}lbl.sort((p,q)=>q.bs-p.bs||q.l-p.l);
// buang yang bertindih, dikira pada zum masing-masing
const ada=[];for(const q of lbl){const z=q.bs?.19:1.15,w=q.n.length*(q.bs?8.4:7.6)/z*.62,ok=!ada.some(o=>Math.hypot(o.x-q.x,o.y-q.y)<(o.w+w)*.62);q.ok=ok;if(ok)ada.push({x:q.x,y:q.y,w})}}
const POI={restaurant:['#e8710a','R'],cafe:['#e8710a','R'],fast_food:['#e8710a','R'],clinic:['#d93025','K'],school:['#5b7fa6','S'],place_of_worship:['#5b7fa6','M'],fuel:['#4a79c9','P'],bank:['#4a79c9','B']};
const poly=(p,S)=>{mg.beginPath();for(let i=0;i<p.length;i+=2)i?mg.lineTo(...S(p[i],p[i+1])):mg.moveTo(...S(p[i],p[i+1]))};
function lukisPeta(cx,cy,z,ax,ay,d,t,pud){
 const S=(x,y)=>[ax+(x-cx)*z,ay+(y-cy)*z],vx0=cx-ax/z,vx1=cx+(540-ax)/z,vy0=cy-ay/z,vy1=cy+(960-ay)/z,cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
 mg.setTransform(2,0,0,2,0,0);mg.globalAlpha=1;mg.fillStyle='#f5f3ef';mg.fillRect(0,0,540,960);mg.lineCap='round';mg.lineJoin='round';
 for(const [k,n,p] of M.A){poly(p,S);mg.fillStyle=k=='air'?'#90daee':'#c9efd2';mg.fill()}
 const ba=cl((z-.34)/.4);if(ba>0){mg.globalAlpha=ba;mg.fillStyle='#e6e4e0';mg.strokeStyle='#d5d3ce';mg.lineWidth=.8;for(const p of M.B){if(p[0]<vx0-60||p[0]>vx1+60||p[1]<vy0-60||p[1]>vy1+60)continue;poly(p,S);mg.fill();if(z>.8)mg.stroke()}mg.globalAlpha=1}
 const nampak=jln.filter(r=>r.x1>vx0-30&&r.x0<vx1+30&&r.y1>vy0-30&&r.y0<vy1+30),lw=r=>Math.max((r.l?.6:1)*LW[r.k]*z,r.k=='r'||r.k=='u'?1.3:r.l?2:3.4);
 for(const ps of [['r','u'],['s','p','t','m']]){const G=nampak.filter(r=>ps.includes(r.k));for(const r of G){poly(r.p,S);mg.lineWidth=lw(r)+Math.min(2.6,.8+z);mg.strokeStyle=ps[0]=='r'?'#cdd5df':'#8ea2b8';mg.stroke()}for(const r of G){poly(r.p,S);mg.lineWidth=lw(r);mg.strokeStyle=ps[0]=='r'?(z<.5?'#d7dee7':'#ffffff'):r.k=='m'?'#8fa6c0':'#b3c1d1';mg.stroke()}}
 // laluan: baki dari titik ke rumah
 const q=diLaluan(d),R=[q[0],q[1],...LV.slice(2*q[2])],wr=cl(6+5*z,7,13);if(d<LT-1){poly(R,S);mg.lineWidth=wr+3.5;mg.strokeStyle='#0a3fc4';mg.stroke();poly(R,S);mg.lineWidth=wr;mg.strokeStyle='#1a66ff';mg.stroke()}
 mg.textAlign='center';mg.textBaseline='middle';
 for(const l of lbl){if(!l.ok)continue;const al=l.bs?1:cl((z-.95)/.25);if(al<=0)continue;const [x,y]=S(l.x,l.y);if(x<-90||x>630||y<-40||y>1000)continue;mg.save();mg.globalAlpha=al;mg.translate(x,y);mg.rotate(l.a);mg.font=`500 ${l.bs?17:16}px Roboto`;mg.lineWidth=4;mg.strokeStyle='#ffffffe6';mg.strokeText(l.n,0,0);mg.fillStyle='#4a5a6b';mg.fillText(l.n,0,0);mg.restore()}
 const ap=cl((z-1.0)/.25);if(ap>0)for(const [n,k,x0,y0] of M.N){const P=POI[k];if(!P)continue;const [x,y]=S(x0,y0);if(x<0||x>540||y<0||y>960)continue;mg.globalAlpha=ap;mg.beginPath();mg.arc(x,y,11,0,7);mg.fillStyle=P[0];mg.fill();mg.lineWidth=2;mg.strokeStyle='#fff';mg.stroke();mg.fillStyle='#fff';mg.font='700 12px Roboto';mg.fillText(P[1],x,y+1)}mg.globalAlpha=1;
 // pin merah di rumah
 const [px,py]=S(LV[LV.length-2],LV[LV.length-1]),b=1+.18*Math.sin(cl((d-LT*.985)/(LT*.015))*Math.PI);mg.save();mg.translate(px,py);mg.beginPath();mg.ellipse(0,1,9,3.6,0,0,7);mg.fillStyle='#0003';mg.fill();mg.scale(1.35*b,1.35*b);mg.beginPath();mg.moveTo(0,0);mg.bezierCurveTo(-3,-13,-16,-17,-16,-30);mg.arc(0,-30,16,Math.PI,0);mg.bezierCurveTo(16,-17,3,-13,0,0);mg.fillStyle='#ea4335';mg.fill();mg.lineWidth=1.4;mg.strokeStyle='#b31412';mg.stroke();mg.beginPath();mg.arc(0,-30,6,0,7);mg.fillStyle='#8c1210';mg.fill();mg.restore();
 // titik biru dengan arah
 const f=1-cl((d-LT*.975)/(LT*.02)),[dx,dy]=S(q[0],q[1]);if(f>0){const h=diLaluan(Math.min(LT,d+14)),hh=Math.atan2(h[1]-q[1],h[0]-q[0]);mg.globalAlpha=f;const pl=(t*.9)%1;mg.beginPath();mg.arc(dx,dy,15+22*pl,0,7);mg.fillStyle=`rgba(66,133,244,${.3*(1-pl)})`;mg.fill();mg.save();mg.translate(dx,dy);mg.rotate(hh);mg.beginPath();mg.moveTo(27,0);mg.lineTo(12,-9);mg.lineTo(12,9);mg.closePath();mg.fillStyle='#4285f4';mg.fill();mg.restore();mg.beginPath();mg.arc(dx,dy,15,0,7);mg.fillStyle='#fff';mg.shadowColor='#0006';mg.shadowBlur=8;mg.fill();mg.shadowBlur=0;mg.beginPath();mg.arc(dx,dy,10.5,0,7);mg.fillStyle='#4285f4';mg.fill();mg.globalAlpha=1}
 return [px,py]}
