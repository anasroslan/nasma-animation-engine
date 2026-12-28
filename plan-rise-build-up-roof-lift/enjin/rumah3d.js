const T_=window.T_;
function rnd(i){const x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x)}

const VW=540,VH=960,DP=devicePixelRatio,PW=VW*DP,PH=VH*DP,N=window.SAMPEL||(DP>1?40:32),PI=Math.PI,sin=Math.sin,cos=Math.cos;
const R=new THREE.WebGLRenderer({antialias:false,preserveDrawingBuffer:true,powerPreference:'high-performance'});R.setPixelRatio(DP);R.setSize(VW,VH);document.querySelector('#k3').appendChild(R.domElement);R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFShadowMap;R.localClippingEnabled=true;
const S=new THREE.Scene(),C=new THREE.PerspectiveCamera(42,VW/VH,.2,400),V=new THREE.Vector3(),D=new THREE.Object3D(),col=c=>new THREE.Color(c);S.fog=new THREE.FogExp2(0xbcd0dc,.006);
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),E=(a,b,t)=>{t=cl((t-a)/(b-a));return t*t*(3-2*t)},LN=(a,b,t)=>cl((t-a)/(b-a)),OUT=(a,b,t)=>1-Math.pow(1-cl((t-a)/(b-a)),3),L=(a,b,k)=>a+(b-a)*k;
// ---- bunyi 2D bersambung untuk tekstur
const fb=(w,o,seed)=>{const a=new Float32Array(w*w);let amp=1,sum=0;for(let k=0;k<o.length;k++){const n=o[k],g=new Float32Array(n*n).map((_,i)=>rnd(i*1.37+seed*91+k*17));sum+=amp;for(let y=0;y<w;y++)for(let x=0;x<w;x++){const u=x/w*n,v=y/w*n,i=u|0,j=v|0,s=u-i,t=v-j,S1=s*s*(3-2*s),T1=t*t*(3-2*t),i2=(i+1)%n,j2=(j+1)%n;a[y*w+x]+=amp*((g[j*n+i]*(1-S1)+g[j*n+i2]*S1)*(1-T1)+(g[j2*n+i]*(1-S1)+g[j2*n+i2]*S1)*T1)}amp*=.62}for(let i=0;i<a.length;i++)a[i]/=sum;return a};
const tex=(w,f,srgb=true,rep=1)=>{const v=document.createElement('canvas');v.width=v.height=w;const g=v.getContext('2d'),d=g.createImageData(w,w);for(let i=0;i<w*w;i++){const c=f(i%w,(i/w)|0,i);d.data[4*i]=c[0];d.data[4*i+1]=c[1];d.data[4*i+2]=c[2];d.data[4*i+3]=c[3]===undefined?255:c[3]}g.putImageData(d,0,0);const t=new THREE.CanvasTexture(v);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(rep,rep);t.anisotropy=8;if(srgb)t.colorSpace=THREE.SRGBColorSpace;return t};
const n1=fb(512,[4,9,19,41,97,211],1),n2=fb(512,[3,7,15,33,71,151,307],2),n3=fb(1024,[5,11,23,47,101,223,449],3);
const kelabu=(n,a,b,p=1)=>(x,y,i)=>{const k=Math.pow(cl((n[i]-.28)/.44),p);return [L(a[0],b[0],k),L(a[1],b[1],k),L(a[2],b[2],k)]};
const B1=tex(512,(x,y,i)=>{const k=n1[i]*255;return[k,k,k]},false),B2=tex(1024,(x,y,i)=>{const k=n3[i]*255;return[k,k,k]},false);
const cp=(t,r)=>{const q=t.clone();q.repeat.set(r[0],r[1]);q.needsUpdate=true;return q};
const T={kon:tex(512,kelabu(n1,[128,126,121],[176,173,166])),lepa:tex(512,kelabu(n2,[142,140,135],[170,168,162])),cat:tex(512,kelabu(n2,[226,221,211],[240,236,228])),tnh:tex(1024,kelabu(n3,[104,68,42],[176,126,84],1.2)),
 ply:tex(512,(x,y,i)=>{const g=n1[((y*.12|0)%512)*512+((x*3)%512)]*.8+n2[i]*.2,k=cl((g-.3)/.4);return[L(166,214,k),L(122,172,k),L(76,118,k)]}),
 kyu:tex(512,(x,y,i)=>{const g=n1[((y*.06|0)%512)*512+((x*4)%512)],k=cl((g-.3)/.4);return[L(92,150,k),L(54,96,k),L(28,56,k)]})};
const env={siang:null,senja:null},met=[];
const M=(c,x={})=>new THREE.MeshStandardMaterial({color:c,roughness:.9,...x});
const mt={kon:M(0xffffff,{map:T.kon,bumpMap:B1,bumpScale:2}),lepa:M(0xffffff,{map:T.lepa,bumpMap:B1,bumpScale:1.2}),cat:M(0xffffff,{map:T.cat,bumpMap:B1,bumpScale:.8,roughness:.85}),mor:M(0x9d978c,{bumpMap:B1,bumpScale:2}),ply:M(0xffffff,{map:T.ply,roughness:.75}),kyu:M(0xffffff,{map:T.kyu,roughness:.6}),
 gal:M(0xc3c9cd,{metalness:.75,roughness:.42}),kar:M(0x6b3b22,{metalness:.35,roughness:.75}),pip:M(0xb8bcc0,{metalness:.8,roughness:.38}),hit:M(0x25282b,{metalness:.5,roughness:.42}),lan:M(0xffffff,{map:cp(T.ply,[1,3]),roughness:.8}),kaca:new THREE.MeshPhysicalMaterial({color:0x0c1418,roughness:.03,metalness:0,transparent:true,opacity:.34,envMapIntensity:1.35,clearcoat:1})};
for(const k of['gal','kar','pip','hit','kaca']){met.push(mt[k])}
const A=o=>(S.add(o),o),bx=(w,h,d,m,x=0,y=0,z=0,p=S)=>{const g=new THREE.BoxGeometry(w,h,d),u=g.attributes.uv,n=g.attributes.normal,q=g.attributes.position;for(let i=0;i<u.count;i++){const X=q.getX(i)+x,Y=q.getY(i)+y,Z=q.getZ(i)+z;Math.abs(n.getY(i))>.5?u.setXY(i,X*.5,Z*.5):Math.abs(n.getX(i))>.5?u.setXY(i,Z*.5,Y*.5):u.setXY(i,X*.5,Y*.5)}const o=new THREE.Mesh(g,m);o.position.set(x,y,z);o.castShadow=o.receiveShadow=true;p.add(o);return o};
const rod=(a,b,r,m,p)=>{const v=b.clone().sub(a),o=new THREE.Mesh(new THREE.CylinderGeometry(r,r,v.length(),8),m);o.position.copy(a).addScaledVector(v,.5);o.quaternion.setFromUnitVectors(new THREE.Vector3(0,1,0),v.normalize());o.castShadow=o.receiveShadow=true;p.add(o);return o},P=(x,y,z)=>new THREE.Vector3(x,y,z);
const inst=(g,m,n,p=S)=>{const q=new THREE.InstancedMesh(g,m,n);q.frustumCulled=false;q.castShadow=q.receiveShadow=true;p.add(q);q.isi=f=>{for(let i=0;i<n;i++){D.position.set(0,0,0);D.rotation.set(0,0,0);D.scale.setScalar(1);f(i,D);D.updateMatrix();q.setMatrixAt(i,D.matrix)}q.instanceMatrix.needsUpdate=true};return q};
const klip=(m,nx,ny,nz)=>{const q=m.clone(),p=new THREE.Plane(new THREE.Vector3(nx,ny,nz),0);q.clippingPlanes=[p];q.clipShadows=true;q.side=2;q.pl=p;if(met.includes(m))met.push(q);return q};
// ---- langit
const sky=new THREE.Mesh(new THREE.SphereGeometry(300,48,32),new THREE.ShaderMaterial({side:1,depthWrite:false,fog:false,uniforms:{s:{value:P(0,1,0)},d:{value:0},t:{value:0}},vertexShader:'varying vec3 p;void main(){p=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
fragmentShader:`uniform vec3 s;uniform float d,t;varying vec3 p;float h(vec2 q){return fract(sin(dot(q,vec2(127.1,311.7)))*43758.5453);}float n(vec2 q){vec2 i=floor(q),f=fract(q);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}float fb(vec2 q){float a=.5,r=0.;for(int i=0;i<6;i++){r+=a*n(q);q=q*2.03+7.1;a*=.52;}return r;}
void main(){vec3 v=normalize(p);float y=max(v.y,0.),g=max(dot(v,normalize(s)),0.);vec3 a=mix(vec3(.62,.76,.88),vec3(.13,.32,.66),pow(y,.55)),b=mix(vec3(1.15,.50,.20),vec3(.07,.12,.30),pow(y,.42));b+=vec3(.55,.12,.10)*exp(-abs(y-.12)*9.)*.5;vec3 c=mix(a,b,d);c+=mix(vec3(1.,.9,.7)*.5,vec3(1.4,.5,.15)*.8,d)*pow(g,14.);
vec2 q=v.xz/(v.y+.16)*1.15;q.x+=t*.16;float f=smoothstep(.50,.78,fb(q+fb(q*1.7)*.6));vec3 w=mix(vec3(1.02,1.01,1.)*mix(.78,1.05,fb(q*2.+3.)),mix(vec3(.30,.20,.32),vec3(1.5,.62,.34),pow(g,2.)*.8+.15),d);c=mix(c,w,f*smoothstep(.02,.2,v.y)*.88);gl_FragColor=vec4(c,1.);}`}));A(sky);sky.renderOrder=-9;
const sun=new THREE.DirectionalLight(0xfff0d8,4),dom=new THREE.DirectionalLight(0xbfd6f2,2),hem=new THREE.HemisphereLight(0xcfe0f2,0x8a6a4c,.35);for(const[l,z]of[[sun,2048],[dom,1024]]){l.castShadow=true;l.shadow.mapSize.set(z,z);Object.assign(l.shadow.camera,{left:-17,right:17,top:17,bottom:-17,near:1,far:90});l.shadow.bias=-.0006;l.shadow.normalBias=.03;A(l);A(l.target)}A(hem);
// Plan Rise + Build-Up + Roof Lift. Semua koordinat sama dengan plan (dinding.json) dan rumah.js.
const O={},tn=(x,z)=>{const i=(((x*16)|0)+4096)%1024,j=(((z*16)|0)+4096)%1024;return n3[j*1024+i]-.5};
const tapak=(x,z)=>{const w=tn(x*.7+9,z*.7)*3;return cl((13.4+w-Math.max(Math.abs(x-.3)*.97,Math.abs(z-1.8)*.92))/2.2)};
const KT=T_.KT,dlm=(x,z)=>KT.some(k=>x>k[0]&&x<k[1]&&z>k[2]&&z<k[3]);
// Rumah kampung moden: ukuran meter. +z = depan, +x = kanan (dilihat dari depan).
const FL=.3,HW=T_.TINGGI,WT=FL+HW,AN=T_.CERUN*PI/180,PT=Math.tan(AN),OV=T_.CUCUR,ZF=T_.DEPAN,EY=WT-OV*PT;
const RF=T_.BUMBUNG;
RF.forEach(r=>{r.w=r.h+OV;r.H=r.w*PT});
const ry=(r,x,z)=>{const u=r.ax=='z'?z:x,d=Math.abs((r.ax=='z'?x:z)-r.c);return u<r.a||u>r.b||d>r.w?-9:EY+(r.w-d)*PT};
const tutup=(r,x,z,e=.03)=>RF.some(q=>q!==r&&ry(q,x,z)>ry(r,x,z)+e);
const catB=M(T_.WARNA.dinding,{map:T.cat,roughness:.85}),sim=M(0xffffff,{map:T.lepa,color:0xfffdf6,roughness:.9}),dlmn=M(0x2b2f33),gelap=M(0x2c2f34),CM=()=>catB,gl=M(T_.WARNA.panel,{roughness:.8,bumpMap:B1,bumpScale:.6}),glp=M(col(T_.WARNA.panel).multiplyScalar(.55),{roughness:.8}),pth=M(0xf4f2ec,{roughness:.7}),bat=M(T_.WARNA.batu,{roughness:.9,bumpMap:B1,bumpScale:2}),cok=M(T_.WARNA.pintu,{roughness:.8}),tir=M(0xf3ead9,{side:2}),kay=M(0xa87a4c,{roughness:.7}),plin=M(0x4a5058);
const segi=(ax,p,u0,u1,y0,y1,t,m,g=O.R)=>ax=='x'?bx(u1-u0,y1-y0,t,m,(u0+u1)/2,(y0+y1)/2,p,g):bx(t,y1-y0,u1-u0,m,p,(y0+y1)/2,(u0+u1)/2,g);
function tingkap(ax,p,s,o){const[u0,u1,y0,y1,j]=o,a=y0+FL,b=y1+FL,q=p+s*.0,f=.055,W=u1-u0;
 if(j!='pintu'){const t=.09,z=p+s*.1;if(j!='gelongsor'){segi(ax,z,u0-t,u1+t,b,b+t,.06,pth);segi(ax,z,u0-t,u1+t,a-t,a,.1,pth);segi(ax,z,u0-t,u0,a,b,.06,pth);segi(ax,z,u1,u1+t,a,b,.06,pth)}
  segi(ax,q,u0,u1,b-f,b,.09,mt.hit);segi(ax,q,u0,u1,a,a+f,.09,mt.hit);segi(ax,q,u0,u0+f,a,b,.09,mt.hit);segi(ax,q,u1-f,u1,a,b,.09,mt.hit);
  const n=j=='gelongsor'?Math.round(W/.62):W>.7?2:1;for(let i=1;i<n;i++)segi(ax,q,u0+W*i/n-.025,u0+W*i/n+.025,a,b,.08,mt.hit);if(y1-y0>.9)segi(ax,q,u0,u1,b-.5,b-.46,.08,mt.hit);
  const k=segi(ax,q,u0+.03,u1-.03,a+.03,b-.03,.012,mt.kaca);k.castShadow=false;k.renderOrder=3;
  const cw=W*(j=='gelongsor'?.14:.27);if(j!='kecil')for(const[x,y]of[[u0-.05,u0+cw],[u1-cw,u1+.05]])for(let i=0;i<8;i++)segi(ax,p-s*(.2+.03*(i%2)),x+(y-x)*i/8,x+(y-x)*(i+1)/8,a-.02,b+.1,.03,tir)
 }else{segi(ax,p+s*.1,u0-.08,u0,a,b,.06,pth);segi(ax,p+s*.1,u1,u1+.08,a,b,.06,pth);segi(ax,p+s*.1,u0-.08,u1+.08,b,b+.08,.06,pth);segi(ax,q,u0,u1,a,b,.06,cok);for(const y of[.45,1.2])segi(ax,p+s*.035,u0+.14,u1-.14,a+y-.3,a+y+.32,.02,M(0x7c6b5b));segi(ax,p+s*.036,u0+.07,u1-.07,b-.55,b-.07,.02,dlmn);segi(ax,p+s*.04,u0,u1,b-.6,b-.55,.03,mt.hit);segi(ax,p+s*.08,u1-.14,u1-.1,a+.95,a+1.15,.06,mt.pip)}}
