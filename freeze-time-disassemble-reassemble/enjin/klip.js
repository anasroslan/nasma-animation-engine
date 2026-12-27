// ADEGAN "klip": klip sebenar di belakang, benda 3D di depan. Senarai BAHAGIAN dan LABEL sama macam umum.js. Jangan ubah.
const KP=T_.KLIP_,TR=new THREE.TextureLoader(),SIMPAN=new Map(),PH_=new THREE.Scene(),AKHIR=M.hidup+KP.saat;
const bingkai=async n=>{if(!SIMPAN.has(n)){const x=await TR.loadAsync(`${KP.dir}/${typeof n=='number'?String(n).padStart(3,'0'):n}.jpg`);x.colorSpace=THREE.NoColorSpace;x.anisotropy=8;SIMPAN.set(n,x);for(const[k,v]of SIMPAN)if(SIMPAN.size>5&&typeof k=='number'&&k!=KP.n&&k!=n){v.dispose();SIMPAN.delete(k)}}return SIMPAN.get(n)};
const mPh=new THREE.ShaderMaterial({vertexShader:'varying vec2 v;void main(){v=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'uniform sampler2D a,b;uniform float k,g;varying vec2 v;void main(){vec3 c=mix(texture2D(a,v).rgb,texture2D(b,v).rgb,k);gl_FragColor=vec4(c*mix(1.,g,step(0.,g)),1.);}',uniforms:{a:{value:null},b:{value:null},k:{value:0},g:{value:1}},depthTest:false});
PH_.add(new THREE.Mesh(new THREE.PlaneGeometry(KP.lebar,KP.tinggi),mPh));
const RP=new THREE.WebGLRenderTarget(PW,PH,{depthBuffer:false}),RK=rt({type:THREE.FloatType,depthBuffer:false});
// gabung: foto di belakang (warna asal), 3D di depan
const mGb=new THREE.ShaderMaterial({vertexShader:vs,uniforms:{t:{value:RM.texture},f:{value:RP.texture},s:{value:0},e:{value:1},w:{value:new THREE.Vector3(...(T_.KLIP_.rona||[1,1,1]))},q:{value:0}},depthTest:false,fragmentShader:mOut.fragmentShader.replace(/uniform float s,e,vg;/,'uniform sampler2D f;uniform float s,e,q;uniform vec3 w;').replace(/void main\(\)\{[\s\S]*$/,`void main(){vec4 a=texture2D(t,v);vec3 p=texture2D(f,v).rgb;vec3 c=a.rgb/max(a.a,1e-4);vec3 g=vec3(0.);for(int i=2;i<6;i++)g+=max(texture2D(t,v,float(i)).rgb-1.,0.);c=ag((c+g*.05)*e*w);float k=clamp(a.a,0.,1.);vec3 o=mix(p,c,k);vec2 d=v-.5;o*=1.-dot(d,d)*q;o+=(h(v*937.)-.5)*.016;gl_FragColor=vec4(o,1.);}`)});
mCp.fragmentShader='uniform sampler2D t;varying vec2 v;void main(){gl_FragColor=texture2D(t,v);}';mCp.blending=THREE.NoBlending;
mAdd.fragmentShader='uniform sampler2D t;uniform float k;varying vec2 v;void main(){vec4 c=texture2D(t,v);gl_FragColor=vec4(min(c.rgb,vec3(5.)),c.a)*k;}';
// cahaya bilik untuk logam: tingkap besar, dinding pudar, kulit di bawah
const envK=(()=>{const e=new THREE.Scene();e.background=col(0x2a2b2c);for(const[k,i,x,y,z,a,b]of[[0xf4f7ff,5,-9,7,6,7,9],[0xdfe8f5,1.5,8,9,2,9,5],[0xffffff,3,2,2,12,3,9],[0xc89a7c,.55,0,-9,3,16,7],[0xa9bdd6,.5,0,3,-9,18,14],[0x0a0a0b,1,5,-1,9,2.4,7],[0x0a0a0b,1,-4,-4,9,5,2.4]]){const m=new THREE.Mesh(new THREE.PlaneGeometry(a,b),new THREE.MeshBasicMaterial({color:col(k).multiplyScalar(i),side:2}));m.position.set(x,y,z);m.lookAt(0,0,0);e.add(m)}return new THREE.PMREMGenerator(R).fromScene(e,.02,.1,400).texture})();
let R0,Q0=new THREE.Quaternion(),TB,ST,KK;
function binaKlip(){
 binaBenda();for(const m of HL){m.envMap=envK;if(m.transparent&&m.opacity<.1){m.envMapIntensity=.18;m.opacity=.03}}O.lg.visible=false;S.fog=null;O.b.scale.setScalar(KP.skala);O.sk=KP.skala;const R3=new THREE.Matrix4();const r=KP.R;R3.set(r[0][0],r[0][1],r[0][2],0,r[1][0],r[1][1],r[1][2],0,r[2][0],r[2][1],r[2][2],0,0,0,0,1);Q0.setFromRotationMatrix(R3);O.b.quaternion.copy(Q0);O.b.position.set(...KP.t);
 // bayang atas kulit
 const by=new THREE.Mesh(new THREE.PlaneGeometry(60,60),new THREE.ShadowMaterial({opacity:.5,depthWrite:false}));by.receiveShadow=true;by.position.set(0,0,KP.t[2]-1.2);S.add(by);O.by=by;
 // tempat setiap bahagian masa terbuka: satu tiang condong di depan tangan, dari bawah ke atas. diam=True kekal atas tangan
 const g=B.filter(x=>!x.b.diam).slice().reverse();let y=0;TB=new Map();for(const x of g){y+=(x.b.jarak??1.2);TB.set(x,y)}ST=y;
 const nb=g.length;g.forEach((x,i)=>{const j=1-i/Math.max(1,nb-1),sb=(M.buka[1]-M.buka[0])*.5,st=(M.cantum[1]-M.cantum[0])*.5;x.bk=[M.buka[0]+(M.buka[1]-M.buka[0]-sb)*j,0];x.bk[1]=x.bk[0]+sb;x.tt=[M.cantum[0]+(M.cantum[1]-M.cantum[0]-st)*(1-j),0];x.tt[1]=x.tt[0]+st});
 kameraKlip()}
const QA=new THREE.Quaternion(),QB=new THREE.Quaternion(),pusing=t=>L(-.35,.55,LN(M.buka[0],M.cantum[1],t));
const QT=t=>{const s=KP.sengetTiang??.62;QA.setFromEuler(new THREE.Euler(PI/2-s-.42,0,-.10,'XYZ'));QB.setFromAxisAngle(P(0,1,0),pusing(t));return QA.clone().multiply(QB).multiply(Q12)};const Q12=new THREE.Quaternion().setFromAxisAngle(P(0,1,0),PI);
const asas=()=>P(...KP.t).add(P(...(KP.tiang||[0,2.0,5])));
const naikTiang=P(-.10,1,.10).normalize();
const buka_=(x,t)=>x.b.diam?0:IO(...x.bk,t)*(1-IO(...x.tt,t));
const regang=(x,t)=>{let y=0;for(const[n,a,b,p]of LABEL)if(p){const f=B.find(q=>q.b.nama==p);const v=f==x?0:Math.sign(TB.get(x)-TB.get(f))*(KP.regang??1.8)*E(a-.75,a+.15,t)*(1-E(b-.2,b+.7,t));if(Math.abs(v)>Math.abs(y))y=v}return y};
const tempat=(x,t)=>{const kp=pasang(x,t);if(kp){const f=B.find(q=>q.b.nama==x.b.pasang[0]),[p,q]=tempat(f,t),[a,b]=tempat0(x,t),d=x.rapat.clone().sub(f.rapat).multiplyScalar(O.sk).applyQuaternion(q).add(p);const n=P(0,1,0).applyQuaternion(q);return[a.lerp(d.addScaledVector(n,(1-kp)*.6),kp),b.slerp(q,kp)]}return tempat0(x,t)};
const tempat0=(x,t)=>{const k=buka_(x,t),r=x.rapat.clone().multiplyScalar(O.sk).applyQuaternion(Q0).add(P(...KP.t));if(!k)return[r,Q0.clone()];
 const nrm=P(0,1,0).applyQuaternion(Q0),h=asas().addScaledVector(naikTiang,(TB.get(x)+regang(x,t))*O.sk),q=QT(t),kk=E(0,1,k),a=r.clone().addScaledVector(nrm,3.2*O.sk),p=r.clone().multiplyScalar((1-k)*(1-k)).addScaledVector(a,2*k*(1-k)).addScaledVector(h,k*k);return[p,Q0.clone().slerp(q,kk)]};
function letak(x,t){const[p,q]=tempat(x,t);O.b.updateMatrixWorld();x.g.position.copy(O.b.worldToLocal(p.clone()));x.g.quaternion.copy(Q0.clone().invert().multiply(q))}
const pusatK=(x,t)=>{const[p,q]=tempat(x,t);return p.add(x.c.clone().multiplyScalar(O.sk).applyQuaternion(q))};
TITIK=(n,o={},t=WK)=>{const x=B.find(q=>q.b.nama==n),[p,q]=tempat(x,t),tk=o.titik||x.b.titik,v=tk?P(...tk):x.c.clone();return p.add(v.multiplyScalar(O.sk).applyQuaternion(q))};let WK=0;
function kameraKlip(){const f=2*Math.atan(12.8/40)*180/PI,k=[],tb=(t,x,y,z)=>k.push([t,x,y,z,0,0,0,f]);const j=P(...KP.t),fx=KP.lebar/2,fy=KP.tinggi/2;
 const had=(x,y,z)=>{const h=z*12.8/40,w=h*9/16;return[cl(x,-fx+w,fx-w),cl(y,-fy+h,fy-h),z]};   // jangan nampak luar foto
 const penuh=[0,0,39.9],dekat=had(j.x,j.y,KP.dekat||24),luas=had(j.x*.75,j.y+ST*O.sk*.42+1.2,KP.luas||38);
 tb(0,...penuh);tb(Math.max(.1,KP.saat*.45),...penuh);tb(M.beku+.95,...dekat);tb(M.buka[0]+.15,...dekat);tb(M.buka[1]-.2,...luas);
 for(const[n,a,b,p,_,o={}]of LABEL){const x=B.find(q=>q.b.nama==p);if(!x)throw new Error('LABEL sebut bahagian yang tiada: '+p);const s=Math.max(x.s.x,x.s.z)*O.sk,z=(o.kamera??x.b.kamera??1)*s/(2*.80*12.8/40*9/16);for(const[t,m]of[[a+.55,1],[b-.1,.94]]){const c=o.titik?TITIK(p,o,t):pusatK(x,t);k.push([t,...had(c.x,c.y+.3*m,c.z+z*m).map((v,i)=>i<2?(i?c.y-z*.02:c.x):v),0,0,0,f])}}
 tb(M.cantum[0]+.1,...luas);tb(M.cantum[1]-.3,...dekat);tb(M.hidup-.15,...dekat);tb(M.hidup+KP.saat*.62,...penuh);tb(PJ,...penuh);for(let i=1;i<k.length;i++)if(k[i][0]<=k[i-1][0])throw new Error('Masa bertindih sekitar saat '+k[i][0].toFixed(1)+'. Semak MASA dan LABEL.');KK=kmr(k)}
const ganti=t=>E(M.beku+.02,M.beku+.4,t)*(1-E(M.hidup-.4,M.hidup-.02,t));
const bukaan=t=>LABEL.reduce((m,[n,a,b,p,_,o={}])=>Math.min(m,L(1,Math.min(1,(o.kamera??1)/.6)**2,E(a-.4,a+.6,t)*(1-E(b-.2,b+.7,t)))),1);   // zum rapat: kabur dikurangkan supaya tak berbintik
const dalam_=t=>LABEL.reduce((m,[n,a,b,p])=>p?Math.max(m,E(a-.4,a+.6,t)*(1-E(b-.2,b+.7,t))):m,0);
window.go=async(t,l=1)=>{LAJU=l;WK=t;Q('#tj').style.opacity=(1-E(M.beku-.75,M.beku-.35,t))+E(M.hidup+KP.saat*.62,M.hidup+KP.saat*.62+.4,t);gelap=E(M.beku+.2,M.buka[0]+.6,t)*(1-E(M.cantum[1]-.6,M.hidup-.1,t));
 const n=t<M.beku?Math.round(t*30):t<=M.hidup?KP.n:Math.max(0,KP.n-Math.round((t-M.hidup)*30));mPh.uniforms.a.value=await bingkai(cl(n,0,KP.n));mPh.uniforms.b.value=await bingkai('kabur');const D=dalam_(t);mPh.uniforms.k.value=L(gelap*(KP.kabur??.35),1,D);mPh.uniforms.g.value=L(1,KP.gelap??.62,gelap);
 const K=KK(t),V=P(K[0],K[1],K[2]);C.near=.3;C.far=300;C.fov=K[6];const kam=(i,ap)=>{C.position.copy(V);C.rotation.set(0,0,0);const j=(i*7)%N,r=Math.sqrt((j+.5)/N)*ap,a=j*2.39996,dx=cos(a)*r,dy=sin(a)*r;C.position.x+=dx;C.position.y+=dy;const sh=PH/2/(12.8/40)/V.fokus;C.setViewOffset(PW,PH,((i*.7549)%1)-.5+dx*-1*sh*-1*0-dx*sh,((i*.5698)%1)-.5+dy*sh,PW,PH);C.updateMatrixWorld()};
 V.fokus=V.z-asas().z;for(const[nm,a,b,p,_,o={}]of LABEL)if(p&&t>a-.4&&t<b+.4)V.fokus=V.z-(o.titik?TITIK(p,o,t):pusatK(B.find(q=>q.b.nama==p),t)).z;
 C.clearViewOffset();C.position.copy(V);C.rotation.set(0,0,0);C.updateProjectionMatrix();C.updateMatrixWorld();R.autoClear=true;R.setRenderTarget(RP);R.render(PH_,C);
 // 3D
 R.setRenderTarget(RB);R.setClearColor(0,0);R.clear();const a3=ganti(t);
 if(a3>0){for(const x of B){letak(x,t);let h=0;for(const[nm,a,b,p]of LABEL)if(p==x.b.nama)h=Math.max(h,E(a,a+.6,t)*(1-E(b-.5,b,t)));x.h=h;x.g.visible=true}for(const m of HL){const x=B.find(q=>q.b.nama==m.grp);m.u.H.value=x.h*.6}
  hem.intensity=.55;hem.color.set(0xcfe0f5);hem.groundColor.set(0x7a5a48);sun.color.set(0xf2f6ff);sun.intensity=2.2;dom.color.set(0xd5e2f5);dom.intensity=.9;rim.intensity=.8*gelap;rim.position.set(9,6,-10);const pus=P(KP.t[0],KP.t[1]+3,KP.t[2]+2);SN.set(-.45,.75,.75).normalize();O.by.material.opacity=.4*(KP.bayang??1)*(E(M.buka[0],M.buka[0]+.5,t)*(1-E(M.buka[0]+.6,M.buka[0]+1.5,t))+E(M.cantum[1]-1.3,M.cantum[1]-.5,t)*(1-E(M.cantum[1]-.4,M.cantum[1]+.1,t)));
  bayang(sun,11,70);bayang(dom,11,70);
  for(let i=0;i<N;i++){const tt=t+(i/N-.5)*(KP.kabur_gerak??.18)/30*LAJU;for(const x of B){if(!x.b.diam)letak(x,tt);gerakkan(x,tt)}kam(i,L(.02,.09,D)*bukaan(t));
   const q=i*2.39996,rs=Math.sqrt((i+.5)/N)*.16,ax=P(1,0,0).cross(SN).normalize(),ay=SN.clone().cross(ax);sun.target.position.copy(pus);sun.position.copy(SN).addScaledVector(ax,cos(q)*rs).addScaledVector(ay,sin(q)*rs).multiplyScalar(30).add(pus);const f=(i*.618034)%1,wz=.15+.85*((i+.5)/N),s=Math.sqrt(1-wz*wz);dom.target.position.copy(pus);dom.position.set(cos(f*6.283)*s*30,sin(f*6.283)*s*30,wz*30).add(pus);
   mAdd.uniforms.k.value=a3/N;R.autoClear=true;R.setRenderTarget(RA);R.render(S,C);R.autoClear=false;qm.material=mAdd;R.setRenderTarget(RB);R.render(qs,qc)}}
 C.clearViewOffset();C.position.copy(V);C.updateProjectionMatrix();C.updateMatrixWorld();R.autoClear=true;qm.material=mCp;R.setRenderTarget(RM);R.render(qs,qc);qm.material=mGb;mGb.uniforms.s.value=t%7;mGb.uniforms.e.value=KP.dedah??1.2;mGb.uniforms.q.value=.7*gelap;R.setRenderTarget(null);R.render(qs,qc);R.getContext().finish();tulisan(t);return 1};
document.body.insertAdjacentHTML('beforeend',`<div class="a" id="tj">${T_.TAJUK.map(([x,k])=>`<div class="j${k}">${x}</div>`).join('')}</div>`);
document.head.insertAdjacentHTML('beforeend','<style>#tj{left:44px;top:60px;font:400 58px/68px Anton;letter-spacing:.005em}#tj .j1{color:'+(KP.tajuk||'#10243a')+'}#tj .j2{color:'+(KP.tajuk2||'#ffffff')+';font-size:80px;line-height:92px}#lb{isolation:isolate}#lb::before{content:"";position:absolute;z-index:-1;inset:-140px -60px -90px;background:linear-gradient(#0c1420b0 45%,#0c142000)}</style>');
muatGambar().then(()=>mula(binaKlip)).catch(e=>{window.ralat=e.stack||String(e)});
