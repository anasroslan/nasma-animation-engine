# 3D BURST + FOLD + TOSS. Foto jadi benda 3D, kamera kanta sebenar (fokus dan gerakan kabur). Jangan ubah: tukar bahan dalam tetapan sahaja.
import json, bentuk as K
DATA = True         # gambar ditanam dalam halaman, supaya boleh jadi permukaan 3D
JENIS = ["kosong", "terbang", "isi", "goreng", "penuh", "habis", "penutup"]
FAMILI = ["Anton", "Poppins:wght@600;700;800"]; FON = ["400 90px Anton", "700 40px Poppins"]
SKRIP = '<script src="https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.min.js"></script>'
CSS = """#k3{position:absolute;inset:0;background:#000}.kap,#kp90{top:752px;font:700 40px/51px Poppins;color:#fff;text-shadow:0 2px 14px #0009,0 1px 3px #0006}#kp90{position:absolute;left:24px;right:24px;top:724px;font-size:33px;text-align:center;opacity:0;white-space:nowrap}
#zc{position:absolute;opacity:0;left:50px;width:440px;height:84px;bottom:84px;border-radius:44px;font:700 25px/84px Poppins;text-align:center;white-space:nowrap;overflow:hidden;box-shadow:0 10px 26px #0006}"""
HTML = '<div id="k3"></div><div id="kp90"></div><div id="zc"></div>'
def periksa(t):
    P = t.PRODUK; ada = {b["jenis"] for b in t.BABAK}; k = [] if P.get("utuh") and P.get("isi") else ["PRODUK perlu 'utuh' dan 'isi'"]
    if "isi" in ada and not P.get("alas"): k.append("Babak 'isi' perlu PRODUK['alas'] (doh, kertas pembalut, kotak dari atas)")
    if "goreng" in ada and not t.LATAR.get("goreng"): k.append("Babak 'goreng' perlu LATAR['goreng'] (foto tempat produk dimasak atau dibuat)")
    if any(b["jenis"] == "habis" and len(b.get("jam", [])) < 2 for b in t.BABAK): k.append("Babak 'habis' perlu jam=[...] sekurang-kurangnya dua")
    return k
def tambah(t):
    P, A = t.PRODUK, t.LATAR; u = K.buka(P["utuh"]); f = P.get("penuh"); f = K.buka(f) if f else u; g = P.get("rongga") or {}; R = {"utuh": K.relief(u)}
    for n, s, b, z in (("kk", "kiri", (0, .5), "kiri"), ("kn", "kanan", (.5, 1), "kanan")): p = P.get(s); R[n] = K.relief(K.buka(p), 150, .03, None, g.get(z)) if p else K.relief(u, 120, .03, b)
    m = P.get("belah", .5); R["kiri"] = K.relief(f, 120, .035, (0, m)); R["kanan"] = K.relief(f, 120, .035, (m, 1)); R["mt"] = K.relief(K.buka(P["mentah"]), 170, .03) if P.get("mentah") else R["utuh"]
    R["inti"] = K.relief(K.buka(P["timbun"]) if P.get("timbun") else K.timbun(P["isi"]), 130, .10, tepi=False); a = P.get("alas"); R["doh"] = K.alas(a) if a else {"img": R["utuh"]["img"], "cx": .5, "cy": .5, "R": [.43]*96}
    R["du"] = K.dulang(A["dulang"]) if A.get("dulang") else None; R["sb"] = K.papan(A["papan"], A["panel"]); R["meja"] = K.latar(A["meja"], 1600, .4); R["dinding"] = K.latar(A["dinding"], 1100, 3.2); R["luar"] = K.latar(A.get("luar") or A["dinding"], 900, 26, (0, 0, 1, .42)); R["dapur"] = K.dalam(A.get("goreng") or A["dinding"], A.get("goreng_dalam"))
    return "const REL="+json.dumps(R)+";"
def bunyi(t):
    o = []; b = t.BABAK
    for i, x in enumerate(b):
        m = x["mula"]; z = b[i+1]["mula"] if i+1 < len(b) else t.PANJANG; h = x.get("tumpu", m+1); j = x["jenis"]; d = h-m
        if j == "kosong": o += [(m+.35, "pop", .4), (h, "berat", .6), (h, "desir", .8)]+([(x["tumpu2"], "berat", .5), (x["tumpu2"], "desir", .8)] if x.get("tumpu2") else [])
        if j == "terbang": o += [(m+1.3, "desir", .9)]
        if j == "isi": o += [(m+.15, "pop", .4)]+[(m+d*(.3+.036*k), "tick", .6) for k in range(9)]+[(m+d*.72, "pop", .5), (m+d*.85, "pop", .5), (h, "cop", .8)]
        if j == "goreng": o += [(m+.05, "desir", 1), (m+1, "desir", .9), (h, "pop", .5)]
        if j == "penuh": o += [(h, "berat", .8), (h, "cop", .6)]
        if j == "habis": n = len(x["jam"]); o += [(m+d*(2.2 if n == 2 else 1.15+k*1.55/max(1, n-2))/3.3, "tick", 1) for k in range(n-1)]+[(h, "berat", .7)]
        if j == "penutup": o += [(m+.95, "cop", .5), (m+2.1, "pop", .5), (m+2.2, "ding", .4)]
    return o