// panel gelap bergaris, bingkai putih
function panel(ax,p,s,u0,u1,y0,y1,m=gl,g=.36,L=1,Rr=1){segi(ax,p+s*.095,u0,u1,y0,y1,.05,m);for(let y=y0+g;y<y1-.08;y+=g)segi(ax,p+s*.119,u0,u1,y-.02,y+.02,.006,glp);
 const t=.07,z=p+s*.1;segi(ax,z,u0-(L?t:0),u1+(Rr?t:0),y1,y1+t,.07,pth);segi(ax,z,u0-(L?t:0),u1+(Rr?t:0),y0-t,y0,.07,pth);if(L)segi(ax,z,u0-t,u0,y0,y1,.07,pth);if(Rr)segi(ax,z,u1,u1+t,y0,y1,.07,pth)}
function tiang(x,z,w,h0){const h=2.31;bx(w,h,w,gl,x,h/2,z,O.R);bx(w+.12,.1,w+.12,pth,x,h+.04,z,O.R);bx(w-.06,WT-h,w-.06,CM(),x,(WT+h)/2,z,O.R)}

// ---- lubang dalam tanah: kawasan potongan (pit) dan lubang tapak tiang
const TP=T_.TAPAK_TIANG,FN=T_.TAPAK_DEPAN,HB_=.72,DP_=1.55;
const uPit={value:new THREE.Vector4(-9,9,ZF,ZF)},uLb={value:TP.map(p=>new THREE.Vector3(p[0],p[1],0))},uYb={value:-9};
// ---- longkang keliling rumah, tangki septik bulat dan tangki air dalam bumbung (Coach Nas, 28 Dis 2026)
// garisan tengah longkang: tepat bawah cucuran atap (1.05 m dari dinding)
const LK=T_.LONGKANG,LX=T_.KELUAR[0],LY=T_.KELUAR[1],LZ=-13.55,ST=T_.SEPTIK,XR=T_.PARIT,
 LS=[...LK.map((a,i)=>[a,LK[(i+1)%LK.length]]),[[LX,LY],[LX,LZ]],[[-32,LZ],[32,LZ]]].map(([a,b])=>new THREE.Vector4(Math.min(a[0],b[0])-.17,Math.max(a[0],b[0])+.17,Math.min(a[1],b[1])-.17,Math.max(a[1],b[1])+.17)),
 uLk={value:new THREE.Vector2(-99,-99)},uSp={value:new THREE.Vector3(ST[0],ST[1],0)},uTr={value:new THREE.Vector4(XR,XR,ST[1]-.3,ST[1]+.95)},
 lkd=(x,z,k)=>LS.some(q=>x>q.x-.07&&x<q.y+.07&&z>q.z-.07&&z<q.w+.07)||Math.hypot(x-ST[0],z-ST[1])<(k?1.45:.55);
function tambah(){
 const of=(d)=>{const n=LK.length;let A_=0;LK.forEach((p,i)=>{const q=LK[(i+1)%n];A_+=p[0]*q[1]-q[0]*p[1]});const s=Math.sign(A_),nr=(p,q)=>{const x=q[0]-p[0],y=q[1]-p[1],l=Math.hypot(x,y);return[s*y/l,-s*x/l]};return LK.map((p,i)=>{const a=nr(LK[(i+n-1)%n],p),b=nr(p,LK[(i+1)%n]);return new THREE.Vector2(p[0]+(a[0]+b[0])*d,p[1]+(a[1]+b[1])*d)})};
 const kon=O.lkM=klip(mt.kon,-1,0,0),kon2=O.lkN=klip(mt.kon,-1,0,0),air=klip(M(0x2f474c,{roughness:.08,metalness:.1}),-1,0,0),besi=klip(M(0x565c62,{metalness:.65,roughness:.42}),-1,0,0),alur=klip(M(0x5d5a54),-1,0,0);met.push(air,besi);O.lkK=[kon,air,besi,alur];O.lk=A(new THREE.Group());
 const gel=(a,b,y1,h,m)=>{const s=new THREE.Shape(of(a));s.holes.push(new THREE.Path(of(b)));const g=new THREE.ExtrudeGeometry(s,{depth:h,bevelEnabled:false}),u=g.attributes.uv;for(let i=0;i<u.count;i++)u.setXY(i,u.getX(i)*.5,u.getY(i)*.5);g.rotateX(PI/2);const o=new THREE.Mesh(g,m);o.position.y=y1;o.castShadow=o.receiveShadow=true;O.lk.add(o)};
 gel(.22,.15,.125,.48,kon);gel(-.15,-.22,.125,.48,kon);gel(.16,-.16,-.31,.05,kon);gel(.09,-.09,-.295,.012,air);
 for(const s of[-.185,.185]){bx(.07,.48,LY-LZ-.42,kon,LX+s,-.115,(LY+LZ)/2,O.lk);bx(64,.48,.07,kon2,0,-.115,LZ+s,O.lk)}bx(.32,.05,LY-LZ,kon,LX,-.335,(LY+LZ)/2,O.lk);bx(64,.05,.32,kon2,0,-.335,LZ,O.lk);bx(.18,.012,LY-LZ,air,LX,-.3,(LY+LZ)/2,O.lk);
 // sambungan pratuang setiap 0.6 meter
 const J_=[];LK.forEach((p,i)=>{const q=LK[(i+1)%LK.length],l=Math.hypot(q[0]-p[0],q[1]-p[1]),h=Math.abs(q[0]-p[0])>.01;for(let u=.5;u<l-.3;u+=.6)for(const s of[-.185,.185])J_.push([p[0]+(q[0]-p[0])*u/l+(h?0:s),p[1]+(q[1]-p[1])*u/l+(h?s:0),h])});
 inst(new THREE.BoxGeometry(.014,.004,.072),alur,J_.length,O.lk).isi((i,d)=>{d.position.set(J_[i][0],.1255,J_[i][1]);d.rotation.y=J_[i][2]?0:PI/2});
 // jeriji besi di tempat orang dan kereta lalu
 const G_=[];for(const[ax,c,a,b]of T_.JERIJI){for(let u=a;u<b;u+=.045)G_.push(ax=='x'?[u,c,1]:[c,u,0]);for(const s of[-.135,.135])segi(ax,c+s,a,b,.095,.123,.02,besi,O.lk)}
 inst(new THREE.BoxGeometry(.016,.026,.29),besi,G_.length,O.lk).isi((i,d)=>{d.position.set(G_[i][0],.108,G_[i][1]);d.rotation.y=G_[i][2]?0:PI/2});
 for(const z of[LY,LZ]){bx(.74,.5,.74,kon,LX,-.105,z,O.lk);bx(.5,.03,.5,besi,LX,.155,z,O.lk);for(let i=0;i<9;i++)bx(.022,.012,.44,alur,LX-.2+i*.05,.172,z,O.lk)}
 // tangki septik bulat, ditanam. Paip tandas masuk dari tepi
 {const th=M(0xffffff,{map:cp(O.tT,[3,1]),roughness:1,side:1,bumpMap:B2,bumpScale:10}),tb=M(0xffffff,{map:cp(T.tnh,[.17,.23]),bumpMap:cp(B2,[.31,.37]),bumpScale:14,roughness:1}),_c=th.color.setScalar(1.9),g=new THREE.CylinderGeometry(1.298,1.298,2.4,64,1,true);g.translate(0,-1.2,0);O.sw=A(new THREE.Mesh(g,th));O.sw.position.set(ST[0],0,ST[1]);O.sw.receiveShadow=true;
  O.st_=bx(ST[0]-1.27-XR,.7,1.24,th,(XR+ST[0]-1.27)/2,-.35,ST[1]+.325);const c=new THREE.CircleGeometry(1.33,64);c.rotateX(-PI/2);O.sd=A(new THREE.Mesh(c,tb));O.sd.receiveShadow=true;O.se=bx(ST[0]-1.27-XR,.02,1.24,tb,(XR+ST[0]-1.27)/2,-.68,ST[1]+.325);
  O.sg=A(new THREE.Group());const pe=M(0xc9d3cf,{roughness:.42}),pt=[[.02,-2.2],[.86,-2.2],[.92,-2.12]];for(let i=0;i<5;i++){const y=-1.98+i*.27;pt.push([.92,y-.07],[.965,y-.03],[.965,y+.05],[.92,y+.09])}pt.push([.92,-.72],[.86,-.56],[.68,-.44],[.36,-.38],[.32,-.36],[.32,.06]);met.push(pe);
  const o=new THREE.Mesh(new THREE.LatheGeometry(pt.map(q=>new THREE.Vector2(...q)),72),pe);o.castShadow=o.receiveShadow=true;O.sg.add(o);const cy=(r,h,y,m)=>{const o=new THREE.Mesh(new THREE.CylinderGeometry(r,r,h,56),m);o.position.y=y;o.castShadow=o.receiveShadow=true;O.sg.add(o)};cy(.40,.07,.085,M(0x4b5257,{metalness:.5,roughness:.5}));cy(.05,.02,.13,M(0x2c3034));
  O.sc=A(new THREE.Group());{const g=new THREE.CylinderGeometry(.52,.54,.12,56),o=new THREE.Mesh(g,mt.kon);o.position.set(ST[0],.03,ST[1]);o.receiveShadow=o.castShadow=true;O.sc.add(o)}}
 // tangki air di atas kekuda, dalam bumbung tengah yang paling tinggi
 {const g=O.ta=new THREE.Group(),bi=M(0x2c6cb0,{roughness:.38}),pp=M(0x3c93dc,{roughness:.4});met.push(bi);O.B.add(g);g.position.set(T_.TANGKI[0],WT+.13,T_.TANGKI[1]);for(const z of[-.42,0,.42])bx(2.5,.07,.09,mt.ply,0,.03,z,g);bx(1.04,.04,1.12,mt.ply,0,.09,0,g);
  const pt=[[.02,.11],[.46,.11],[.49,.15]];for(let i=0;i<4;i++){const y=.27+i*.2;pt.push([.49,y-.05],[.505,y-.02],[.505,y+.04],[.49,y+.07])}pt.push([.49,1.02],[.44,1.12],[.27,1.19],[.27,1.24],[.29,1.24],[.29,1.29],[.02,1.31]);const o=new THREE.Mesh(new THREE.LatheGeometry(pt.map(q=>new THREE.Vector2(...q)),64),bi);o.castShadow=o.receiveShadow=true;g.add(o);
  O.tf=laluan([[[.48,.26,.1],[.72,.26,.1],[.72,.04,.1],[1.0,.04,.1],[1.0,.04,-.5],[1.0,-.4,-.5]],[[1.12,-.4,-.35],[1.12,1.06,-.35],[.42,1.06,-.35]]],.024,pp,g)}
}
function poseT(s,t){
 // longkang
 const k=E(54.2,55.5,t),a=t>54.2;vis(O.lk,a);uLk.value.set(a?L(-9,9.6,k):-99,a?L(-33,33,k):-99);O.lkK.forEach(m=>m.pl.constant=uLk.value.x);O.lkN.pl.constant=uLk.value.y;
 // tangki septik: korek, turunkan tangki, timbus. s ialah masa dalam ruang H1
 const p=s-H1,r=E(.05,.7,p),f=E(2.55,3.25,p),on=p>.05&&p<3.25;uSp.value.z=on?1.3*r:0;uTr.value.y=on?L(XR,ST[0]-1.27,r):XR;vis(O.sw,on);vis(O.st_,on);vis(O.sd,on);vis(O.se,on);O.sw.scale.set(1,Math.max(.02,r),1);O.sd.position.set(ST[0],L(-2.38*r,-.012,f),ST[1]);O.se.position.y=L(-.68*r,-.012,f);
 const q=1-OUT(.75,1.75,p);vis(O.sg,p>.75);O.sg.position.set(ST[0],q*3.6,ST[1]);vis(O.sc,p>3.1);
 // tangki air
 const w=s-H2-DH,z=1-OUT(.25,1.15,w);vis(O.ta,w>.25);O.ta.position.y=WT+.13+z*3.4;O.tf(E(1.1,2.1,w));
}