JS = r"""const VW=540,VH=960,N=window.SAMPEL||24,R=new THREE.WebGLRenderer({antialias:false,preserveDrawingBuffer:true,powerPreference:'high-performance'});R.setPixelRatio(devicePixelRatio);R.setSize(VW,VH);document.querySelector('#k3').appendChild(R.domElement);R.autoClear=true;
const PW=VW*devicePixelRatio,PH=VH*devicePixelRatio,S=new THREE.Scene(),C=new THREE.PerspectiveCamera(32,VW/VH,.1,200);
const rt=(o={})=>new THREE.WebGLRenderTarget(PW,PH,{type:THREE.HalfFloatType,...o}),A=rt(),BF=new THREE.WebGLRenderTarget(PW,PH,{type:THREE.FloatType,depthBuffer:false}),Bm=rt({depthBuffer:false,generateMipmaps:true,minFilter:THREE.LinearMipmapLinearFilter});
const qs=new THREE.Scene(),qc=new THREE.OrthographicCamera(-1,1,1,-1,0,1),qm=new THREE.Mesh(new THREE.PlaneGeometry(2,2));qs.add(qm);const vs='varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}';
const mAdd=new THREE.ShaderMaterial({vertexShader:vs,fragmentShader:'uniform sampler2D t;uniform float k;varying vec2 v;void main(){gl_FragColor=vec4(min(texture2D(t,v).rgb,vec3(14.))*k,1.);}',uniforms:{t:{value:A.texture},k:{value:1/N}},blending:THREE.CustomBlending,blendSrc:THREE.OneFactor,blendDst:THREE.OneFactor,blendEquation:THREE.AddEquation,depthTest:false,depthWrite:false});
const mCp=new THREE.ShaderMaterial({vertexShader:vs,fragmentShader:'uniform sampler2D t;varying vec2 v;void main(){gl_FragColor=vec4(texture2D(t,v).rgb,1.);}',uniforms:{t:{value:BF.texture}},depthTest:false});
const mOut=new THREE.ShaderMaterial({vertexShader:vs,uniforms:{t:{value:Bm.texture},s:{value:0},e:{value:1}},depthTest:false,fragmentShader:`uniform sampler2D t;uniform float s,e;varying vec2 v;
float h(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233))+s)*43758.5453);}vec3 ac(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
void main(){vec2 d=v-.5;vec3 c=vec3(texture2D(t,v-d*.0035).r,texture2D(t,v).g,texture2D(t,v+d*.0035).b);vec3 g=vec3(0.);for(int i=3;i<8;i++)g+=max(texture2D(t,v,float(i)).rgb-.62,0.);c+=g*.16;c*=e*(1.-dot(d,d)*.95);c=ac(c*.92);c=pow(c,vec3(1./2.2));c+=(h(v*937.)-.5)*.028;gl_FragColor=vec4(c,1.);}`});
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),E=(a,b,t)=>{t=cl((t-a)/(b-a));return t*t*(3-2*t)},OUT=(a,b,t)=>{t=cl((t-a)/(b-a));return 1-Math.pow(1-t,4)},IN=(a,b,t)=>{t=cl((t-a)/(b-a));return t*t*t},L=(a,b,k)=>a+(b-a)*k;
const f32=s=>{const b=atob(s),u=new Uint8Array(b.length);for(let i=0;i<b.length;i++)u[i]=b.charCodeAt(i);return new Float32Array(u.buffer)};
const texOf=async s=>{const i=new Image();i.src=s;await i.decode();const t=new THREE.Texture(i);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;t.needsUpdate=true;return t};
function geo(r,W,dep,both){const H=W*r.h/r.w,z=f32(r.z),P=[],U=[],I=[];const side=(sg,o)=>{for(let y=0;y<r.h;y++)for(let x=0;x<r.w;x++){P.push((x/(r.w-1)-.5)*W,(.5-y/(r.h-1))*H,sg*z[y*r.w+x]*dep);U.push(x/(r.w-1),1-y/(r.h-1))}for(let y=0;y<r.h-1;y++)for(let x=0;x<r.w-1;x++){const a=o+y*r.w+x,b=a+1,c=a+r.w,d=c+1;if(both&&!z[a-o]&&!z[b-o]&&!z[c-o]&&!z[d-o])continue;sg>0?I.push(a,c,b,b,c,d):I.push(a,b,c,b,d,c)}};side(1,0);if(both)side(-1,r.w*r.h);
 const g=new THREE.BufferGeometry();g.w=W;g.h=H;g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(U,2));g.setIndex(I);g.computeVertexNormals();return g}
const env=new THREE.Scene();env.background=new THREE.Color(0x120805);[[0xfff0d8,13,-5,4,3,2,7],[0xff9a4a,10,6,1,-2,2,7],[0xffffff,8,0,7,1,7,2],[0xd9380f,4,0,-6,4,7,3]].forEach(([k,i,x,y,z,a,b])=>{const m=new THREE.Mesh(new THREE.PlaneGeometry(a,b),new THREE.MeshBasicMaterial({color:new THREE.Color(k).multiplyScalar(i),side:2}));m.position.set(x,y,z);m.lookAt(0,0,0);env.add(m)});
const envT=new THREE.PMREMGenerator(R).fromScene(env,.03).texture;
const key=new THREE.DirectionalLight(0xffe9cc,2.6),rim=new THREE.DirectionalLight(0xff7a2a,5),amb=new THREE.AmbientLight(0xffffff,.5),sw=new THREE.PointLight(0xfff0d0,0,0,1.6);key.position.set(-4,6,6);rim.position.set(5,3,-6);S.add(key,rim,amb,sw);
function kanvas(w,h,f){const v=document.createElement('canvas');v.width=w;v.height=h;f(v.getContext('2d'),w,h);return v}
const ct=v=>{const t=new THREE.CanvasTexture(v);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;return t};
function type3(txt,px,w,col,sisi,lap=16,tb=.045){const v=kanvas(1600,Math.round(px*1.5),(g,W,H)=>{g.font=px+'px Anton';g.textAlign='center';g.textBaseline='middle';g.fillStyle='#fff';g.fillText(txt,W/2,H/2)}),t=ct(v),G=new THREE.Group(),pg=new THREE.PlaneGeometry(w,w*v.height/v.width);for(let i=0;i<lap;i++){const m=new THREE.Mesh(pg,new THREE.MeshStandardMaterial({map:t,color:i==lap-1?col:sisi,alphaTest:.5,roughness:.5,envMap:envT,envMapIntensity:i==lap-1?.35:.8,side:2}));m.position.z=(i-lap+1)*tb;G.add(m)}return G}

let O={};const D=new THREE.Object3D(),V=new THREE.Vector3(),PI=Math.PI,sin=Math.sin,cos=Math.cos,col=c=>new THREE.Color(c);
const BK=(a,b,t,s=1.7)=>{t=cl((t-a)/(b-a))-1;return t*t*((s+1)*t+s)+1};
const LT=(a,b,t)=>{t=cl((t-a)/(b-a));return t>=1?1:1-Math.exp(-6*t)*cos(t*13)};          // spring
const mat=(x={})=>new THREE.MeshStandardMaterial({roughness:.46,envMap:envT,envMapIntensity:.8,...x});
async function prod(k,w,dep=1.8,x={}){const m=new THREE.Mesh(geo(REL[k],w,dep,true),mat({map:await texOf(REL[k].img),alphaTest:.45,side:2,...x}));S.add(m);return m}
function latar(a,b,y=.02){const m=new THREE.Mesh(new THREE.SphereGeometry(90,32,24),new THREE.ShaderMaterial({side:1,depthWrite:false,uniforms:{a:{value:col(a)},b:{value:col(b)},y:{value:y},k:{value:1}},vertexShader:'varying vec3 p;void main(){p=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'uniform vec3 a,b;uniform float y,k;varying vec3 p;void main(){gl_FragColor=vec4(mix(a,b,smoothstep(0.,.5,length(p.xy-vec2(0.,y))))*k,1.);}'}));m.renderOrder=-1;S.add(m);return m}
// teks tebal: lebar dunia = lebar teks sebenar
function teks(t,w,c='#ffffff',sisi='#222222',{f='Anton',wt=400,lap=12,tb=.03,em=.35,sp=0}={}){{const g=document.createElement('canvas').getContext('2d');g.font=`${wt} 300px "${f}"`;const q=g.measureText(t).width/300;w*=Math.min(1,q/1.9)}const px=300,v=document.createElement('canvas'),g=v.getContext('2d'),F=`${wt} ${px}px "${f}"`;g.font=F;g.letterSpacing=sp+'px';const m=g.measureText(t),W=Math.ceil(m.width+60),H=Math.ceil(px*1.5);v.width=W;v.height=H;g.font=F;g.letterSpacing=sp+'px';g.textAlign='center';g.textBaseline='middle';g.fillStyle='#fff';g.fillText(t,W/2,H/2);const T=ct(v),G=new THREE.Group(),pg=new THREE.PlaneGeometry(w*W/m.width,w*H/m.width);
 for(let i=0;i<lap;i++){const top=i==lap-1,q=new THREE.Mesh(pg,mat({map:T,color:top?c:sisi,alphaTest:.5,roughness:.5,side:2,envMapIntensity:top?.3:.6,emissive:top?c:sisi,emissiveMap:T,emissiveIntensity:em}));q.position.z=(i-lap+1)*tb;G.add(q)}S.add(G);return G}
// kad bucu bulat dengan lukisan canvas di muka
function kad(w,h,f,{r=.12,d=.08,px=300,sisi='#ffffff',x={}}={}){const s=new THREE.Shape(),a=w/2,b=h/2;s.moveTo(-a+r,-b);s.lineTo(a-r,-b);s.quadraticCurveTo(a,-b,a,-b+r);s.lineTo(a,b-r);s.quadraticCurveTo(a,b,a-r,b);s.lineTo(-a+r,b);s.quadraticCurveTo(-a,b,-a,b-r);s.lineTo(-a,-b+r);s.quadraticCurveTo(-a,-b,-a+r,-b);
 const g=new THREE.ExtrudeGeometry(s,{depth:d,bevelEnabled:true,bevelSize:.018,bevelThickness:.018,bevelSegments:3,curveSegments:10}),p=g.attributes.position,u=g.attributes.uv;for(let i=0;i<p.count;i++)u.setXY(i,(p.getX(i)+a)/w,(p.getY(i)+b)/h);g.translate(0,0,-d/2);const T=ct(kanvas(Math.round(w*px),Math.round(h*px),(q,W,H)=>{q.fillStyle=sisi;q.fillRect(0,0,W,H);f(q,W,H)}));
 const m=new THREE.Mesh(g,[mat({map:T,roughness:.38,envMapIntensity:.35,emissive:0xffffff,emissiveMap:T,emissiveIntensity:.28,...x}),mat({color:sisi,roughness:.4})]);S.add(m);return m}
function kawan(g,m,n){const q=new THREE.InstancedMesh(g,m,n);q.frustumCulled=false;S.add(q);q.isi=f=>{for(let i=0;i<n;i++){D.position.set(0,0,0);D.rotation.set(0,0,0);D.scale.setScalar(1);f(i,D);D.updateMatrix();q.setMatrixAt(i,D.matrix)}q.instanceMatrix.needsUpdate=true};return q}
const cam=(x,y,z,a=0,b=0,c=0)=>{C.position.set(x,y,z);V.set(a,b,c)};
const goyang=(t,a,k=.14)=>{if(t<a)return;const e=Math.exp(-(t-a)*6)*k;C.position.x+=e*sin(t*95);C.position.y+=e*cos(t*83)};
// whip kamera pada masa a: sasaran terbang keluar, masuk dari arah bertentangan
const whip=(t,a,dx=9,dy=0,r=.24)=>{const d=t-a;if(Math.abs(d)>r)return 0;const k=1-Math.abs(d)/r,e=k*k*k*(d<0?1:-1);V.x+=dx*e;V.y+=dy*e;return k};
const lihat=(o,b)=>{for(const q of [].concat(o))q.visible=b};
const cahaya=(k,r,a,s=0)=>{key.intensity=k;rim.intensity=r;amb.intensity=a;sw.intensity=s};
const rr=(g,x,y,w,h,r)=>{g.beginPath();g.roundRect(x,y,w,h,r)};

// logo dilukis atas panel papan tanda
async function logoPapan(){const im=new Image();im.src=REL.sb.img;await im.decode();const lg=T.LOGO&&IM(T.LOGO),[x0,y0,x1,y1]=REL.sb.panel,W=im.width,H=im.height,w=(x1-x0)*W,h=(y1-y0)*H,cx=(x0+x1)/2*W,cy=(y0+y1)/2*H;
 return ct(kanvas(W,H,g=>{g.drawImage(im,0,0);g.globalCompositeOperation='source-atop';if(lg){const k=Math.min(w*.95/lg.naturalWidth,h*.93/lg.naturalHeight),a=lg.naturalWidth*k,b=lg.naturalHeight*k;g.drawImage(lg,cx-a/2,cy-b/2,a,b)}else{const q=T.JENAMA.split(' '),n=q.length>1?2:1,z=n==2?[q.slice(0,Math.ceil(q.length/2)).join(' '),q.slice(Math.ceil(q.length/2)).join(' ')]:q;g.fillStyle=kon(WR.gelap,'#f2e6cf',4.5);g.textAlign='center';let f=260;do{f-=4;g.font=`400 ${f}px Anton`}while(Math.max(...z.map(s=>g.measureText(s).width))>w*.88||f*1.25*n>h*.86);z.forEach((s,i)=>g.fillText(s,cx,cy+(i-(n-1)/2)*f*1.25+f*.36))}}))}
const WR=T.WARNA,KU=kon(WR.kuat,WR.gelap,3),UP=s=>String(s).toUpperCase(),pw=(k,w)=>{const q=REL[k].h/REL[k].w;return q>1.05?w*1.05/q:w};
async function bina(){
 R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFShadowMap;key.castShadow=true;key.shadow.mapSize.set(1536,1536);{const q=key.shadow.camera;q.left=-6;q.right=6;q.top=6;q.bottom=-6;q.near=.5;q.far=26}key.shadow.bias=-.0016;key.shadow.normalBias=.035;
 // dinding dapur (foto, kabur ikut kanta) dan meja kayu (foto)
 const dd=(m,w,h,x,y,z)=>{const q=new THREE.Mesh(new THREE.PlaneGeometry(w,h),m);q.position.set(x,y,z);q.userData.tb=1;S.add(q);return q};
 O.la=dd(new THREE.MeshBasicMaterial({map:await texOf(REL.luar),color:new THREE.Color(.55,.86,.98)}),12,12,0,.6,-6);O.lb=dd(new THREE.MeshBasicMaterial({map:await texOf(REL.dinding)}),8.6,15.3,0,4.1,-7);
 {const T=await texOf(REL.meja);T.wrapS=T.wrapT=THREE.MirroredRepeatWrapping;const g=new THREE.PlaneGeometry(16,16),u=g.attributes.uv;for(let i=0;i<u.count;i++)u.setXY(i,.5+(u.getX(i)-.5)*2,.5+(u.getY(i)-.5)*2);O.mj=new THREE.Mesh(g,mat({map:T,roughness:.62,envMapIntensity:.22}));O.mj.rotation.x=-PI/2;O.mj.position.z=1;S.add(O.mj)}
 O.mt=await prod('mt',pw('mt',3.05),2.6,{roughness:.8,envMapIntensity:.25});O.u=await prod('utuh',pw('utuh',2.5),2.0);O.kk=await prod('kk',pw('kk',1.7),1.7,{envMapIntensity:.6});O.kn=await prod('kn',pw('kn',1.7),1.7,{envMapIntensity:.6});O.a=await prod('kiri',pw('kiri',1.7),1.7);O.b=await prod('kanan',pw('kanan',1.7),1.7);
 O.tx=B.map((b,i)=>{const p=b.perkataan&&UP(b.perkataan);return b.jenis=='kosong'&&p?teks(p,3.5,WR.cerah,WR.sejuk,{lap:16,tb:.045,em:.42}):b.jenis=='penuh'&&p?teks(p,3.5,KU,WR.gelap,{lap:18,tb:.05,em:.4}):b.jenis=='goreng'&&p?teks(p,2.9,WR.cerah,campur(WR.gelap,'#000000',.6),{lap:8,tb:.035,em:.95}):b.jenis=='habis'?teks(p||'HABIS',3.5,KU,WR.gelap,{lap:18,tb:.05,em:.45}):b.jenis=='penutup'&&b.tawaran?teks(UP(b.tawaran),3.6,KU,WR.gelap,{lap:14,tb:.045,em:.45}):null});B.forEach((b,i)=>{if(b.jenis=='terbang'&&i)O.tx[i]=O.tx[i-1]});O.jt=B.map(b=>b.jenis=='habis'?b.jam.map(s=>teks(UP(s),3.5,WR.cerah,WR.gelap,{lap:16,tb:.045,em:.45})):[]);
 O.dm=new THREE.MeshBasicMaterial({map:await texOf(REL.dapur.img),transparent:true});O.d=new THREE.Mesh(geo(REL.dapur,9,5.2,false),O.dm);O.d.position.set(.36,-.11,-4.9);S.add(O.d);
 O.mk=kawan(new THREE.SphereGeometry(.035,10,8),new THREE.MeshBasicMaterial({color:new THREE.Color(4.2,2.1,.5)}),170);
 // angin: kepul asap putih
 const pf=ct(kanvas(256,256,g=>{for(let i=0;i<26;i++){const x=128+(rnd(i)-.5)*110,y=128+(rnd(i+50)-.5)*110,r=30+rnd(i+90)*48,q=g.createRadialGradient(x,y,0,x,y,r);q.addColorStop(0,'rgba(255,255,255,.16)');q.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=q;g.fillRect(0,0,256,256)}}));
 O.as=[...Array(44)].map(()=>{const m=new THREE.Mesh(new THREE.PlaneGeometry(1,1),new THREE.MeshBasicMaterial({map:pf,transparent:true,depthWrite:false}));S.add(m);return m});
 // serpihan kulit
 const cg=new THREE.TetrahedronGeometry(.06,1);{const p=cg.attributes.position;for(let i=0;i<p.count;i++)p.setXYZ(i,p.getX(i)*1.5,p.getY(i)*.8,p.getZ(i)*.28);cg.computeVertexNormals()}
 O.cr=kawan(cg,mat({roughness:.5}),170);for(let i=0;i<170;i++)O.cr.setColorAt(i,col(T.SERPIH[i%T.SERPIH.length]));
 // kentang sebenar (foto) sebagai kad melengkung
 const V8=[];for(const s of T.PRODUK.isi)V8.push(mat({map:await texOf(IM(s).src),alphaTest:.5,side:2,roughness:.4,envMapIntensity:.55}));
 O.kt=[...Array(46)].map((_,i)=>{const M=V8[i%V8.length],q=M.map.image,k=.42/Math.max(q.width,q.height),g=new THREE.PlaneGeometry(q.width*k,q.height*k,8,8),P=g.attributes.position;for(let n=0;n<P.count;n++){const x=P.getX(n)/(q.width*k)*2,y=P.getY(n)/(q.height*k)*2;P.setZ(n,.10*Math.sqrt(Math.max(0,1-x*x*.8-y*y*.8)))}g.computeVertexNormals();const m=new THREE.Mesh(g,M);S.add(m);return m});
 // doh: bulatan yang boleh dilipat
 const NR=26,NA=96,DP=[],DU=[],DI=[];O.dv=[];for(let r=0;r<=NR;r++)for(let a=0;a<=NA;a++){const R=1.62*r/NR,q=a/NA*PI*2,rw=REL.doh.R[a%96],w=rw/.43,x=R*cos(q)*w,z=R*sin(q)*w;O.dv.push([x,z,R/1.62]);DP.push(x,0,z);DU.push(REL.doh.cx+cos(q)*rw*r/NR,1-(REL.doh.cy+sin(q)*rw*r/NR))}
 for(let r=0;r<NR;r++)for(let a=0;a<NA;a++){const i=r*(NA+1)+a,j=i+NA+1;DI.push(i,i+1,j,i+1,j+1,j)}
 const dt=await texOf(REL.doh.img);
 const dg=new THREE.BufferGeometry();dg.setAttribute('position',new THREE.Float32BufferAttribute(DP,3));dg.setAttribute('uv',new THREE.Float32BufferAttribute(DU,2));dg.setIndex(DI);O.do=new THREE.Mesh(dg,mat({map:dt,color:new THREE.Color(.80,.78,.74),side:2,roughness:.85,envMapIntensity:.18}));O.do.frustumCulled=false;S.add(O.do);
 O.ti=new THREE.Mesh(geo(REL.inti,2.05,1.75,false),mat({map:await texOf(REL.inti.img),alphaTest:.45,side:2,roughness:.45,envMapIntensity:.6}));O.ti.rotation.x=-PI/2;S.add(O.ti);
 // papan kayu di bawah doh, dan dulang
 {const g=geo(REL.du,4.1,4.0,false);g.scale(1,4.75/(4.1*REL.du.h/REL.du.w),1);O.du=new THREE.Mesh(g,mat({map:await texOf(REL.du.img),alphaTest:.5,side:2,roughness:.55,envMapIntensity:.4}));S.add(O.du)}O.du.rotation.x=-PI/2;O.du.position.y=-.10;
 O.ks=[...Array(12)].map(()=>{const m=O.u.clone();S.add(m);return m});
 
 // logo pada papan tanda 3D
 O.lg=new THREE.Group();{const g=geo(REL.sb,3.7,2.4,true),H=3.7*REL.sb.h/REL.sb.w;g.translate(0,(REL.sb.tengah-.5)*H,0);O.lg.add(new THREE.Mesh(g,mat({map:await logoPapan(),alphaTest:.5,side:2,roughness:.72,envMapIntensity:.22,emissive:0xffffff,emissiveIntensity:.10})))}O.lg.children[0].material.emissiveMap=O.lg.children[0].material.map;S.add(O.lg);
 O.kc=[...Array(5)].map(()=>{const m=O.u.clone();S.add(m);return m});
 O.semua=[O.d,...O.tx.filter(Boolean),...O.jt.flat(),O.mk,O.u,O.kk,O.kn,O.a,O.b,O.cr,...O.kt,O.do,O.ti,O.mj,O.du,...O.ks,O.lg,...O.kc,...O.as,O.la,O.lb,O.mt];S.traverse(m=>{if(!m.isMesh)return;const x=m.material;m.castShadow=!m.userData.tb&&!(x.transparent||x.isMeshBasicMaterial)&&m!==O.mj;m.receiveShadow=!m.userData.tb})}
let nk=0;const papan=(o,u,a)=>{const d=u-a;return d<0?0:.16*Math.exp(-d*1.5)*sin(d*6.5)};
function lipat(th,buka){const P=O.do.geometry.attributes.position,c=cos(th),s=sin(th);O.dv.forEach(([x,z,k],i)=>{let y=0,Z=z;const gb=(x,z)=>.70*Math.sqrt(Math.max(0,1-(x*x/1.42+((z-.70)/.80)**2)));if(z<-1e-5){const r=-z;Z=-r*c;y=r*s;if(th>PI/2){const f=(th-PI/2)/(PI/2);y=Math.max(y,(gb(x,Z)+.07)*Math.min(1,f*2.6))}if(k>.9)y+=buka*Math.min(1,-z/.5)*.045*(1+sin(x*(th>2.9?26:9)))}P.setXYZ(i,x,y+(z<-1e-5?.012:0),Z)});P.needsUpdate=true;O.do.geometry.computeVertexNormals();const Nn=O.do.geometry.attributes.normal;for(let r=0;r<=26;r++){const i=r*97,j=i+96;Nn.setXYZ(i,0,0,0);Nn.setXYZ(i,Nn.getX(j)||0,Nn.getY(j)||1,Nn.getZ(j)||0)}for(let a=0;a<=96;a++)Nn.setXYZ(a,Nn.getX(97+48),Nn.getY(97+48),Nn.getZ(97+48))}
const asap=(t,a,x,y,z,n,kuat,dx=0)=>{for(let i=0;i<n;i++){const m=O.as[i],u=t-a-rnd(i)*.25;if(u<0||u>2.4){m.visible=false;continue}m.visible=true;const g=rnd(i+20)*6.283,v=(.5+rnd(i+8)*1.5)*(1-Math.exp(-u*2.4));m.position.set(x+cos(g)*v+dx*u,y+sin(g)*v*.8+u*.25,z+rnd(i+70)*1.1);m.scale.setScalar(.6+u*1.7);m.material.opacity=kuat*Math.min(1,u*9)*Math.exp(-u*1.5);m.quaternion.copy(C.quaternion)}};
function pose(t){const bb=B[TB],J0=bb.jenis,s={kosong:0,terbang:1,isi:2,goreng:3,penuh:4,habis:5,penutup:6}[J0],q0=masa(TB,t);let u=q0[0];const X2=J0=='kosong'&&bb.tumpu2?masa(TB,bb.tumpu2)[0]:J0=='terbang'?3.25:99,HX=O.kk.geometry.w/1.7,HY=O.a.geometry.w/1.7,TX=O.tx[TB];lihat(O.semua,false);{const j=(nk++)%24,g=Math.sqrt((j+.5)/24)*.85,h=j*2.39996;key.position.set(-4+g*cos(h),6.2,5+g*sin(h))}O.mj.position.y=-.02;O.lb.position.set(0,4.1,-7);O.lb.material.color.setScalar(1.3);O.la.visible=s<2;O.lb.visible=s>=2;let ap=.09;
 if(s<2){const t=s?4.7+u:u;                                     // ---- karipap kosong
  cahaya(2.5,3.2,.62,0);const B1=1.75,p=OUT(B1,B1+.5,t),q=OUT(X2,3.75,t);
  if(t<B1){O.u.visible=true;const e=OUT(0,.7,t),kb=1+.05*sin(t*7)*E(.6,1,t)*(1-E(1.5,1.75,t));O.u.position.set(0,L(3.2,.1,e),0);O.u.rotation.set(L(-.45,.05,e),L(-.7,.18,OUT(0,1.2,t)),L(-1.1,0,e)+.04*sin(t*3));O.u.scale.set(1.08*kb,1.08*kb,1.35*kb);O.u.position.x=.03*sin(t*140)*E(1.5,1.75,t)}
  else{O.kk.visible=O.kn.visible=true;const h=s==1?u:0,f=E(1.45,2.6,h);O.kk.position.set(-.80*HX-.24*p-.04*q-f*2.4,.05+.06*sin(t*2.1)+f*1.6,.1+.3*q);O.kn.position.set(.80*HX+.24*p+.04*q+f*2.6,.0+.06*sin(t*2.3+1)+f*1.1,.1+.3*q);O.kk.rotation.set(-.05-.1*p+f*1.2,.16*p-.10*q+f*2,.10*p+.05*sin(t*2)+f*1.3);O.kn.rotation.set(-.05-.1*p-f*.9,-.16*p+.10*q-f*2.2,-.10*p-.05*sin(t*2.2)-f*1.5);
   TX&&(TX.visible=true);const TT1=TX||D;const e=OUT(B1,B1+.3,t),kb=1+.10*Math.exp(-(t-B1)*3)*sin((t-B1)*16)+.16*Math.exp(-Math.max(0,t-X2)*3)*(t>X2?1:0);TT1.position.set(0,2.05,-1.3);TT1.scale.set(L(.3,1,e)*kb,L(.3,1.45,e)*kb,1);TT1.rotation.set(0,.10*sin(t*1.4),0);if(s==1){const k=E(.1,.8,h);TT1.position.y=2.05+k*3.6;TT1.scale.multiplyScalar(1-.4*k)}
   O.cr.visible=true;const g=t-B1;O.cr.isi((i,o)=>{const a=rnd(i)*6.283,v=(.7+rnd(i+60)*2.6)*(1-Math.exp(-g*2.6));o.position.set(cos(a)*v,sin(a)*v*.9-g*g*.5*(.4+rnd(i+5)),.3+rnd(i+9)*1.4);o.rotation.set(i+g*3,i*2+g*4,i);o.scale.setScalar(i<90?.3+rnd(i+90)*.8:.001)});
   if(t<X2)asap(t,B1,0,.1,.5,30,.20);else if(s==0)asap(t,X2,0,.1,.6,30,.22);else asap(t,4.7+1.35,-.6,0,.2,30,.14,1.6)}
  const z=t<B1?L(10.6,9.2,E(0,B1,t)):t<X2?L(9.9,9.3,(t-B1)/1.5):s==0?L(8.9,8.6,(t-X2)/Math.max(.5,4.7-X2)):L(8.6,8.9,E(0,1.4,u));cam(.5*sin(t*.5),.25,z*1.27,0,s==1?.15:.55,0);goyang(t,B1,.10);if(t>=X2)goyang(t,X2,.10);ap=.07}
 else if(s==2){                               // ---- doh diisi sampai penuh, dilipat
  cahaya(3.0,1.5,.75,0);O.mj.visible=true;O.do.visible=bb.lipat===false||u<4.78;O.lg.visible=u<2.2;const LP=bb.lipat!==false,ke=E(1.55,2.15,u);O.lg.position.set(0,2.55+3.4*(1-LT(.02,.8,u))+ke*4.4,-2.1);O.lg.rotation.set(papan(0,u,.25),0,.35*papan(0,u,.3));O.lg.scale.setScalar(.9);
  const isi=E(1.0,2.7,u);O.ti.visible=isi>.01;O.ti.scale.set(L(.35,1,isi),L(.35,1,isi),L(.2,1,isi)*(1+.03*sin(u*22)*(1-E(2.7,3,u))));O.ti.position.y=-.10;const mj=LP?E(2.95,3.4,u):0;O.ti.position.z=.66*mj;O.ti.scale.y*=1-.36*mj;
  // tekan 1, melantun, tekan 2, melantun, tekan 3, tutup
  const TH=[[3.0,.2],[3.45,2.25],[3.7,1.75],[4.05,2.55],[4.3,2.1],[4.75,3.02],[9,3.02]];let th=0;if(u>TH[0][0])for(let i=0;i<TH.length-1;i++)if(u>=TH[i][0]&&u<TH[i+1][0]){th=L(TH[i][1],TH[i+1][1],E(TH[i][0],TH[i+1][0],u));break}if(u<=3)th=.2*E(2.5,3,u);lipat(LP?th:0,1);
  O.kt.forEach((m,i)=>{const a=.85+i*.036,d=u-a;if(d<0||d>.62)return;m.visible=true;const r=rnd(i+3)*.8,q=rnd(i+30)*6.283;m.position.set(cos(q)*r,Math.max(.35,4.6-d*d*11.4),sin(q)*r+.1);m.rotation.set(-.9+rnd(i)*.8,rnd(i+7)*2-1,i+d*5)});
  // ketul yang terkeluar masa dilipat
  for(let i=0;i<9;i++){const a=i<4?3.45:i<7?4.05:4.7,d=u-a;if(d<0||d>1.3)continue;const m=O.kt[37+i];m.visible=true;const q=.35+(i%4)*.75;m.position.set(cos(q)*(1.0+d*1.2),.35+2.6*d-5*d*d<.10?.10:.35+2.6*d-5*d*d,sin(q)*(1.0+d*1.1)+.2);m.rotation.set(-1.1,d*3,i+d*4)}
  if(u>=4.78){const d=u-4.78,b=1+.10*Math.exp(-d*7)*cos(d*24);{const m=LP?O.mt:O.u,k=LP?1:1.15;m.visible=true;m.position.set(0,LP?.62*b:m.geometry.h*k*.40,.40);m.rotation.set(LP?-.62:-.35,0,0);m.scale.set(k*(2-b),k*b,k*b)}O.ti.visible=false;asap(u,4.72,0,.35,1.0,26,.16)}
  const k=E(0,2.4,u),m=E(2.6,3.2,u);cam(L(-1.3,.3,k)+.3*sin(u*.7),L(3.1,5.1,k)-.5*m,L(12.0,10.6,k)-.5*m,0,L(1.35,.55,E(1.5,2.4,u)),0);[3.45,4.05,4.75].forEach(a=>goyang(u,a,.06));ap=.07}
 else if(s==3){                               // ---- kuali, 6 pagi: kamera masuk, karipap dilambung keluar, dapur bertukar jadi studio
  const s2=E(2.2,2.9,u),dk=1-s2,q=cl((u-1.75)/1.35),up=OUT(1.75,3.0,u);O.lb.visible=u>=2.1;O.lb.position.set(0,.2,-9);O.lb.material.color.setScalar(.55);O.d.visible=dk>.01;if(TX)TX.visible=dk>.3;O.dm.color.setScalar(1.25*(1+.03*sin(u*31)));O.dm.opacity=dk;
  if(TX){TX.position.set(L(-5,-.55,OUT(.12,.7,u)),2.6+s2*4,-2.15);TX.rotation.y=L(.9,.10,OUT(.12,.9,u))}
  O.u.visible=u>1.75;O.u.position.set(L(-.05,0,up),L(.12,0,up)+sin(q*PI)*1.1,L(.35,3.2,up));O.u.scale.setScalar(L(.57,.79,up));O.u.rotation.set(-6.283*OUT(1.75,3.5,u),L(-1,-.88,E(3,3.3,u))*E(2.6,3.2,u),.12*sin(u));
  O.mk.visible=true;O.mk.isi((i,o)=>{const Z=.7+rnd(i+3)*.7,l=((u+rnd(i)*Z)%Z),a=rnd(i+20)*6.283,g=rnd(i+8)*1.9;o.position.set(.1+cos(a)*(g+l*.5),-2.0+sin(a)*.5+l*(3.1+rnd(i+31)*2.6)-l*l*5.2,-1.6+rnd(i+60)*3.4);o.scale.setScalar(Math.max(.001,(.4+rnd(i+2))*dk))});
  O.as.forEach((m,i)=>{m.visible=i<28&&dk>.02;const l=(u*.33+rnd(i))%1;m.position.set((rnd(i+7)-.5)*4.4+sin(l*5+i)*.4,-1.6+l*5.6,-2.6+rnd(i+70)*3.6);m.scale.setScalar(1.7+l*3);m.material.opacity=sin(l*PI)*.17*dk;m.quaternion.copy(C.quaternion)});
  cahaya(L(1.8,2.5,s2),L(1,2.6,s2),L(.5,.65,s2),0);const a=E(0,2.6,u),b=E(2.2,3.3,u);cam(L(L(-1.5,.5,a),0,b),L(L(1.4,.35,a),.2,b),L(L(17.5,9.8,a),9.5,b),0,L(L(.55,.1,a),0,b),L(L(-1.4,.4,a),3.2,b));ap=.10}
 else if(s==4){                               // ---- karipap siap, dibelah, kentang meletup
  O.lb.position.set(0,.2,-9);O.lb.material.color.setScalar(.55);cahaya(2.5,2.6,.65,0);const X=.95,e=u-X,tau=e<0?0:e<.14?e*3.6:.504+(e-.14)*.17;
  if(e<0){O.u.visible=true;const k=E(0,.9,u);O.u.position.set(0,.05*k,0);O.u.rotation.set(.05*k,L(-.88,.15,k),.05*sin(u*4)*k);O.u.scale.setScalar(1.12);O.u.position.x+=.035*sin(u*150)*E(.9,X,u);
   O.cr.visible=true;O.cr.isi((i,o)=>{const l=(u*1.1+rnd(i))%1;o.position.set((rnd(i+4)-.5)*4.4,-2.6+l*5,(rnd(i+8)-.5)*2);o.rotation.set(i+u*4,i,u*3);o.scale.setScalar(i<70?.35:.001)})}
  else{const g=tau;O.a.visible=O.b.visible=true;O.a.position.set(-.86*HY-g*.26,.02+g*.12,.2+g*.3);O.b.position.set(.86*HY+g*.26,-.02-g*.06,.2+g*.3);O.a.rotation.set(.06-g*.1,.18+g*.12,.05+g*.16);O.b.rotation.set(-.04+g*.1,-.18-g*.12,-.05-g*.15);
   if(TX){TX.visible=true;const q=OUT(0,.2,e);TX.position.set(0,2.05,-1.3);TX.scale.set(L(1.7,1,q),L(2.4,1.45,q),1);TX.rotation.y=-.08+.05*e}
   O.cr.visible=true;O.cr.isi((i,o)=>{const a=rnd(i)*6.283,v=1.2+rnd(i+600)*3.6;o.position.set(cos(a)*v*g,sin(a)*v*g*.95-g*g*.5,.4+(rnd(i+300)-.3)*2*g);o.rotation.set(i+g*(4+i%5),i*2+g*5,i);o.scale.setScalar(.35+rnd(i+900)*1.1)});
   O.kt.forEach((m,i)=>{const a=rnd(i+40)*6.283,v=.8+rnd(i+77)*2.4;m.visible=true;m.position.set(cos(a)*v*g,sin(a)*v*g-g*g*.4,.55+(rnd(i+11)-.25)*2.2*g);m.rotation.set(.7*sin(i+g*2.5),.7*sin(i*3+g*2),i*2+g*(i%2?1.6:-1.6));m.scale.setScalar(.85+rnd(i+5)*.4)})}
  cam(.35*sin(u*.8),.3,1.27*(e<0?L(7.0,8.9,E(0,X,u)):L(9.4,8.7,OUT(0,2.3,e))),0,.5*E(0,X,u),0);goyang(u,X,.13);ap=.10}
 else if(s==5){                               // ---- dulang, pukul 6 ke pukul 9
  cahaya(3.0,1.5,.75,0);O.mj.visible=true;O.du.visible=!!REL.du;O.mj.position.y=-.2;const JM=O.jt[TB],nj=JM.length,J=JM.map((_,i)=>i?(nj==2?2.2:1.15+(i-1)*1.55/(nj-2)):0),HB=3.3;let j=0;while(j<nj-1&&u>=J[j+1])j++;
  const od=[4,10,0,7,2,9,5,11,1,8,3,6];O.ks.forEach((m,q)=>{const i=od.indexOf(q),a=.95+Math.pow(i/11,.9)*2.05,d=u-a,x=(q%3-1)*1.03,z=((q/3|0)-1.5)*.92;const e=LT(.02+q*.025,.5+q*.025,u);m.visible=d<.55;const k=Math.max(0,d);m.scale.set(.41*e,.41*e,.2*e);m.position.set(x+(q%2?1:-1)*k*k*9,.08+k*7-k*k*3,z+k*2);m.rotation.set(-PI/2+.35+k*4,k*5*(q%2?1:-1),.12*sin(q*7)+k*2)});
  const w=JM[j],d=u-J[j],p=Math.exp(-d*10);if(u<HB+9){w.visible=true;w.position.set(0,u<HB?2.2:L(2.2,2.5,OUT(HB,HB+.3,u)),-2.6);w.scale.setScalar((1+.22*p)*(j==0?LT(0,.5,u):1)*(u<HB?1:L(1,.72,OUT(HB,HB+.3,u))));w.rotation.x=-.12+(j?-1.1*Math.exp(-d*9):0)}
  if(u>=HB){TX.visible=true;const e=OUT(HB,HB+.22,u);TX.position.set(0,.95,.35);TX.scale.setScalar(L(2.1,1,e));TX.rotation.set(-.30,0,.06)}
  cam(L(-1.1,.6,E(0,4.4,u)),L(6.2,5.6,E(0,3.4,u)),L(11.8,11.3,E(0,3.4,u)),0,.45,-.4);J.slice(1).forEach(a=>goyang(u,a,.04));goyang(u,HB,.12);ap=.06}
 else{                                        // ---- jenama dan tawaran
  cahaya(2.9,1.6,.75,0);O.mj.visible=true;O.mj.position.y=-1.62;O.lb.position.y=2.6;O.lg.visible=true;const e=LT(.05,1.1,u);O.lg.position.set(0,2.12+4.6*(1-LT(.05,.95,u)),-.4);O.lg.scale.setScalar(.80);O.lg.rotation.set(papan(0,u,.35),0,.35*papan(0,u,.4)+.006*sin(u*1.3));
  if(TX){TX.visible=u>.95;TX.position.set(0,.22,.1);TX.scale.setScalar(L(1.9,1,OUT(.95,1.17,u)));TX.rotation.y=.04*sin(u*1.3)}
  const KP=[[-1.35,-1.14,.4,-.10,.62],[1.35,-1.14,.4,.14,.62],[-.72,-.94,-.3,.05,.58],[.72,-.94,-.3,-.08,.58],[0,-1.18,.8,.02,.68]];O.kc.forEach((m,i)=>{const [x,y,z,r,k]=KP[i],q=LT(.4+i*.09,1.3+i*.09,u);m.visible=true;const kb=[[-1.32,.75,-.34],[1.32,.75,-.26],[-.70,-.35,-.28],[.70,-.35,-.36],[0,1.15,-.31]][i],d=OUT(.35+i*.1,.85+i*.1,u);m.position.set(kb[0],-1.36+3.6*(1-d)*(1-d)+(1-d)*2.2,kb[1]);m.rotation.set(L(-2.4,-.62,d),0,kb[2]+L(1.6,0,d));m.scale.setScalar(k*.86)});
  cam(.3*sin(u*.6),2.1,L(13.6,13.1,E(0,5,u)),0,-.10,0);ap=.05}
 return ap}
const gold=2.39996,rt3=new THREE.Vector3(),up3=new THREE.Vector3();
const gambar3=t=>{const n=N,F=3;mAdd.uniforms.k.value=1/n;R.setRenderTarget(BF);R.setClearColor(0,1);R.clear();for(let i=0;i<n;i++){const ts=F<3?t:t+(i/n-.25)*(.62/30),ap=pose(Math.max(B[TB].mula,ts)),j=(i*7)%n,r=F<3?0:Math.sqrt((j+.5)/n)*ap,a=j*gold,tg=V.clone();C.lookAt(tg);C.updateMatrixWorld();rt3.setFromMatrixColumn(C.matrixWorld,0);up3.setFromMatrixColumn(C.matrixWorld,1);C.position.addScaledVector(rt3,Math.cos(a)*r).addScaledVector(up3,Math.sin(a)*r);C.lookAt(tg);C.setViewOffset(PW,PH,((i*.618)%1)-.5,((i*.382)%1)-.5,PW,PH);
 R.autoClear=true;R.setRenderTarget(A);R.render(S,C);R.autoClear=false;qm.material=mAdd;R.setRenderTarget(BF);R.render(qs,qc)}R.autoClear=true;qm.material=mCp;R.setRenderTarget(Bm);R.render(qs,qc);qm.material=mOut;mOut.uniforms.s.value=t%7;mOut.uniforms.e.value=E(0,.25,t)*.6+.4;R.setRenderTarget(null);R.render(qs,qc);R.getContext().finish()};

SC.kosong={X:1.75,D:4.7};SC.terbang={D:2.6};SC.isi={X:4.78,D:5.7};SC.goreng={X:1.8,D:3.3};SC.penuh={X:.95,D:3.6};SC.habis={X:3.3,D:4.4};SC.penutup={};
window.sedia=async()=>{await bina();const e=document.createElement('style');e.textContent=`#zc{background:${WR.kuat};color:${kon(WR.gelap,WR.kuat,4.5)}}`;document.head.append(e)};
function lukis(t,i,b){const p=b.jenis=='penutup',U=u;[['kp90',b.teks,1.5],['zc',b.butang,2.1]].forEach(([id,s,a])=>{const e=document.getElementById(id);if(!p||!s){e.style.opacity=0;return}if(e.textContent!=s){e.textContent=s;let f=id=='zc'?25:33;do{e.style.fontSize=f+'px';f--}while(e.scrollWidth>e.clientWidth+1&&f>14)}
 if(id=='kp90'){const k=1-Math.pow(1-cl((U-a)/.45),3);e.style.opacity=U>a?k:0;e.style.transform=`translateY(${(1-k)*26}px)`}else{const c=U<a?0:1-Math.exp(-7*(U-a))*cos(9*(U-a));e.style.opacity=U>a?1:0;e.style.transform=`translateY(${(1-c)*170}px) scale(${1+.018*sin(Math.max(0,U-2.8)*5)})`}});
 R.setClearColor(0,1);gambar3(t)}
"""