const gali=(m,muka)=>{m.onBeforeCompile=s=>{s.uniforms.pit=uPit;s.uniforms.lb=uLb;s.uniforms.yb=uYb;s.uniforms.lk={value:LS};s.uniforms.lkS=uLk;s.uniforms.spt=uSp;s.uniforms.tr=uTr;s.vertexShader='varying vec3 vW;\n'+s.vertexShader.replace('#include <project_vertex>','#include <project_vertex>\nvec4 wq=vec4(transformed,1.);\n#ifdef USE_INSTANCING\nwq=instanceMatrix*wq;\n#endif\nvW=(modelMatrix*wq).xyz;');
 s.fragmentShader=`varying vec3 vW;uniform vec4 pit;uniform vec3 lb[${TP.length}];uniform float yb;uniform vec4 lk[${LS.length}];uniform vec2 lkS;uniform vec3 spt;uniform vec4 tr;\n`+s.fragmentShader.replace('#include <clipping_planes_fragment>',muka?`for(int i=0;i<${FN};i++){if(abs(vW.x-lb[i].x)<${HB_}&&vW.y>-lb[i].z&&vW.y>yb)discard;}`:`if(vW.x>pit.x&&vW.x<pit.y&&vW.z>pit.z&&vW.z<pit.w)discard;for(int i=0;i<${TP.length};i++){if(lb[i].z>.001&&abs(vW.x-lb[i].x)<${HB_}&&abs(vW.z-lb[i].y)<${HB_})discard;}for(int i=0;i<${LS.length};i++){if(vW.x<(i<${LS.length-1}?lkS.x:lkS.y)&&vW.x>lk[i].x&&vW.x<lk[i].y&&vW.z>lk[i].z&&vW.z<lk[i].w)discard;}if(distance(vW.xz,spt.xy)<spt.z||vW.x>tr.x&&vW.x<tr.y&&vW.z>tr.z&&vW.z<tr.w)discard;`)};m.customProgramCacheKey=()=>'gali'+muka;return m};
// ---- dinding penuh: luar (s=arah luar) dan dalam (s=0)
const DW=T_.DINDING;
const HR=HW-.28; // tinggi bata sampai bawah rasuk
const sgw=w=>{const[, , ,u0,u1,o]=w,us=[u0,...o.flatMap(q=>[q[0],q[1]]),u1].sort((a,b)=>a-b),r=[];for(let i=0;i<us.length-1;i++){const a=us[i],b=us[i+1];if(b-a<.001)continue;const q=o.find(q=>q[0]==a&&q[1]==b);if(!q)r.push([a,b,0,HW]);else{if(q[2]>0)r.push([a,b,0,q[2]]);r.push([a,b,q[3],HW])}}return r};
const lapis=(T,m,g)=>DW.forEach(w=>{const[ax,p,,u0,u1]=w,e=T/2;for(const[a,b,y0,y1]of sgw(w))segi(ax,p,a==u0?a-e:a,b==u1?b+e:b,FL+y0-.02*(y0==0),FL+y1,T,m,g)});
const rb=(w,h,d,r,m,x,y,z,g)=>{const s=new THREE.Shape(),a=w/2-r,b=d/2-r,q=Math.min(r,.045,h/2.2);r=Math.max(r-q,.004);s.moveTo(-a-r,-b);s.absarc(-a,-b,r,PI,1.5*PI);s.absarc(a,-b,r,1.5*PI,2*PI);s.absarc(a,b,r,0,.5*PI);s.absarc(-a,b,r,.5*PI,PI);const k=new THREE.ExtrudeGeometry(s,{depth:h-2*q,bevelEnabled:true,bevelSize:q,bevelThickness:q,bevelSegments:3,curveSegments:5});k.rotateX(-PI/2);k.translate(0,q,0);const o=new THREE.Mesh(k,m);o.position.set(x,y,z);o.castShadow=o.receiveShadow=true;g.add(o);return o};
const kanv=(w,h,f)=>{const v=document.createElement('canvas');v.width=w;v.height=h;f(v.getContext('2d'),w,h);const t=new THREE.CanvasTexture(v);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;t.wrapS=t.wrapT=THREE.RepeatWrapping;return t};
const img=async s=>{const i=new Image();i.src=s;await i.decode();const t=new THREE.Texture(i);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=16;t.needsUpdate=true;return t};
// laluan paip atau wayar yang memanjang sendiri
const laluan=(P_,r,m,g)=>{const sg=[];let mx=0;P_.forEach(p=>{let s=0;for(let i=0;i<p.length-1;i++){const a=P(...p[i]),b=P(...p[i+1]),l=a.distanceTo(b),q=new THREE.CylinderGeometry(r,r,1,10);q.translate(0,.5,0);const o=new THREE.Mesh(q,m);o.position.copy(a);o.quaternion.setFromUnitVectors(P(0,1,0),b.clone().sub(a).normalize());o.castShadow=o.receiveShadow=true;g.add(o);const j=new THREE.Mesh(new THREE.SphereGeometry(r*1.15,10,8),m);j.position.copy(a);g.add(j);sg.push([o,j,s,l]);s+=l}mx=Math.max(mx,s)});return k=>sg.forEach(([o,j,s,l])=>{const v=cl((k*mx-s)/l);o.visible=j.visible=v>0;o.scale.y=Math.max(v*l,.001)})};
async function bina(){
 // tanah
 {const g=new THREE.PlaneGeometry(90,90,360,360);g.rotateX(-PI/2);const p=g.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),z=p.getZ(i),k=tapak(x,z),r=Math.max(Math.abs(x-.3)-8.9,Math.abs(z-1.6)-8.2);p.setY(i,-.02+(tn(x,z)*.34*k+tn(x*3.1,z*3.1)*.10)*cl(r/1.6)-.02)}g.computeVertexNormals();
 const W=2048,m=tex(W,(x,y)=>{const X=(x/W-.5)*90,Z=(y/W-.5)*90,k=tapak(X,Z),a=n3[((y*3)%1024)*1024+((x*3)%1024)],b=n3[((y>>1)%1024)*1024+((x>>1)%1024)],c=cl((a*.6+b*.4-.32)/.36),q=cl(k*1.6-.3+(a-.5)*2.2);return[L(L(58,96,c),L(112,182,c),q),L(L(84,122,c),L(82,142,c),q),L(L(30,50,c),L(62,108,c),q)]});m.flipY=false;m.wrapS=m.wrapT=THREE.ClampToEdgeWrapping;const mm=M(0xffffff,{map:m,bumpMap:cp(B2,[22,22]),bumpScale:9,roughness:1});O.tn=A(new THREE.Mesh(g,mm));O.tn.receiveShadow=true;const jh=O.jh=A(new THREE.Mesh(new THREE.PlaneGeometry(700,700),M(0x68883e)));jh.rotation.x=-PI/2;jh.position.y=-.35}
 O.bt=inst(new THREE.IcosahedronGeometry(1,0),M(0x9a7a5c,{flatShading:true}),900);O.bt.isi((i,d)=>{const a=rnd(i)*6.28,r=3+rnd(i+.5)*9;d.position.set(cos(a)*r*1.15,-.02,sin(a)*r);d.scale.setScalar(.015+.05*Math.pow(rnd(i+7),3));d.rotation.set(i,i*2,i*3)});
 // rumput: bilah sebenar
 const bl=new THREE.BufferGeometry();bl.setAttribute('position',new THREE.Float32BufferAttribute([-.010,0,0,.010,0,0,-.006,.55,.05,.006,.55,.05,0,1,.19],3));bl.setAttribute('normal',new THREE.Float32BufferAttribute([0,1,.3,0,1,.3,0,1,.3,0,1,.3,0,1,.3],3));bl.setAttribute('color',new THREE.Float32BufferAttribute([.18,.22,.10,.18,.22,.10,.7,.78,.55,.7,.78,.55,1.1,1.1,.9],3));bl.setIndex([0,1,2,1,3,2,2,3,4]);
 const rmp=(n,f)=>{const m=M(0xffffff,{vertexColors:true,side:2,roughness:.7}),u={value:1};m.onBeforeCompile=s=>{s.uniforms.tb=u;s.vertexShader='uniform float tb;\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\ntransformed*=tb;');s.fragmentShader=s.fragmentShader.replace('#include <normal_fragment_begin>','#include <normal_fragment_begin>\nnormal=normalize(vNormal);')};const q=inst(bl,m,n);q.castShadow=false;q.tb=u;q.isi(f);for(let i=0;i<n;i++)q.setColorAt(i,col(0x6d9a35).lerp(col(0xa9b455),rnd(i*3.3)*.6).multiplyScalar(.55+.5*rnd(i)));return q};
 const letak=(i,k)=>{let x,z,n=0;do{x=(rnd(i*2.13+n*9.7+k)-.5)*(k?64:36);z=(rnd(i*3.71+n*5.3+k)-.5)*(k?64:38)+(k?0:2);n++}while(n<9&&(lkd(x,z,k)||(k?tapak(x,z)>.3:dlm(x,z))));if(lkd(x,z,k)||(k?tapak(x,z)>.3:dlm(x,z)))x=400;return[x,z]};
 O.r1=rmp(46000,(i,d)=>{const[x,z]=letak(i,5);d.position.set(x,-.05,z);d.rotation.set((rnd(i)-.5)*.7,rnd(i+3)*6.28,0);const h=.10+.22*rnd(i+1)*(.5+n3[(((z*9)|0)+4096)%1024*1024+(((x*9)|0)+4096)%1024]);d.scale.set(1.7,h,h)});
 O.r2=rmp(120000,(i,d)=>{const[x,z]=letak(i,0);d.position.set(x,.06,z);d.rotation.set((rnd(i)-.5)*.6,rnd(i+3)*6.28,0);const h=.07+.05*rnd(i+1);d.scale.set(1.2,h,h)});O.lw=A(new THREE.Mesh(new THREE.PlaneGeometry(27,26),M(0x5d7d2b,{map:cp(T.cat,[6,6]),transparent:true,opacity:0,bumpMap:cp(B2,[9,9]),bumpScale:6})));O.lw.rotation.x=-PI/2;O.lw.position.set(0,.075,-.6);O.lw.receiveShadow=true;
 O._n=S.children.length;
 // pokok: dahan + kad daun
 const ld=O._ld=(()=>{const v=document.createElement('canvas');v.width=v.height=256;const g=v.getContext('2d');for(let i=0;i<46;i++){const a=rnd(i)*6.28,r=100*Math.sqrt(rnd(i+9));g.save();g.translate(128+cos(a)*r,128+sin(a)*r);g.rotate(rnd(i+4)*6.28);const c=140+rnd(i+2)*110;g.fillStyle=`rgb(${c*.93|0},${c|0},${c*.72|0})`;g.beginPath();g.moveTo(0,-24);g.quadraticCurveTo(13,0,0,24);g.quadraticCurveTo(-13,0,0,-24);g.fill();g.restore()}const t=new THREE.CanvasTexture(v);t.colorSpace=THREE.SRGBColorSpace;return t})();
 const PK=[[-23,-17,1.35],[-17,-19,1.5],[-12,-17,1.25],[-6,-20,1.4],[0,-21,1.3],[6,-20,1.45],[12,-17,1.3],[17,-19,1.55],[23,-17,1.35],[-28,-15,1.5],[28,-15,1.5],[-20,-23,1.8],[20,-23,1.8],[-9,-24,1.7],[9,-24,1.7],[-20,-16.5,0.62],[-14.5,-16,0.7],[-9,-16.8,0.6],[-3,-16.2,0.72],[3,-16.6,0.62],[9,-16,0.7],[14.5,-16.8,0.6],[20,-16.2,0.68],[-26,-19,1.0],[26,-19,1.0],[-3,-19,0.95],[3.5,-19.5,0.9],[-15,-20,1.0],[15,-20,1.0],[-22.0,-15.6,0.4],[-17.9,-18.0,0.5],[-13.8,-17.2,0.45],[-9.700000000000001,-16.4,0.4],[-5.600000000000001,-15.6,0.5],[-1.5,-18.0,0.45],[2.599999999999998,-17.2,0.4],[6.699999999999996,-16.4,0.5],[10.799999999999997,-15.6,0.45],[14.899999999999999,-18.0,0.4],[19.0,-17.2,0.5],[23.099999999999994,-16.4,0.45]],LD=1900;const dm=M(0xffffff,{map:ld,alphaTest:.5,side:2,roughness:.75});dm.onBeforeCompile=s=>{s.fragmentShader=s.fragmentShader.replace('#include <normal_fragment_begin>','#include <normal_fragment_begin>\nnormal=normalize(normal*.55+(viewMatrix*vec4(0.,1.,0.,0.)).xyz*.8);')};O.dn=inst(new THREE.PlaneGeometry(1,1),dm,PK.length*LD);
 O.dn.isi((i,d)=>{const k=(i/LD)|0,[x,z,s]=PK[k],j=i%LD,c=(j%9),a=c*2.4+k,cr=c?1.35:0,cx=cos(a)*cr,cz=sin(a)*cr,cy=4.1+((c*37+k*13)%10)*.17,u=rnd(i)*6.28,w=rnd(i+.3)*2-1,q=Math.sqrt(1-w*w),r=(1.05+.35*rnd(c+k*9))*(.72+.28*rnd(i+.7));d.position.set(x+s*(cx+cos(u)*q*r),s*(cy+w*r*.82),z+s*(cz+sin(u)*q*r));d.rotation.set(rnd(i+1)*6,rnd(i+2)*6,rnd(i+3)*6);d.scale.setScalar(s*(.46+.3*rnd(i+4)))});for(let i=0;i<PK.length*LD;i++)O.dn.setColorAt(i,col(0x4b7430).lerp(col(0x86a043),rnd(i*1.7)*.65).multiplyScalar(.55+.6*rnd(i*.9)));
 const kb=M(0x6a5c4c,{bumpMap:B1,bumpScale:8});for(const[x,z,s]of PK){rod(P(x,-.2,z),P(x+.1,3.3*s,z),.13*s,kb,S);for(let i=0;i<5;i++)rod(P(x+.05,2.2*s,z),P(x+cos(i*1.3)*1.2*s,4.1*s,z+sin(i*1.3)*1.2*s),.045*s,kb,S)}
 {const n=160,g=new THREE.PlaneGeometry(420,30,n,6);const p=g.attributes.position;for(let i=0;i<p.count;i++){const c=i%(n+1),y=(p.getY(i)+15)/30;p.setY(i,-2+y*(9+16*n1[(c*3)%512]+9*n1[((c*7)%512)+512*200]))}g.computeVertexNormals();for(const[z,c]of[[-95,0x47603a],[-150,0x5d7a72]]){const m=A(new THREE.Mesh(g,M(c,{roughness:1})));m.position.z=z;if(z<-100)m.scale.set(1.2,1.3,1)}}
 const PR=T_.POKOK,np_=1500;O.pg=inst(new THREE.PlaneGeometry(1,1),M(0xffffff,{map:ld,alphaTest:.5,side:2}),PR.length*np_);O.pg.material.onBeforeCompile=dm.onBeforeCompile;O.pgf=k=>O.pg.isi((i,d)=>{const c=PR[(i/np_)|0],a=rnd(i)*6.28,w=rnd(i+.4)*1.5-.5,r=c[2]*(.35+.65*Math.sqrt(rnd(i+.2)))*(.9+.2*sin(a*3+i%3))*k;d.position.set(c[0]+cos(a)*r*Math.sqrt(1-w*w)*1.15,.08+(c[2]*.45+w*r*1.1)*k,c[1]+sin(a)*r*Math.sqrt(1-w*w)*1.15);d.rotation.set(rnd(i+1)*6,rnd(i+2)*6,0);d.scale.setScalar(.15*k)});for(let i=0;i<PR.length*np_;i++)O.pg.setColorAt(i,col([0x4f7a2f,0x7b9a3a,0x3f6b3a][((i/np_)|0)%3]).multiplyScalar(.6+.6*rnd(i)));O.pg.position.x=0;

 O.lw.scale.set(3,3,1);O.BG=new THREE.Group();S.children.slice(O._n).forEach(o=>O.BG.add(o));S.add(O.BG);O.BG.scale.set(1,.85,1);O.BG.children.forEach(o=>{if(o.position.z<-90)o.position.y=-9});
 bx(60,1.1,.2,M(0xe9e6de,{map:T.cat}),0,.55,-14.2,O.BG);for(let i=0;i<13;i++)bx(.4,1.35,.4,M(0xf1eee6),-30+i*5,.67,-14.2,O.BG);
 gali(O.tn.material,0);gali(O.bt.material,0);gali(O.lw.material,0);O.jh.material=gali(O.jh.material,0);
 // meja dan kertas plan. uK: kertas dan meja hilang dari tengah ke tepi
 O.MJ=A(new THREE.Group());O.uK={value:0};const pudar=m=>{m.onBeforeCompile=s=>{s.uniforms.uK=O.uK;s.vertexShader='varying vec3 vW;\n'+s.vertexShader.replace('#include <project_vertex>','#include <project_vertex>\nvW=(modelMatrix*vec4(transformed,1.)).xyz;');s.fragmentShader=`varying vec3 vW;uniform float uK;float hh(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}float nn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hh(i),hh(i+vec2(1,0)),f.x),mix(hh(i+vec2(0,1)),hh(i+vec2(1,1)),f.x),f.y);}\n`+s.fragmentShader.replace('#include <clipping_planes_fragment>','float qq=length(vW.xz-vec2(.4,1.2))+(nn(vW.xz*1.3)-.5)*3.2+(nn(vW.xz*6.)-.5)*.9-uK*34.;if(uK>0.&&qq<0.)discard;').replace('#include <dithering_fragment>','if(uK>0.)gl_FragColor.rgb*=mix(vec3(.42,.27,.16),vec3(1.),smoothstep(0.,.9,qq));')};m.customProgramCacheKey=()=>'pudar';return m};
 const kayu=kanv(2048,2048,(g,W,H)=>{const d=g.createImageData(W,H);for(let y=0;y<H;y++)for(let x=0;x<W;x++){const pl=(y/256)|0,o=pl*173,a=n3[(((y*1.3+o*7)|0)%1024)*1024+(((x*.10+o*31)|0)%1024)],b=n1[(((y*2)|0)%512)*512+(((x*.35+o)|0)%512)],c=n2[(y%512)*512+(x>>3)%512],k=cl((a*.62+b*.25+c*.13-.33)/.34),v=.86+.22*rnd(pl*3.7),e=(y%256)<3?.35:1,i=4*(y*W+x);d.data[i]=L(104,176,k)*v*e;d.data[i+1]=L(66,122,k)*v*e;d.data[i+2]=L(38,76,k)*v*e;d.data[i+3]=255}g.putImageData(d,0,0)});kayu.wrapS=kayu.wrapT=THREE.MirroredRepeatWrapping;kayu.repeat.set(2,2);
 {const m=pudar(M(0xffffff,{map:kayu,roughness:.5}));const o=new THREE.Mesh(new THREE.PlaneGeometry(76,76),m);o.rotation.x=-PI/2;o.position.set(0,.42,0);o.receiveShadow=true;O.MJ.add(o)}
 {const k=pudar(M(0xffffff,{map:await img(T_.KERTAS),roughness:.95})),w=1760/104,h=1860/104,x0=-(120+870-103)/104,z0=-(-70+880-20)/104,g=new THREE.PlaneGeometry(w,h,60,60);g.rotateX(-PI/2);const p=g.attributes.position;for(let i=0;i<p.count;i++){const u=Math.abs(p.getX(i))/w*2,v=Math.abs(p.getZ(i))/h*2;p.setY(i,.35*Math.pow(cl(u*v*1.02-.74,0,1)/.28,2))}g.computeVertexNormals();const o=new THREE.Mesh(g,k);o.position.set(x0+w/2,.45,z0+h/2);o.castShadow=o.receiveShadow=true;O.MJ.add(o)}
 {const G=new THREE.Group();O.MJ.add(G);const ku=pudar(M(0xe0a21c,{roughness:.45})),py=pudar(M(0xe2bd8a)),hi=pudar(M(0x22262a,{roughness:.4})),pd=pudar(M(0xd98a80)),lg=pudar(M(0xc9ced2,{metalness:.7,roughness:.35})),cy=(a,b,l,m,x,s=6)=>{const g=new THREE.CylinderGeometry(a,b,l,s);g.rotateZ(PI/2);const o=new THREE.Mesh(g,m);o.position.x=x;o.castShadow=o.receiveShadow=true;G.add(o)};cy(.19,.19,6,ku,0);cy(.185,.03,.62,py,-3.31,18);cy(.055,.004,.2,hi,-3.55,12);cy(.2,.2,.42,lg,3.2,18);cy(.18,.18,.4,pd,3.6,18);G.position.set(7.75,.70,2.6);G.rotation.y=PI/2-.1;O.pen=G;
  const r=kanv(2048,192,(g,W,H)=>{g.fillStyle='#c9cdd0';g.fillRect(0,0,W,H);g.fillStyle='#20262b';for(let i=0;i<=150;i++){const l=i%10==0?74:i%5==0?54:34;g.fillRect(24+i*13.33,0,i%10==0?4:2.4,l);if(i%10==0){g.font='700 42px Poppins';g.textAlign='center';g.fillText(i/10,Math.min(W-34,Math.max(34,24+i*13.33)),120)}}}),m=pudar(M(0xffffff,{map:r,roughness:.45,metalness:.3})),o=new THREE.Mesh(new THREE.BoxGeometry(13,.05,1.22),m);o.position.set(-9.0,.50,-.6);o.rotation.y=PI/2+.05;o.castShadow=o.receiveShadow=true;O.MJ.add(o)}
 // warna bilik atas kertas
 O.wb=[];{const wn=(R_,c,j)=>{const g=A(new THREE.Group());g.j=j;R_.forEach(([a,b,u,v])=>{const o=new THREE.Mesh(new THREE.PlaneGeometry(u-a-.16,v-b-.16),new THREE.MeshBasicMaterial({color:c,transparent:true,fog:false,blending:THREE.MultiplyBlending,depthWrite:false}));o.rotation.x=-PI/2;o.position.set((a+u)/2,.47,(b+v)/2);g.add(o)});O.wb.push(g)};T_.BILIK.filter(b=>b.jenis=='tidur').forEach(b=>wn(b.kotak,0xffc83a,0));wn(T_.BILIK.filter(b=>b.jenis=='air').flatMap(b=>b.kotak),0x59b4ea,1)}
 // garisan kapur atas tanah, sama tempat dengan dinding plan
 {const sc=100,x0=-9,z0=-8.5,t=kanv(1800,1900,(g,W,H)=>{const f=(a,b,c,d)=>g.fillRect((a-x0)*sc,(b-z0)*sc,(c-a)*sc,(d-b)*sc);g.fillStyle='#fff';DW.forEach(([ax,p,,a,b,o])=>{const us=[a,...o.filter(q=>q[2]==0).flatMap(q=>[q[0],q[1]]),b].sort((a,b)=>a-b);for(let i=0;i<us.length;i+=2)ax=='x'?f(us[i]-.05,p-.055,us[i+1]+.05,p+.055):f(p-.055,us[i]-.05,p+.055,us[i+1]+.05)});const d=g.getImageData(0,0,W,H);for(let y=0;y<H;y++)for(let x=0;x<W;x++){const i=4*(y*W+x);if(d.data[i+3]){const k=n2[((y*2)%512)*512+(x*2)%512]*.6+n1[(y%512)*512+x%512]*.4;d.data[i+3]*=cl((k-.33)/.16)*.96}}g.putImageData(d,0,0)});
  const o=A(new THREE.Mesh(new THREE.PlaneGeometry(18,19),new THREE.MeshStandardMaterial({map:t,transparent:true,roughness:1,polygonOffset:true,polygonOffsetFactor:-4,depthWrite:false})));o.rotation.x=-PI/2;o.position.set(0,.012,1);o.receiveShadow=true;gali(o.material,0);O.kp=o}
 // pancang, papan dan tali: garisan luar plan
 O.pc=A(new THREE.Group());O.pcL=[];{const tl=M(0xffe14d,{emissive:0x665200}),X_=T_.PANCANG.x,Z_=T_.PANCANG.z,[pa_,pc_,pb_,pd_]=T_.PANCANG.tepi,pp=(x,z,ax)=>{for(const s of[-.32,.32])bx(.06,.8,.06,mt.ply,x+(ax=='x'?s:0),.3,z+(ax=='x'?0:s),O.pc);bx(ax=='x'?.9:.03,.12,ax=='x'?.03:.9,mt.ply,x,.6,z,O.pc)};
  X_.forEach(x=>{pp(x,pc_,'x');pp(x,pd_,'x');O.pcL.push([rod(P(x,.67,pc_),P(x,.67,pd_),.011,tl,O.pc),1])});Z_.forEach(z=>{pp(pa_,z,'z');pp(pb_,z,'z');O.pcL.push([rod(P(pa_,.675,z),P(pb_,.675,z),.011,tl,O.pc),1])})}
 // keratan tanah
 {const t=kanv(2048,512,(g,W,H)=>{const d=g.createImageData(W,H);for(let y=0;y<H;y++)for(let x=0;x<W;x++){const Y=y/H*2.6+(n1[((x>>2)%512)+512*77]-.5)*.5,a=n3[((y*2)%1024)*1024+((x*2)%1024)],b=n2[(y%512)*512+(x%512)],k=a*.6+b*.4,s=b>.60&&Y>.9?1.25:1,c=Y<.24?[62,42,28]:Y<1.15?[142,84,48]:[168,112,70],e=(.62+.85*k)*s,i=4*(y*W+x);d.data[i]=c[0]*e;d.data[i+1]=c[1]*e;d.data[i+2]=c[2]*e;d.data[i+3]=255}g.putImageData(d,0,0)});O.tT=t;
  const m=gali(M(0xffffff,{map:t,bumpMap:B2,bumpScale:12,roughness:1,side:2}),1);const g=new THREE.PlaneGeometry(18,2.6);const o=A(new THREE.Mesh(g,m));o.position.set(0,-1.3-.03,ZF);o.receiveShadow=true;o.castShadow=true;O.kt=o;
  const mb=M(0xffffff,{map:cp(T.tnh,[.17,.23]),bumpMap:cp(B2,[.31,.37]),bumpScale:14,roughness:1});O.lt=bx(18,.1,9.4,mb,0,-2.6,ZF+4.7);const ms=M(0xffffff,{map:t,roughness:1,side:2,bumpMap:B2,bumpScale:10});O.sp=[];for(const x of[-9,9]){const q=A(new THREE.Mesh(new THREE.PlaneGeometry(9.4,2.6),ms));q.rotation.y=PI/2;q.position.set(x,-1.33,ZF+4.7);q.receiveShadow=true;O.sp.push(q)}{const q=A(new THREE.Mesh(new THREE.PlaneGeometry(18,2.6),ms));q.position.set(0,-1.33,ZF+9.4);O.sp.push(q)}
  // dalam lubang tapak tiang
  const mh=M(0xffffff,{map:t,roughness:1,side:1,bumpMap:B2,bumpScale:10});O.lb=TP.map(([x,z],i)=>{const c=i<FN,h=new THREE.BoxGeometry(2*HB_,1,c?HB_:2*HB_);h.translate(0,-.5,0);const q=A(new THREE.Mesh(h,mh));q.position.set(x,0,c?z-HB_/2:z);q.receiveShadow=true;return q});
  O.tm=A(new THREE.Group());TP.forEach(([x,z],i)=>{const s=[-1,1][i%2],g=new THREE.ConeGeometry(.66,.40,40,14),p=g.attributes.position;for(let j=0;j<p.count;j++){const k=1+tn(p.getX(j)*3+i,p.getZ(j)*3)*.7,h=(p.getY(j)+.2)/.4;p.setX(j,p.getX(j)*k);p.setZ(j,p.getZ(j)*k);p.setY(j,.34*(1-Math.pow(1-h,1.0))*(1-.28*h)-.2+tn(p.getX(j)*7+i,p.getZ(j)*7)*.09*(h>.02));g.attributes.uv.setXY(j,p.getX(j)*2.2+i*.37,p.getZ(j)*2.2)}g.computeVertexNormals();const o=new THREE.Mesh(g,mb);o.position.set(x+s*1.25,.17,z-(i<FN?.95:.35));o.castShadow=o.receiveShadow=true;O.tm.add(o)})}
 // tapak tiang: besi dan konkrit. Empat di depan dipotong tepat pada garisan keratan
 O.bt1=A(new THREE.Group());O.ks1=A(new THREE.Group());O.kpM=klip(mt.kon,0,-1,0);{const dpn=O.kpM.clone();dpn.clippingPlanes=[O.kpM.pl,new THREE.Plane(P(0,0,-1),ZF+.006)];dpn.clipShadows=true;dpn.side=2;const bs=M(0x7a4a2e,{metalness:.5,roughness:.6}),r=.014;TP.forEach(([x,z],i)=>{const m=i<FN?dpn:O.kpM,y0=-DP_+.06;bx(1.24,.34,1.24,m,x,y0+.17,z,O.ks1);bx(.3,-y0-.34+.02,.3,m,x,(y0+.34)/2,z,O.ks1);if(i<FN){bx(1.24,.34,.008,O.kpM,x,y0+.17,ZF+.004,O.ks1);bx(.3,-y0-.34+.02,.008,O.kpM,x,(y0+.34)/2,ZF+.004,O.ks1)}
   const d=i<FN?[-.5,-.34,-.17,.022]:[-.5,-.25,0,.25,.5];d.forEach(q=>rod(P(x-.55,y0+.08,z+q),P(x+.55,y0+.08,z+q),r,bs,O.bt1));for(let j=-3;j<=3;j++)rod(P(x+j*.17,y0+.11,z-.55),P(x+j*.17,y0+.11,z+(i<FN?.03:.55)),r,bs,O.bt1);
   for(const a of[-.095,.095]){for(const b of(i<FN?[-.095,.02]:[-.095,.095])){rod(P(x+a,y0+.12,z+b),P(x+a,FL+.75,z+b),r,bs,O.bt1);rod(P(x+a,y0+.12,z+b),P(x+a*3.2,y0+.12,z+b),r,bs,O.bt1)}}for(let j=0;j<9;j++){const y=y0+.4+j*.15;rod(P(x-.1,y,z+(i<FN?.024:.1)),P(x+.1,y,z+(i<FN?.024:.1)),.008,bs,O.bt1);rod(P(x-.1,y,z-.1),P(x+.1,y,z-.1),.008,bs,O.bt1)}})}
 // rasuk bawah: betul-betul bawah setiap garisan plan
 const BR_=T_.BLOK;
 O.gbB=A(new THREE.Group());O.gbM=klip(mt.kon,0,-1,0);DW.forEach(([ax,p,,a,b])=>segi(ax,p,a-.1,b+.1,-.05,FL-.12,.2,O.gbM,O.gbB));
 O.gbP=A(new THREE.Group());DW.forEach(([ax,p,,a,b])=>{for(const s of[-.12,.12])segi(ax,p+s,a-.12,b+.12,-.03,FL-.1,.022,mt.ply,O.gbP)});
 O.ps=A(new THREE.Group());{const m=O.psM=klip(M(0xd8bd92,{bumpMap:cp(B2,[2,2]),bumpScale:6}),-1,0,0);BR_.forEach(([a,c,b,d])=>bx(b-a-.2,.1,d-c-.2,m,(a+b)/2,.02,(c+d)/2,O.ps))}
 // paip bawah lantai
 O.pG=A(new THREE.Group());const pvc=M(0xe9e4d6,{roughness:.45}),bir=M(0x1f86d6,{roughness:.4,emissive:0x0b5a9e}),yb=.14;O.pk=laluan(T_.PAIP_BUANGAN,.062,pvc,O.pG);
 O.pb=laluan(T_.PAIP_AIR,.028,bir,O.pG);
 // plastik, BRC, konkrit lantai (sapuan dari kiri ke kanan)
 const lap=(m,y,h,e=0,g=S)=>BR_.map(([a,c,b,d])=>bx(b-a+e,h,d-c+e,m,(a+b)/2,y,(c+d)/2,g));
 O.poM=klip(M(0x2b63a8,{roughness:.3,bumpMap:B1,bumpScale:7}),-1,0,0);met.push(O.poM);O.po=A(new THREE.Group());lap(O.poM,FL-.115,.008,.02,O.po);
 O.brM=klip(mt.kar,-1,0,0);O.br=A(new THREE.Group());BR_.forEach(([a,c,b,d])=>{const n=Math.round((b-a)/.2),k=Math.round((d-c)/.2);let g=new THREE.CylinderGeometry(.011,.011,d-c-.1,5);g.rotateX(PI/2);inst(g,O.brM,n,O.br).isi((i,q)=>q.position.set(a+(i+.5)*(b-a)/n,FL-.07,(c+d)/2));g=new THREE.CylinderGeometry(.011,.011,b-a-.1,5);g.rotateZ(PI/2);inst(g,O.brM,k,O.br).isi((i,q)=>q.position.set((a+b)/2,FL-.055,c+(i+.5)*(d-c)/k))});
 O.pa=A(new THREE.Group());DW.forEach(([ax,p,s,a,b])=>s&&segi(ax,p+s*.125,a-.1,b+.1,0,FL+.03,.025,mt.ply,O.pa));
 O.ksM=klip(mt.kon,-1,0,0);O.ks=A(new THREE.Group());lap(O.ksM,FL-.06,.118,.2,O.ks);
 // tiang dan rasuk atas
 O.tr=A(new THREE.Group());O.tb=A(new THREE.Group());O.fw=A(new THREE.Group());O.krM=klip(mt.kar,0,-1,0);O.ktM=klip(mt.kon,0,-1,0);O.kfM=klip(mt.ply,0,-1,0);
 const TX=T_.TIANG,TK_=T_.TIANG_ANJUNG;
 for(const[x,z,w=.15]of[...TX,...TK_]){const y0=w>.2?0:FL,h=WT-.2-y0;bx(w,h,w,O.ktM,x,y0+h/2,z,O.tb);for(const s of[-1,1]){bx(w+.06,h-.05,.02,O.kfM,x,y0+h/2,z+s*(w/2+.02),O.fw);bx(.02,h-.05,w+.06,O.kfM,x+s*(w/2+.02),y0+h/2,z,O.fw);for(const y of[.5,1.4,2.3]){bx(w+.2,.07,.05,O.kfM,x,y0+y,z+s*(w/2+.055),O.fw);bx(.05,.07,w+.2,O.kfM,x+s*(w/2+.055),y0+y,z,O.fw)}for(const q of[-1,1])rod(P(x+s*w*.33,y0,z+q*w*.33),P(x+s*w*.33,WT+.3,z+q*w*.33),.011,O.krM,O.tr)}for(let i=0;i<19;i++)bx(w*.76,.01,w*.76,O.krM,x,y0+.1+i*.18,z,O.tr)}
 O.rs=[];const rs=(ax,p,a,b,t=.15)=>{const o=segi(ax,p,a-.07,b+.07,WT-.28,WT-.005,t,mt.kon,S);O.rs.push(o)};DW.forEach(([ax,p,,a,b])=>rs(ax,p,a,b));T_.RASUK_ANJUNG.forEach(q=>rs(...q));O.rs.forEach((o,i)=>o.o=o.position.z*.05-o.position.x*.03);
 // bata satu per satu
 const BR=[],bh=.082,bl_=.235,rows=Math.floor(HR/bh);DW.forEach(([ax,p,,a,b,o],wi)=>{for(let r=0;r<rows;r++){const y=r*bh+bh/2,of=(r%2)*bl_/2;for(let u=a+.17+of;u<b-.13;u+=bl_){if(o.some(q=>u>q[0]-.09&&u<q[1]+.09&&y>q[2]&&y<q[3]))continue;BR.push([ax=='z'?p:u,FL+y,ax=='z'?u:p,ax=='z'?1:0,r+(u-a)/(b-a)*.9+wi%5*.35])}}});O.BR=BR;O.bi=inst(new THREE.BoxGeometry(.224,.072,.104),M(0xffffff,{bumpMap:B1,bumpScale:3}),BR.length);BR.forEach((b,i)=>O.bi.setColorAt(i,col(0xa4543a).lerp(col(rnd(i)>.5?0xbd7552:0x84402c),rnd(i*2.2)*.8).multiplyScalar(.85+.3*rnd(i*.3))));O.NB=rows+3;
 O.moM=klip(mt.mor,0,-1,0);O.mo=A(new THREE.Group());lapis(.088,O.moM,O.mo);
 // wayar dan paip dalam alur dinding. Lapisan simen kemudian menutupnya
 O.wy=A(new THREE.Group());const jng=M(0xff7a1a,{roughness:.45,emissive:0x5a2200}),f=.062,yt=WT+.02;const W_=[],K_x=(x,z,nx,nz,y)=>W_.push([[T_.FIUS[0],yt,T_.FIUS[1]],[T_.FIUS[0],yt,z],[x,yt,z],[x+nx*f,yt,z+nz*f],[x+nx*f,FL+y,z+nz*f]]);
 // [x,z,arah muka dinding,tinggi]
 const TT_=T_.SUIS;TT_.forEach(q=>K_x(...q));O.wyf=laluan(W_,.017,jng,O.wy);
 O.kt2=A(new THREE.Group());TT_.forEach(([x,z,nx,nz,y])=>{const a=nx!=0;bx(a?.05:.15,.11,a?.15:.05,M(0xf3f1ea,{roughness:.5}),x+nx*.068,FL+y-.03,z+nz*.068,O.kt2)});
 O.pa2=A(new THREE.Group());O.paf=laluan(T_.PAIP_DINDING,.018,bir,O.pa2);
 // simen dan cat
 O.leM=klip(mt.lepa,0,-1,0);O.le=A(new THREE.Group());lapis(.152,O.leM,O.le);O.caM=klip(catB,0,-1,0);O.ca=A(new THREE.Group());lapis(.166,O.caM,O.ca);
 O.cp=A(new THREE.Group());{const m=M(0x26323c,{roughness:.9});DW.forEach(([ax,p,,a,b])=>segi(ax,p,a-.084,b+.084,WT+.002,WT+.03,.17,m,O.cp));for(const[x,z,w]of TK_)bx(w+.1,.03,w+.1,m,x,WT+.015,z,O.cp)}
 luar();tambah();dalam();await bumbungF();
 // lampu senja
 O.lm=[];const LP=(x,y,z,k,d)=>{const l=new THREE.PointLight(0xffb566,0,d,1.7);l.position.set(x,y,z);l.k=k;l.visible=false;A(l);O.lm.push(l)};T_.LAMPU.forEach(q=>LP(...q));
 O.dlt=[];for(const[x,y,z]of T_.LAMPU_ANJUNG.map(q=>[q[0],WT-.06,q[1]])){const m=new THREE.Mesh(new THREE.CircleGeometry(.07,16),new THREE.MeshBasicMaterial({color:0xffffff}));m.rotation.x=PI/2;m.position.set(x,y,z);O.B.add(m);O.dlt.push(m)}
 // pantulan langit untuk kaca dan besi
 const pm=new THREE.PMREMGenerator(R),es=new THREE.Scene(),k2=sky.clone();es.add(k2);const gg=new THREE.Mesh(new THREE.CircleGeometry(280,32),new THREE.MeshBasicMaterial({color:0x4a4a38}));gg.rotation.x=-PI/2;gg.position.y=-3;es.add(gg);k2.material=sky.material;for(const[n,d,s]of[['siang',0,P(-.5,.7,.5)],['senja',1,P(-.8,.10,-.6)]]){sky.material.uniforms.d.value=d;sky.material.uniforms.s.value.copy(s);env[n]=pm.fromScene(es,0,.1,400).texture}

}
// ---- kemasan luar: plinth, tingkap, panel, anjung
function luar(){
 const ast=O;O.pl=A(new THREE.Group());DW.forEach(([ax,p,s,a,b])=>s&&segi(ax,p+s*.02,a-.09,b+.09,0,.32,.16,plin,O.pl));
 const LT=M(0x8d8377,{roughness:.5});
 O.tk=[];DW.forEach(([ax,p,s,,,o])=>{if(!s)return;o.forEach(q=>{const g=A(new THREE.Group());g.d=ax=='x'?[0,s]:[s,0];O.R=g;tingkap(ax,p,s,q);O.tk.push(g)})});
 // panel hiasan luar
 O.pn=[];for(const d of[[0,1],[1,0],[-1,0],[0,-1]]){const L_=T_.PANEL.filter(q=>d[q[0]=='x'?1:0]===q[2]);if(!L_.length)continue;const g=A(new THREE.Group());g.d=d;O.R=g;for(const[ax,p,s,u0,u1,y0,y1,j,r=.4,l=1,k=1]of L_)panel(ax,p,s,u0,u1,FL+y0,FL+y1,j=='batu'?bat:j=='pintu'?cok:gl,r,l,k);O.pn.push(g)}
 // anjung dan beranda siap
 O.AN=O.R=A(new THREE.Group());for(const a of T_.ANJUNG){const[u0,u1,v0,v1]=a.lokal,s=v1>v0?1:-1,z=a.ax=='z',W=(u,v)=>z?[v,u]:[u,v],ku=(du,h,dv,m,u,y,v)=>{const[x,q]=W(u,v);z?bx(dv,h,du,m,x,y,q,O.R):bx(du,h,dv,m,x,y,q,O.R)},w=a.tiang,vl=v1-s*w/2,D_=Math.abs(v1-v0);
  for(const u of[u0+w/2,u1-w/2]){const[x,q]=W(u,vl);tiang(x,q,w,0);ku(.26,.6,D_-w,CM(),u,WT-.3,(v0+vl-s*w/2)/2);const n=Math.round((D_-w)/.12),e=u<(u0+u1)/2?-.13:.13;for(const y of[2.75,3.1])ku(.06,.05,D_-w,mt.hit,u+e,y,(v0+vl-s*w/2)/2);for(let i=0;i<n;i++)ku(.035,.42+(i%2)*.07,.055,mt.hit,u+e,2.92,v0+s*(.06+i*.12))}
  const l=u1-u0-2*w,m=(u0+u1)/2,n=Math.round(l/.12);ku(u1-u0-.2,.55,.3,CM(),m,WT-.275,v1-s*.11);for(const y of[2.9,3.28])ku(l,.05,.06,mt.hit,m,y,v1-s*.11);for(let i=0;i<=n;i++)ku(.055,.46+(i%2)*.07,.035,mt.hit,m-l/2+i*l/n,3.07,v1-s*.11)}
{const mp=new Map();O.anP=[];O.AN.traverse(o=>{if(!o.isMesh)return;if(!mp.has(o.material)){const q=klip(o.material,0,-1,0);mp.set(o.material,q);O.anP.push(q)}o.material=mp.get(o.material)})}
 O.lp=O.R=A(new THREE.Group());const siL=gali(sim.clone(),0);{const n=LK.length;let A_=0;LK.forEach((p,i)=>{const q=LK[(i+1)%n];A_+=p[0]*q[1]-q[0]*p[1]});const s=Math.sign(A_),nr=(p,q)=>{const x=q[0]-p[0],y=q[1]-p[1],l=Math.hypot(x,y);return[s*y/l,-s*x/l]},f=new THREE.Shape(LK.map((p,i)=>{const a=nr(LK[(i+n-1)%n],p),b=nr(p,LK[(i+1)%n]);return new THREE.Vector2(p[0]-(a[0]+b[0])*.2,p[1]-(a[1]+b[1])*.2)})),g=new THREE.ExtrudeGeometry(f,{depth:.1,bevelEnabled:false}),u=g.attributes.uv;for(let i=0;i<u.count;i++)u.setXY(i,u.getX(i)*.5,u.getY(i)*.5);g.rotateX(PI/2);const o=new THREE.Mesh(g,siL);o.position.y=.116;o.castShadow=o.receiveShadow=true;O.R.add(o)}
 for(const[x0,z0,x1,z1,y=.115]of T_.LANTAI_LUAR)bx(x1-x0,y+.02,z1-z0,y>.15?mt.kon:siL,(x0+x1)/2,(y-.02)/2,(z0+z1)/2,O.R);
 // siling: ikut bumbung bila diangkat
 O.B=A(new THREE.Group());O.sl=new THREE.Group();O.B.add(O.sl);for(const[x0,z0,x1,z1]of T_.SILING)bx(x1-x0,.04,z1-z0,pth,(x0+x1)/2,WT+.02,(z0+z1)/2,O.sl)}
// ---- lantai, pintu dalam, perabot: ikut tetapan
function dalam(){
 const G=O.dl=A(new THREE.Group());
 const ubin=(c,g,n)=>M(0xffffff,{roughness:.35,map:kanv(512,512,(q,W)=>{q.fillStyle=g;q.fillRect(0,0,W,W);const s=W/n;for(let i=0;i<n;i++)for(let j=0;j<n;j++){q.fillStyle='#'+col(c).multiplyScalar(.95+.07*rnd(i*7+j)).getHexString();q.fillRect(i*s+2,j*s+2,s-4,s-4)}})}),kl=M(0xffffff,{roughness:.55,map:kanv(1024,1024,(q,W)=>{for(let r=0;r<8;r++){for(let i=-1;i<3;i++){const c=col(0xc79a68).multiplyScalar(.86+.24*rnd(r*5+i*3));q.fillStyle='#'+c.getHexString();const x=i*460+(r%3)*150;q.fillRect(x+1,r*128+1,458,126);q.globalAlpha=.10;q.fillStyle='#5a3a1c';for(let k=0;k<14;k++)q.fillRect(x+rnd(k+r*9+i)*200,r*128+rnd(k*3+r)*122,120+rnd(k)*220,1.6);q.globalAlpha=1}}})});
 const u1=ubin(0xe9e4da,'#c9c3b7',3),u2=ubin(0xb9cbd3,'#93a7b0',6),lt=([a,c,b,d],m,y)=>bx(b-a-.16,.02,d-c-.16,m,(a+b)/2,FL+y,(c+d)/2,G);
 T_.BLOK.forEach((b,i)=>lt([b[0]-.08,b[1]-.08,b[2]+.08,b[3]+.08],u1,.008+i*.0004));T_.BILIK.forEach(b=>{if(b.jenis!='lain')b.kotak.forEach((k,i)=>lt(k,b.jenis=='air'?u2:kl,.0125+i*.0004))});
 DW.forEach(([ax,p,s,,,o])=>o.forEach(q=>{if(q[4]!='d')return;const[u0,u1,,,,sw,e]=q,h=e>0?u0:u1,w=u1-u0,y0=FL+.02,y1=FL+2.4;for(const[a,b]of[[u0-.05,u0+.02],[u1-.02,u1+.05]])segi(ax,p,a,b,y0,y1+.05,.2,pth,G);segi(ax,p,u0-.05,u1+.05,y1,y1+.06,.2,pth,G);const hh=h+e*.03;ax=='x'?segi('z',hh,Math.min(p,p+sw*w),Math.max(p,p+sw*w),y0,y1-.02,.045,kay,G):segi('x',hh,Math.min(p,p+sw*w),Math.max(p,p+sw*w),y0,y1-.02,.045,kay,G)}));
 const w1=M(0xb98a5a,{roughness:.55}),pt=M(0xf4f1ea,{roughness:.55}),kn=M(0xf6f2ea,{roughness:.95}),KN=[0x6f8f7c,0x7f9bb3,0xc98f56,0xb0788a].map(c=>M(c,{roughness:.95})),kr=M(0xd9cdb9,{roughness:.95}),gp=M(0x2f3438,{roughness:.5}),pc=M(0xfbfaf6,{roughness:.18}),br=M(0x3c4146,{roughness:.35});let nk=0;
 // setiap perabot dibina dalam kotak sendiri: w = lebar, d = dalam, belakang dia pada z negatif. arah = sisi yang kena dinding
 for(const[j,x0,z0,x1,z1,arah='atas']of T_.PERABOT){const g=new THREE.Group(),r={atas:0,kiri:1,bawah:2,kanan:3}[arah],w=r%2?z1-z0:x1-x0,d=r%2?x1-x0:z1-z0,W=w/2,Q=d/2;g.position.set((x0+x1)/2,FL+.022,(z0+z1)/2);g.rotation.y=r*PI/2;G.add(g);
  const F=(a,b,u,v,h,m,y=0,q=.05)=>rb(u-a,h,v-b,q,m,(a+u)/2,y,(b+v)/2,g),B_=(a,b,c,m,x,y,z)=>bx(a,b,c,m,x,y,z,g);
  if(j=='katil'){const s=KN[nk++%4],n=w>1.2?2:1;F(-W,-Q,W,Q,.26,w1);F(-W+.04,-Q+.04,W-.04,Q-.04,.22,kn,.26,.09);F(-W-.05,-Q-.07,W+.05,-Q+.02,1.0,w1);F(-W,-Q+.78,W,Q+.01,.1,s,.42,.09);for(let i=0;i<n;i++)F(-W+i*w/n+.1,-Q+.12,-W+(i+1)*w/n-.1,-Q+.56,.16,kn,.47,.12)}
  else if(j=='almari'){F(-W,-Q,W,Q,2.2,pt,0,.02);const n=Math.max(2,Math.round(w/.7));for(let i=1;i<n;i++)B_(.014,2.1,.012,gp,-W+i*w/n,1.1,Q+.008)}
  else if(j=='meja')F(-W,-Q,W,Q,.74,w1);else if(j=='meja_kopi')F(-W,-Q,W,Q,.36,w1,0,.06);else if(j=='meja_sisi')F(-W,-Q,W,Q,.5,w1);else if(j=='karpet')F(-W,-Q,W,Q,.02,kr,0,.05);
  else if(j=='sofa'){const s=KN[0],n=Math.max(1,Math.round((w-.5)/.65));F(-W,-Q,W,Q,.38,s,.06,.09);F(-W,-Q,W,-Q+.27,.78,s,.06,.09);for(const a of[-1,1])F(a<0?-W-.04:W-.2,-Q,a<0?-W+.2:W+.04,Q,.58,s,.06,.08);for(let i=0;i<n;i++){const u=(w-.44)/n;F(-W+.22+i*u,-Q+.28,-W+.22+(i+1)*u-.02,Q-.02,.15,s,.43,.07)}F(-W+.25,-Q+.25,-W+.65,-Q+.53,.4,KN[2],.52,.1)}
  else if(j=='tv'){F(-W,-Q,W,Q,.48,w1);B_(w*.63,.78,.05,br,0,1.18,-Q+.03)}
  else if(j=='meja_makan'){F(-W,-Q,W,Q,.05,w1,.7,.06);for(const a of[-1,1])for(const b of[-1,1])B_(.07,.7,.07,w1,a*(W-.13),.34,b*(Q-.13));const n=Math.max(1,Math.round(w/.85));for(let i=0;i<n;i++)for(const b of[-1,1]){const x=-W+(i+.5)*w/n,z=b*(Q+.25);F(x-.21,z-.2,x+.21,z+.2,.07,kr,.42,.06);F(x-.21,z+b*.19-.03,x+.21,z+b*.19+.03,.5,w1,.46,.03);for(const u of[-.17,.17])for(const v of[-.16,.16])B_(.035,.42,.035,w1,x+u,.2,z+v)}}
  else if(j=='kabinet'){F(-W,-Q,W,Q,.84,pt,0,.02);F(-W-.03,-Q-.02,W+.03,Q+.03,.05,br,.84,.02);F(-W+.45,-Q+.14,-W+1.0,Q-.12,.03,mt.pip,.875,.05);rod(P(-W+.72,.88,-Q+.06),P(-W+.72,1.16,-Q+.06),.018,mt.pip,g);rod(P(-W+.72,1.16,-Q+.06),P(-W+.72,1.16,-Q+.26),.018,mt.pip,g);if(w>1.6){F(W-.77,-Q+.14,W-.12,Q-.1,.02,gp,.89,.03);for(const x of[-.59,-.3]){const c=new THREE.Mesh(new THREE.TorusGeometry(.085,.014,8,24),mt.pip);c.rotation.x=PI/2;c.position.set(W+x,.92,.02);g.add(c)}}}
  else if(j=='peti_ais')F(-W,-Q,W,Q,1.75,mt.pip,0,.05);
  else if(j=='tandas'){F(-.2,-Q,.2,-Q+.2,.8,pc,0,.05);F(-.19,-Q+.16,.19,-Q+.74,.4,pc,0,.17);F(-.2,-Q+.2,.2,-Q+.75,.05,pc,.4,.18)}
  else if(j=='sinki'){F(-W,-Q,W,Q,.18,pc,.66,.08);B_(.12,.66,.12,pc,0,.32,0)}
  else if(j=='pokok'){F(-.2,-.2,.2,.2,.4,pt,0,.18);const n=900,q=inst(new THREE.PlaneGeometry(1,1),M(0xffffff,{map:O._ld,alphaTest:.5,side:2}),n,g);q.isi((i,d)=>{const a=rnd(i)*6.28,w=rnd(i+.4)*2-1,r=.34*(.5+.5*rnd(i+.2));d.position.set(cos(a)*r*Math.sqrt(1-w*w),.93+w*r*1.3,sin(a)*r*Math.sqrt(1-w*w));d.rotation.set(rnd(i+1)*6,rnd(i+2)*6,0);d.scale.setScalar(.16)});for(let i=0;i<n;i++)q.setColorAt(i,col(0x4f7a2f).multiplyScalar(.6+.7*rnd(i)))}
  else throw new Error('Perabot tak dikenali: '+j)}
}
// ---- bumbung berperingkat: kekuda, penebat, genting, papan tepi
async function bumbungF(){

 const g=new THREE.PlaneGeometry(.3,.4,10,1);g.rotateX(-PI/2);{const p=g.attributes.position;for(let i=0;i<p.count;i++){const u=p.getX(i)/.3+.5;p.setY(i,.05*Math.pow(sin(u*PI*2)*.5+.5,1.4)+(p.getZ(i)>0?.035:0))}g.computeVertexNormals();const c=[];for(let i=0;i<p.count;i++){const u=p.getX(i)/.3+.5,k=(.5+.5*Math.pow(sin(u*PI*2)*.5+.5,.8))*(p.getZ(i)>0?.45:1.1);c.push(k,k,k)}g.setAttribute('color',new THREE.Float32BufferAttribute(c,3))}
 const cap=new THREE.CylinderGeometry(.11,.11,.4,12,1,true,-PI/2,PI);cap.rotateZ(PI/2);cap.rotateX(PI);
 const gm=M(0xffffff,{roughness:.8,side:2,vertexColors:true}),cm=M(0x3a3e44,{roughness:.6,side:2});
 O.TL=[];O.CPS=[];O.GF=[];O.kk=[];O.shM=[];O.shG=[];O.foM=[];O.pF=[];const FB=new THREE.Group();O.B.add(FB);O.GF.push(FB);let nk=0;for(const r of RF){const G=new THREE.Group(),GF=new THREE.Group();O.B.add(G);G.add(GF);O.GF.push(GF);if(r.ax=='z'){G.rotation.y=PI/2;G.position.x=r.c}else G.position.z=r.c;
  const a=r.ax=='z'?-r.b:r.a,b=r.ax=='z'?-r.a:r.b,W=(x,z)=>r.ax=='z'?[r.c+z,-x]:[x,r.c+z],SL=r.w/cos(AN),TL=[],nx=Math.round((b-a)/.285),ny=Math.round(SL/.36);
  for(const s of[1,-1])for(let j=0;j<ny;j++)for(let i=0;i<nx;i++){const x=a+(i+.5)*(b-a)/nx,z=s*r.w*(1-(j+.5)/ny),q=W(x,z);if(!tutup(r,q[0],q[1]))TL.push([x,z,s,(j+.5)/ny])}
  const T=inst(g,gm,TL.length,G);O.TL.push({T,f:kk=>T.isi((i,d)=>{const[x,z,s,u]=TL[i],q0=u*.8+(x-a)/(b-a)*.14,g_=cl((kk-q0)/.06),e=1-g_;if(g_<=0){d.scale.setScalar(0);return}d.position.set(x,EY+.085+u*r.H+e*e*.5,z*1.012);d.rotation.set(AN,s<0?PI:0,0,'YXZ');d.scale.x=(b-a)/nx/.285})});TL.forEach((_,i)=>T.setColorAt(i,col(T_.WARNA.genting).multiplyScalar(.92+.16*rnd(i*1.9+r.c))));
  const kp=m=>{const q=klip(m,0,-1,0);if(r.potong){const f=new THREE.Plane(P(r.potong[0],0,r.potong[1]),r.potong[2]);O.pF.push([f,r.potong]);q.clippingPlanes=[q.pl,f]}O.shM.push(q);return q},sA=kp(pth),sB=kp(M(0xe3e8ec,{metalness:.55,roughness:.32}));O.foM.push(sB);met.push(sB);
  for(const s of[1,-1]){const m=bx(b-a,.05,SL,sA,0,0,0,G);m.position.set((a+b)/2,EY+r.H/2+.02,s*r.w/2);m.rotation.x=s*AN;const m2=bx(b-a-.02,.03,SL-.02,sB,0,0,0,G);m2.position.set((a+b)/2,EY+r.H/2+.062,s*r.w/2);m2.rotation.x=s*AN;O.shG.push(m,m2);
   for(let x=a;x<b-.01;x+=.25){const q=W(x+.125,s*(r.w-.02));if(!tutup(r,q[0],q[1],.0)){bx(.252,.2,.035,mt.hit,x+.125,EY-.01,s*(r.w+.03),GF)}else if(r.cucur&&s>0&&x>r.cucur[0]&&x<r.cucur[1])bx(.252,.2,.035,mt.hit,x+.125,EY-.01,r.w+.02,GF)}}
  {const bt_=(p,q,w=.05)=>{const v=q.clone().sub(p),o=bx(w,v.length(),.085,mt.gal,0,0,0,gk_);o.position.copy(p).addScaledVector(v,.5);o.quaternion.setFromUnitVectors(P(0,1,0),v.normalize())};let gk_;const n=Math.max(2,Math.round((b-a-.5)/1.15));for(let i=0;i<=n;i++){gk_=new THREE.Group();G.add(gk_);O.kk.push([gk_,nk++]);const x=a+.25+(b-a-.5)*i/n,w=r.w-.03,yb=WT+.09,yt=EY+r.H-.05;bt_(P(x,EY-.02,-w),P(x,yt,0));bt_(P(x,EY-.02,w),P(x,yt,0));bt_(P(x,yb,-r.h),P(x,yb,r.h));bt_(P(x,yb,0),P(x,yt,0));for(const s of[-1,1]){const q=.5,yy=EY+(1-q)*r.H-.05;bt_(P(x,yb,s*r.w*q*.98),P(x,yy,s*r.w*q));bt_(P(x,yb,0),P(x,yy,s*r.w*q))}}}
  const CP=[];for(let x=a+.2;x<b-.15;x+=.38){const q=W(x,0);if(!tutup(r,q[0],q[1],-.05)||r.rabung)CP.push(x)}const c=inst(cap,cm,CP.length,G);c.isi((i,d)=>{d.position.set(CP[i],EY+r.H+.05,0);d.rotation.x=PI});O.CPS.push([c,CP.length]);
  if(r.layar){const sh=new THREE.Shape();sh.moveTo(-.6,-.6*PT);sh.lineTo(.6,-.6*PT);sh.lineTo(0,0);const k=new THREE.Mesh(new THREE.ShapeGeometry(sh),M(0x3f4147,{side:2}));k.position.set(r.c,EY+r.H+.13,r.a-.03);k.scale.setScalar(1.15);FB.add(k)}
  if(r.tutup)for(const x of[r.a,r.b]){const y0=WT-EY,sh=new THREE.Shape();sh.moveTo(-(r.H-y0)/PT,0);sh.lineTo((r.H-y0)/PT,0);sh.lineTo(0,r.H-y0);const k=new THREE.Mesh(new THREE.ShapeGeometry(sh),M(0x55575c,{side:2}));k.rotation.y=PI/2;k.position.set(x+(x<0?-.01:.01),WT+.1,0);k.castShadow=k.receiveShadow=true;GF.add(k)}
  for(const[e,pl]of[[r.ea,'a'],[r.eb,'b']]){if(e===undefined)continue;const lx=r.ax=='z'?-e:e,ex=r.ax=='z'?(pl=='a'?b:a):(pl=='a'?a:b),o=Math.sign(ex-lx);
   for(const s of[1,-1]){const m=bx(.05,.27,SL+.12,mt.hit,0,0,0,GF);m.position.set(ex+o*.01,EY+r.H/2+.04,s*r.w/2);m.rotation.x=s*AN}
   const tri=(h,th,m,x,y0)=>{const s=new THREE.Shape();s.moveTo(-h,0);s.lineTo(h,0);s.lineTo(0,h*PT);const q=new THREE.ExtrudeGeometry(s,{depth:th,bevelEnabled:false});q.translate(0,0,-th/2);q.rotateY(PI/2);const k=new THREE.Mesh(q,m);k.position.set(x,y0,0);k.castShadow=k.receiveShadow=true;GF.add(k)};
   tri(r.h+.08,.16,CM(),lx,WT);const hh=r.h-.32,y0=WT+.1;tri(hh,.05,gl,lx+o*.1,y0);for(let y=.16;y<hh*PT-.1;y+=.16)bx(.006,.012,2*(hh-y/PT),glp,lx+o*.128,y0+y,0,GF);bx(.1,.12,2*r.h-.12,pth,lx+o*.08,WT+.02,0,GF);
   // tunjuk langit
   const K=[[0,.95],[.012,.9],[.028,.72],[.012,.6],[.055,.5],[.06,.44],[.022,.38],[.022,.28],[.07,.22],[.075,.14],[.035,.08],[.035,-.38],[.055,-.42],[.0,-.55]].map(p=>new THREE.Vector2(p[0],p[1]));const f=new THREE.Mesh(new THREE.LatheGeometry(K,14),mt.hit);f.position.set(ex+o*.03,EY+r.H+.1,0);f.scale.setScalar(r.h<1.7?.75:1);f.castShadow=true;GF.add(f)}
 }
}
// ---- dua ruang masa tambahan (3.4 saat): tangki septik selepas paip buangan, tangki air selepas kekuda.
// t = masa asal, s = masa penuh. KM ditulis dalam t, KT_ dalam s
const H1=23.9,H2=50.3,DH=3.4,Sx=t=>t+(t>H1?DH:0)+(t>H2?DH:0),Tx=s=>s<=H1?s:s<=H1+DH?H1:s<=H2+DH?s-DH:s<=H2+2*DH?H2:s-2*DH;
// ---- kamera: [saat, kedudukan, tempat dipandang, sudut kanta, bukaan]
const KM=T_.KAMERA;
const km=t=>{if(window.SUDUT)return[...window.SUDUT,0];let i=0;while(i<KM.length-2&&t>KM[i+1][0])i++;const a=KM[Math.max(0,i-1)],b=KM[i],c=KM[i+1],d=KM[Math.min(KM.length-1,i+2)],h=c[0]-b[0],u=cl((t-b[0])/h),r=[];for(let j=1;j<9;j++){const lim=(m,p,q)=>p*q<=0?0:Math.sign(m)*Math.min(Math.abs(m),3*Math.abs(p),3*Math.abs(q)),s=(c[j]-b[j])/h,s0=i?(b[j]-a[j])/(b[0]-a[0]):0,s1=i<KM.length-2?(d[j]-c[j])/(d[0]-c[0]):0,m0=i?lim((c[j]-a[j])/(c[0]-a[0]),s0,s)*h:0,m1=i<KM.length-2?lim((d[j]-b[j])/(d[0]-b[0]),s,s1)*h:0;r.push((2*u*u*u-3*u*u+1)*b[j]+(u*u*u-2*u*u+u)*m0+(-2*u*u*u+3*u*u)*c[j]+(u*u*u-u*u)*m1)}return r};
let SN=P(0,1,0),SK=1,DU=0,EX=1,AP=.035;
const vis=(o,b)=>{o.visible=b},drop=(o,a,b,t,h,akhir=1e9)=>{const k=OUT(a,b,t);o.visible=t>a&&t<akhir;o.position.y=(1-k)*h};
function pose(s){
 const t=Tx(s);poseT(s,t);AP=km(s)[7];DU=E(67.2,70.2,t);
 // matahari
 const T0=67,s0=(Math.min(t,T0)-7),az=L(.62-.55*sin(s0*.13),-1.25,E(67,69.2,t)),el=L(.80+.14*sin(s0*.17),.10,E(67,70.2,t));SN.set(sin(az)*cos(el),sin(el),cos(az)*cos(el)*L(1,.35,E(67,69.6,t))).normalize();
 sun.color.set(0xfff1dc).lerp(col(0xff8a42),E(67,69,t));sun.intensity=6.4*(1-E(68.6,70.6,t));SK=L(3.1,1.15,DU);dom.color.set(0xc9dcf4).lerp(col(0x7f93d6),DU);const hij=E(56.1,57.5,t);hem.intensity=L(L(L(.6,1.15,E(33,35.5,t)),.95,hij),.16,DU);hem.groundColor.set(0xa07c58).lerp(col(0x8f9470),hij);EX=L(L(1.12,1.08,E(7,9,t)),1.42,DU);
 sky.material.uniforms.s.value.copy(SN);sky.material.uniforms.d.value=E(67,69.8,t);sky.material.uniforms.t.value=t*.25;S.fog.color.set(0xb9cddb).lerp(col(0x5c5068),DU);S.fog.density=L(.0042,.0065,DU);for(const m of met){m.envMap=DU>.5?env.senja:env.siang;m.envMapIntensity=(m===mt.kaca?1.2:.9)*(DU>.5?L(.35,1,(DU-.5)*2):L(1,.35,DU*2))}
 // 1. plan atas meja, kemudian jadi tanah
 O.uK.value=E(6.2,8.6,t);vis(O.MJ,t<8.6);vis(O.BG,t>8.2);vis(O.r1,t>6);O.wb.forEach((g,i)=>{const w0=g.j?5.2:4.1+i*.25,k=E(w0,w0+.3,t)*(1-E(5.95,6.3,t));g.visible=k>.001;g.children.forEach(o=>{o.material.color.set(0xffffff).lerp(col(g.j?0x7cc6f0:0xffc83a),k*.75)})});{const b=t<6.5;if(O.cs!==b){O.cs=b;O.MJ.traverse(o=>{if(o.isMesh)o.castShadow=b})}}
 vis(O.kp,t>6&&t<22.2);drop(O.pc,7.6,8.7,t,-1.1,11.7);if(t>11)O.pc.position.y=-1.6*E(11,11.6,t);O.pcL.forEach(([o,l],i)=>{const k=E(8.6+i*.1,9.5+i*.1,t);o.scale.y=Math.max(k,.001);o.visible=k>0});vis(O.bt,t<56.3);
 // 2. keratan tanah, lubang, besi, konkrit
 const pk=E(11.2,12.5,t)*(1-E(18.9,19.9,t)),pw=E(10.8,11.8,t)*(1-E(19.4,20.4,t)),pit=pw>.0005;uPit.value.w=ZF+9.4*pw;vis(O.kt,pit);vis(O.lt,pit);O.lt.position.y=-.35-2.24*pk;O.sp.forEach(o=>vis(o,pit));O.kt.position.z=ZF;
 const dg=E(12.3,13.9,t)*DP_,bf=E(17.6,18.7,t);uLb.value.forEach((v,i)=>{const d=E(12.3+(i%4)*.12+(i>3?.3:0),13.6+(i%4)*.12+(i>3?.3:0),t)*DP_;v.z=t<18.75&&d>.05?d:0;O.lb[i].visible=v.z>0;O.lb[i].scale.y=Math.max(.01,Math.min(d,DP_*(1-bf)))});uYb.value=t<17.6?-9:L(-DP_,.1,bf);O.tm.visible=t>12.6&&t<18.7;O.tm.scale.y=E(12.6,14,t)*(1-bf)+.001;
 drop(O.bt1,13.9,15.0,t,3.2,29.2);O.ks1.visible=t>15.3;O.kpM.pl.constant=L(-DP_,.02,E(15.3,17.2,t));
 const sx=(a,b)=>L(T_.TEPI[0]-.3,T_.TEPI[2]+.3,E(a,b,t));
 // 3. rasuk bawah, paip, plastik, besi lantai, konkrit
 vis(O.gbP,t>20.2&&t<21.9);O.gbP.position.y=-.35*(1-OUT(20.2,20.8,t))-.35*E(21.5,21.9,t);vis(O.gbB,t>20.7);O.gbM.pl.constant=L(-.05,FL,E(20.7,21.6,t));O.ps.visible=t>21.4;O.psM.pl.constant=sx(21.4,22.4);
 O.pG.visible=t>22.2&&t<53;if(O.pG.visible){O.pk(E(22.3,23.9,t));O.pb(E(23.5,24.7,t))}
 vis(O.po,t>25&&t<28.6);O.poM.pl.constant=sx(25,25.9);vis(O.br,t>25.6&&t<28.6);O.brM.pl.constant=sx(25.6,26.5);drop(O.pa,25.6,26.2,t,-.4,29);vis(O.ks,t>26.6);O.ksM.pl.constant=sx(26.6,28.1);
 // 4. tiang dan rasuk
 vis(O.tr,t>28.2&&t<45);O.krM.pl.constant=L(0,WT+.35,E(28.2,29.2,t));vis(O.fw,t>29&&t<31.8);O.kfM.pl.constant=L(0,WT,E(29,29.9,t))-E(31,31.8,t)*(WT+.1);vis(O.tb,t>29.6&&t<56.4);O.ktM.pl.constant=L(0,WT,E(29.6,30.8,t));
 O.rs.forEach((o,i)=>{const a=31.3+((i*7)%O.rs.length)*.035,k=OUT(a,a+.6,t);o.visible=t>a&&t<56.4;o.position.y=WT-.1425+(1-k)*1.6});
 // 5. bata
 const bk=LN(33,38.8,t)*O.NB;vis(O.bi,t>33&&t<49);if(O.bi.visible&&O.bl!==bk){O.bl=bk;O.bi.isi((i,d)=>{const b=O.BR[i],k=cl((bk-b[4])*1.6);if(k<=0){d.scale.setScalar(0);return}d.position.set(b[0],b[1]+(1-k)*(1-k)*.22,b[2]);d.rotation.y=b[3]*PI/2+(rnd(i)-.5)*.012})}
 vis(O.mo,t>33&&t<49);O.moM.pl.constant=FL+Math.max(0,Math.min(bk-1.6,40))*.082+(t>38.6?.4:0);
 // 6. wayar, paip, plaster
 vis(O.wy,t>41&&t<51.4);if(O.wy.visible)O.wyf(E(41.2,43.4,t));O.kt2.visible=t>42.9;vis(O.pa2,t>42.4&&t<49);if(O.pa2.visible)O.paf(E(42.6,44.2,t));
 vis(O.le,t>45.6&&t<56);O.leM.pl.constant=FL+E(45.6,47.4,t)*3.65;
 // 7. bumbung
 O.kk.forEach(([g,i])=>{const a=48+i*.055,k=OUT(a,a+.7,t);g.visible=t>a&&t<54.1;g.position.y=(1-k)*5;g.rotation.x=(1-k)*.16});
 const fo=E(50.3,51.7,t),lif=E(57.7,60.3,t)*(1-E(64.7,67.1,t)),RY=lif*7,RZ=-34*Math.pow(lif,1.5);O.B.position.set(0,RY,RZ);O.B.visible=lif<.995;O.shM.forEach(m=>{m.pl.constant=t>52?99:L(EY-.12,EY+2.2,fo)});O.shG.forEach(o=>o.visible=t>50.3);O.pF.forEach(([f,p])=>f.constant=p[2]-p[1]*RZ);O.foM.forEach(m=>{const k=E(54,54.6,t);m.color.set(0xe3e8ec).lerp(col(0x2c2f34),k);m.metalness=.55*(1-k);m.roughness=L(.32,.95,k)});
 const gk=LN(51.6,54.2,t);O.TL.forEach(q=>{q.T.visible=gk>0;if(gk>0&&q.k!==gk){q.k=gk;q.f(gk)}});const ck=E(54,54.7,t);O.CPS.forEach(([c,n])=>{c.visible=ck>0;c.count=Math.max(1,Math.round(n*ck))});O.GF.forEach(g=>drop(g,53.1,54.1,t,3.2));vis(O.sl,t>52);
 // 8. cat, tingkap, panel, anjung, laman
 vis(O.ca,t>53);O.caM.pl.constant=FL-.03+E(53,54.9,t)*3.65;vis(O.pl,t>53);O.tk.forEach((g,i)=>{const a=54.7+i*.045,k=OUT(a,a+.6,t);g.visible=t>a;g.position.set(g.d[0]*(1-k)*1.4,0,g.d[1]*(1-k)*1.4)});O.pn.forEach((g,i)=>{const a=55.2+i*.1,k=OUT(a,a+.6,t);g.visible=t>a;g.position.set(g.d[0]*(1-k)*1.1,0,g.d[1]*(1-k)*1.1)});
 vis(O.AN,t>53.2);O.anP.forEach(q=>q.pl.constant=t>55.2?99:E(53.2,54.9,t)*(WT+.4));vis(O.dl,t>52.4);vis(O.lp,t>55.9);O.lp.position.y=-.2*(1-OUT(55.9,56.6,t));vis(O.cp,lif>.02);
 const rg=E(56.2,57.6,t);vis(O.r2,rg>0);O.r2.tb.value=rg;vis(O.lw,rg>0);O.lw.material.opacity=rg;vis(O.pg,rg>0);if(rg>0&&O.pq!==rg){O.pq=rg;O.pgf(rg)}
 const nl=E(69.2,70.6,t);O.lm.forEach(l=>{l.intensity=l.k*nl;l.visible=nl>0});O.dlt.forEach(m=>{m.visible=t>56;m.material.color.setRGB(L(.6,9,nl),L(.6,6,nl),L(.55,3.2,nl))});
}
// ---- tulisan. [mula, habis, titik 3D, kotak x, kotak y, nama, fungsi]
const LB_=T_.LABEL,NB_=T_.BILIK.map(b=>[b.nama.replace('|','<br>'),...b.label]);
const q$=s=>document.querySelector(s);const nmE=NB_.map(n=>{const e=document.createElement('div');e.className='nb';e.innerHTML=n[0];q$('#nbs').appendChild(e);return e});
function teksnya(s_){const t=Tx(s_),k=km(s_);C.clearViewOffset();C.fov=k[6];C.position.set(k[0],k[1],k[2]);C.lookAt(k[3],k[4],k[5]);C.updateProjectionMatrix();C.updateMatrixWorld();const pr=p=>{V.set(...p).project(C);return[(V.x+1)*VW/2,(1-V.y)*VH/2]};
 const l=LB_.find(l=>s_>=l[0]&&s_<l[1]),o=l?Math.min(E(l[0],l[0]+.3,s_),1-E(l[1]-.22,l[1],s_)):0;q$('#kad').style.opacity=o;q$('#gr').style.opacity=o;if(l){q$('#kn').textContent=l[5];q$('#kf').textContent=l[6];const e=q$('#kad');e.style.left=l[3]+'px';e.style.top=(l[4]+(1-OUT(l[0],l[0]+.4,s_))*14)+'px';const w=e.offsetWidth,[x,y]=pr(l[2]),cx=cl(x,l[3]+26,l[3]+w-26),cy=y<l[4]?l[4]:l[4]+e.offsetHeight,g=E(l[0]+.1,l[0]+.5,s_);q$('#gp').setAttribute('d',`M${cx} ${cy}L${L(cx,x,g)} ${L(cy,y,g)}`);q$('#gt').setAttribute('cx',x);q$('#gt').setAttribute('cy',y);q$('#gt').setAttribute('r',6*g)}
 NB_.forEach((n,i)=>{const a=t<50?36.2+i*.22:60.8+i*.2,z=t<50?41.0:64.5,v=Math.min(E(a,a+.3,t),1-E(z,z+.3,t)),e=nmE[i];e.style.opacity=v;if(v>0){const[x,y]=pr([n[1],FL+(t<50?.4:.8),n[2]]);e.style.transform=`translate(${x}px,${y}px) translate(-50%,-50%) scale(${.86+.14*OUT(a,a+.35,t)})`}});
 {const v=Math.min(E(2.4,2.8,t),1-E(5.9,6.2,t));q$('#kb').style.opacity=v;q$('#kb').style.transform=`translate(-50%,${(1-OUT(2.4,2.9,t))*18}px)`;q$('#b1').style.opacity=1;const h=E(4.0,4.4,t);q$('#b2').style.opacity=h;q$('#b2').style.height=32*h+'px'}
 {const a=OUT(70.8,71.6,t);q$('#lg').style.opacity=a;q$('#lg').style.transform=`translate(-50%,${(1-a)*24}px)`;const b=OUT(71.8,72.4,t);q$('#ct').style.opacity=b;q$('#ct').style.transform=`translate(-50%,${(1-b)*24}px)`}}
let draw;
const kamera=(t,i,n)=>{const k=km(t);if(C.fov!==k[6]){C.fov=k[6]}C.position.set(k[0],k[1],k[2]);V.set(k[3],k[4],k[5]);const j=(i*7)%n,r=Math.sqrt((j+.5)/n)*AP,a=j*2.39996;C.lookAt(V);C.updateMatrixWorld();const u=P().setFromMatrixColumn(C.matrixWorld,0),w=P().setFromMatrixColumn(C.matrixWorld,1);C.position.addScaledVector(u,cos(a)*r).addScaledVector(w,sin(a)*r);C.lookAt(V);C.setViewOffset(PW,PH,((i*.7549)%1)-.5,((i*.5698)%1)-.5,PW,PH)};
// ---- kumpul sampel
const rt=(o={})=>new THREE.WebGLRenderTarget(PW,PH,{type:THREE.HalfFloatType,...o}),RA=rt(),RB=rt({type:THREE.FloatType,depthBuffer:false}),RM=rt({depthBuffer:false,generateMipmaps:true,minFilter:THREE.LinearMipmapLinearFilter}),qs=new THREE.Scene(),qc=new THREE.OrthographicCamera(-1,1,1,-1,0,1),qm=new THREE.Mesh(new THREE.PlaneGeometry(2,2));qs.add(qm);const vs='varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}';
const mAdd=new THREE.ShaderMaterial({vertexShader:vs,fragmentShader:'uniform sampler2D t;uniform float k;varying vec2 v;void main(){gl_FragColor=vec4(min(texture2D(t,v).rgb,vec3(12.))*k,1.);}',uniforms:{t:{value:RA.texture},k:{value:1/N}},blending:THREE.CustomBlending,blendSrc:THREE.OneFactor,blendDst:THREE.OneFactor,depthTest:false,depthWrite:false}),mCp=new THREE.ShaderMaterial({vertexShader:vs,fragmentShader:'uniform sampler2D t;varying vec2 v;void main(){gl_FragColor=vec4(texture2D(t,v).rgb,1.);}',uniforms:{t:{value:RB.texture}},depthTest:false});
const mOut=new THREE.ShaderMaterial({vertexShader:vs,uniforms:{t:{value:RM.texture},s:{value:0},e:{value:1}},depthTest:false,fragmentShader:`uniform sampler2D t;uniform float s,e;varying vec2 v;float h(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233))+s)*43758.5453);}
vec3 ag(vec3 c){const mat3 m=mat3(.842479062,.0423282422,.0423756950,.0784335999,.878468636,.0784336,.0792237451,.0791661274,.879142973);c=m*c;c=clamp((log2(max(c,1e-6))+12.47393)/(4.026069+12.47393),0.,1.);vec3 a=c*c,b=a*a;c=15.5*b*a-40.14*b*c+31.96*b-6.868*a*c+.4298*a+.1191*c-.00232;float l=dot(c,vec3(.2126,.7152,.0722));c=pow(max(c,0.),vec3(1.22));c=l+(c-l)*1.32+.0;const mat3 n=mat3(1.19687900,-.0528968517,-.0529716655,-.0980208811,1.15190312,-.0980434501,-.0990297440,-.0989611768,1.15107367);return clamp(n*c,0.,1.);}
vec3 gred(vec3 c){float l=dot(c,vec3(.2126,.7152,.0722));
float hj=smoothstep(.0,.22,c.g-max(c.r*.92,c.b));c=mix(c,vec3(l)*vec3(1.05,1.0,.80),hj*.34);c.r+=hj*.022;
l=dot(c,vec3(.2126,.7152,.0722));c+=mix(vec3(-.010,.004,.020),vec3(.020,.006,-.022),smoothstep(.12,.72,l))*(1.-smoothstep(.86,1.,l));
c=mix(c,c*c*(3.-2.*c),.26);c=c*.978+vec3(.012,.013,.016);return clamp(c,0.,1.);}
void main(){vec2 d=v-.5,o=d*dot(d,d)*${(.0062*T_.KEMASAN.aberration).toFixed(6)};vec3 c=vec3(texture2D(t,v+o).r,texture2D(t,v).g,texture2D(t,v-o).b),g=vec3(0.);for(int i=2;i<7;i++)g+=max(texture2D(t,v,float(i)).rgb-.95,0.);c+=g*vec3(.15,.11,.08);c*=e*(1.-dot(d,d)*.50);c=mix(ag(c),gred(ag(c)),${(+T_.KEMASAN.gred).toFixed(3)});float l=dot(c,vec3(.333));c+=(h(v*937.)-.5)*${(.034*T_.KEMASAN.butir+.004).toFixed(5)}*(1.-abs(l-.45));gl_FragColor=vec4(c,1.);}`});
draw=t=>{if(!window.siap3)return;pose(t);R.setRenderTarget(RB);R.setClearColor(0,1);R.clear();for(let i=0;i<N;i++){kamera(t+(i/N-.5)*.5/30,i,N);
 const a=i*2.39996,r=Math.sqrt((i+.5)/N)*.030,x=P(1,0,0).cross(SN).normalize(),y=SN.clone().cross(x);sun.position.copy(SN).addScaledVector(x,cos(a)*r).addScaledVector(y,sin(a)*r).multiplyScalar(45);sun.target.position.set(0,1,1);const q=((i*.618034)%1),w=.06+.94*((i+.5)/N),s=Math.sqrt(1-w*w);dom.position.set(cos(q*6.283)*s*45,w*45,sin(q*6.283)*s*45+1);dom.target.position.set(0,1,1);dom.intensity=SK*1.0;
 R.autoClear=true;R.setRenderTarget(RA);R.render(S,C);R.autoClear=false;qm.material=mAdd;R.setRenderTarget(RB);R.render(qs,qc)}R.autoClear=true;qm.material=mCp;R.setRenderTarget(RM);R.render(qs,qc);qm.material=mOut;mOut.uniforms.s.value=t%7;mOut.uniforms.e.value=EX*.92;R.setRenderTarget(null);R.render(qs,qc);R.getContext().finish();teksnya(t)};

bina().then(()=>{window.siap3=1}).catch(e=>{window.ralat=String(e.stack||e)});