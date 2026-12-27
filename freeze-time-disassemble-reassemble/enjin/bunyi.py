# Letak setiap bunyi pada saat gerakan dia, kemudian narrator di atas. Jangan ubah.
import re, json, wave, subprocess, pathlib, numpy as np
from suara import baca as _baca
SINI = pathlib.Path(__file__).parent; SR = 44100
def fail(f):
    p = SINI / f
    if not p.exists(): raise SystemExit(f"Bunyi tiada: {f}")
    return _baca(p).astype(float)
def rms(x): return np.sqrt((x**2).mean()+1e-12)
def tapis(x,lo=0,hi=20000):
    F=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(F/(1+(f/hi)**4)*(1-1/(1+(f/max(lo,1))**4) if lo else 1),len(x))
def lap(x,g=.35):   # sambung hujung ke mula supaya boleh diulang
    k=int(g*SR); r=np.linspace(0,1,k); y=x[:-k].copy(); y[:k]=x[:k]*np.sqrt(r)+x[-k:]*np.sqrt(1-r); return y
def main(x,n,laju): # main berulang ikut kelajuan (nada naik turun)
    p=np.cumsum(np.broadcast_to(laju,n))%(len(x)-1); return np.interp(p,np.arange(len(x)),x)
def lengkung(n,T): return np.interp(np.arange(n)/SR,*zip(*T))
def hujung(x,a=.004,b=.05): x=x.copy(); k=int(a*SR); x[:k]*=np.linspace(0,1,k); k=int(b*SR); x[-k:]*=np.linspace(1,0,k); return x
def ketuk(s,t0,d,nada=1): x=s[int((t0-.02)*SR):int((t0+d)*SR)]; x=hujung(np.interp(np.arange(0,len(x)-1,nada),np.arange(len(x)),x),b=min(.12,d*.5)); return x/np.abs(x).max()
def _latar(V,x,t0,t1,db,env,laju=1.):  # bunyi yang berterusan: masa cerita t0..t1, env = [(masa cerita, kuat 0..1)]
    a,b=V(t0),V(t1); n=int((b-a)*SR); y=main(lap(x),n,laju if np.isscalar(laju) else lengkung(n,[(V(t)-a,v) for t,v in laju])); y=y/rms(y)*lengkung(n,[(V(t)-a,v) for t,v in env]); return y,a,db
def penuh(x): L=.8; b=np.abs(x); return np.where(b>L,np.sign(x)*(L+(.94-L)*np.tanh((b-L)/(.94-L))),x)
def tulis(x,f): w=wave.open(str(f),"wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype("<i2").tobytes()); w.close()
def ketukan(x):   # cari setiap ketukan dalam satu rakaman, supaya bunyi baru pun boleh diguna terus
    h=int(.01*SR); e=np.array([rms(x[i:i+h]) for i in range(0,len(x)-h,h)]); n=np.maximum(0,np.diff(e,prepend=0)); o=[]
    for i in np.argsort(-n):
        if n[i]<n.max()*.18: break
        if all(abs(i-j)>14 for j in o): o.append(i)
    return sorted(max(.02,i*.01) for i in o) or [.02]

def kapal(t,m,M,letak):
    V=m.video; latar=lambda *a,**k:_latar(V,*a,**k); DUR=m.DUR
    js=(SINI/"jet.js").read_text(encoding="utf-8"); jadual=lambda n:json.loads(re.sub(r"(\w+):",r'"\1":',re.search(rf"const {n}=(\{{.*?\}});",js).group(1))); B,C=jadual("BUKA"),jadual("TUTUP")
    S={k:(fail(t.BUNYI[k]) if t.BUNYI.get(k) else np.random.default_rng(1).normal(0,1e-6,9*SR)) for k in "landasan penutup buka cantum kipas pemampat api turbin berlepas".split()}
    # 1 kapal masuk, kemudian masa beku: enjin makin perlahan dan makin tenggelam
    y,a,db=latar(S["landasan"][:int(6.4*SR)],0,6.6,-21,[(0,.12),(1.2,.85),(2.2,1),(3.8,.95),(4.6,.7),(6.6,0)],[(0,1.06),(2.2,1),(3.9,1),(5.6,.42),(6.6,.35)])
    g=tapis(y,hi=260); m=lengkung(len(y),[(0,0),(V(3.8),0),(V(4.9),1),(V(6.6),1)]); letak(y*(1-m)+g*m*1.3,a,db)
    # dengung halus sepanjang masa beku, supaya tak kosong
    y,a,db=latar(tapis(S["turbin"][SR:int(4.8*SR)],hi=750),4.6,35.8,-32,[(4.6,0),(6.2,1),(34,1),(35.8,0)],[(4.6,.42),(11,.5),(27,.62),(33,.7),(35.8,.55)]); letak(y,a,db)
    # 2 selak penutup, kemudian satu ketukan logam bagi setiap bahagian yang keluar. Nada naik sikit demi sikit
    K=[.81,1.1,1.44,1.61,2.36,2.5,2.84,.65]
    for t0,t in((1.04,V(7.0)-.32),(1.4,V(7.0)+.02)): letak(ketuk(S["penutup"],t0,.3),t,-9)
    t=V(7.32); letak(ketuk(S["penutup"],2.07,.7,.92),t,-8)
    U=["kap2A","terasA","mulut","kipas","gelang","booster","pemampat","bakar","turbin1","turbin2","ekzos"]
    for i,n in enumerate(U):
        s,e=B[n]; t=V(s+(e-s)*.2); letak(ketuk(S["buka"],K[i%8],.24,.82+.055*i),t,-8-(i%2),-.35+.07*i)
    # 3 bunyi kerja setiap bahagian, ikut masa label
    kp=S["kipas"][int(1.*SR):int(3.7*SR)]; kp=kp/np.interp(np.arange(len(kp)),np.arange(0,len(kp),2205),[rms(kp[i:i+8820]) for i in range(0,len(kp),2205)])
    y,a,db=latar(kp,11.9,18.2,-25,[(11.9,0),(12.9,1),(16.2,1),(18.2,0)],[(11.9,.6),(13.2,.95),(16.4,1),(18.2,.8)]); letak(y,a,db)
    y,a,db=latar(S["pemampat"][int(.45*SR):int(3.95*SR)],16.8,23.2,-25,[(16.8,0),(18,.8),(21.6,1),(23.2,0)],[(16.8,.7),(18.2,.85),(21.8,1.5),(23.2,1.3)]); letak(y,a,db)
    ap=S["api"]; letak(hujung(ap[int(.5*SR):int(1.05*SR)],b=.25)*1.2,V(22.7)-.09,-1)
    y,a,db=latar(ap[int(1.1*SR):int(4.8*SR)],22.75,28.2,-21.5,[(22.75,0),(23.2,1),(26.6,1),(28.2,0)],1.05); letak(y,a,db)
    y,a,db=latar(S["turbin"][int(1.*SR):int(4.8*SR)],26.6,32.6,-23.5,[(26.6,0),(27.5,1),(29.4,.9),(31.2,.75),(32.6,0)],[(26.6,.7),(27.8,1),(29.5,1.1),(31.2,1.35),(32.6,.8)]); letak(y,a,db)
    y,a,db=latar(kp,30.8,33.2,-27,[(30.8,0),(31.5,1),(32.2,.8),(33.2,0)],[(30.8,.7),(31.6,1.1),(33.2,.7)]); letak(y,a,db)
    # 4 cantum balik: ketukan kunci rapat, paling akhir penutup terkunci kuat
    K2=[.91,1.74,2.1,2.47,3.95,1.02,1.67]
    for i,n in enumerate(["ekzos","turbin2","turbin1","bakar","pemampat","booster","gelang","kipas","terasA","mulut","kap2A"]):
        s,e=C[n]; t=V(e-(e-s)*.14); letak(ketuk(S["cantum"],K2[i%7],.26,1.22-.04*i),t,-7-(i%2),.35-.07*i)
    t=V(C["kapA"][1]-.12); letak(ketuk(S["cantum"],2.97,.85,.9),t,-2.5)
    # kipas pusing makin laju lepas penutup terkunci
    y,a,db=latar(kp,35.3,38.4,-23,[(35.3,0),(36,.5),(37.2,1),(37.9,.8),(38.4,0)],[(35.3,.45),(36.6,.75),(38.4,1.5)]); letak(y,a,db)
    # 5 masa bergerak balik: enjin naik penuh, lalu dekat, hilang
    bl=S["berlepas"]; n=len(bl); a=V(38.7)-3.1; e=lengkung(n,[(0,.25),(.5,.6),(1.6,1),(DUR-a-1.8,1),(DUR-a-.02,.06),(n/SR,0)]); letak(bl/rms(bl[int(2.5*SR):int(3.7*SR)])*e,a,-15.5)

def benda(t,m,M,letak):
    Q=t.MASA; b=t.BUNYI; n=len(t.BAHAGIAN); latar=lambda *a,**k:_latar(m.video,*a,**k)
    if b.get("masuk"): x=fail(b["masuk"]); x=x/np.abs(x).max(); letak(hujung(x[:int(3.5*SR)],.02,.6),0,-9)
    if b.get("dengung"): a,z=Q["beku"],Q["hidup"]+1; y,a,db=latar(tapis(fail(b["dengung"]),hi=750),a,z,-32,[(a,0),(a+1.5,1),(z-1.5,1),(z,0)]); letak(y,a,db)
    for nm,(s,e),naik in(("buka",Q["buka"],1),("cantum",Q["cantum"],-1)):
        if not b.get(nm): continue
        x=fail(b[nm]); K=ketukan(x); sb=(e-s)*.5
        for i in range(n):
            j=i/max(1,n-1) if naik>0 else 1-i/max(1,n-1); mula=s+(e-s-sb)*j; tt=mula+sb*(.2 if naik>0 else .86); urut=i if naik>0 else n-1-i
            letak(ketuk(x,K[urut%len(K)],.26,.85+.05*i if naik>0 else 1.2-.04*urut),tt,-8 if naik>0 else -6.5,(-.35+.7*i/max(1,n-1)))
    if b.get("pergi"): x=fail(b["pergi"]); x=x/np.abs(x).max(); letak(hujung(x[:int((m.DUR-Q["hidup"])*SR)],.4,.8),Q["hidup"],-9)
    if b.get("detik"):   # satu detik setiap kali sauh berhentak, ikut MASA.jalan. Sebelum beku dan selepas hidup, laju sebenar
        x=fail(b["detik"]); K=ketukan(x); hz=2*getattr(t,"MESIN",{}).get("hz",4); T=np.arange(int(m.DUR*1000))/1000; sm=lambda a,z: (lambda u: u*u*(3-2*u))(np.clip((T-a)/(z-a),0,1))
        jalan=lambda J: sum(l*sm(p,p+.5)*(1-sm(q-.5,q)) for p,q,l in J)+0*T
        for J,db in ((Q.get("jalan",[]),-13),([[-1,Q["beku"]+.25,1],[Q["hidup"],m.DUR+1,1]],-19)):
            v=jalan(J); n=np.floor(np.cumsum(v)/1000*hz)
            for c,i in enumerate(np.nonzero(np.diff(n)>0)[0]): letak(ketuk(x,K[c%len(K)],.10,1 if c%2 else .94),T[i],db-(9 if v[i]>1.5 else 0)-4*max(0,1-T[i]/.6)-(4 if J[0][0]<0 and T[i]>m.DUR-.6 else 0))
    for f,kuat,env in b.get("kerja",[]): y,a,db=latar(fail(f),env[0][0],env[-1][0],kuat,env); letak(y,a,db)
    for q in b.get("tambah",[]): x=fail(q[0]); x=x/np.abs(x).max(); letak(hujung(x,.02,.3),q[1],q[2] if len(q)>2 else -12)   # [fail, saat, kuat dB]

def campur(t,m,keluar):
    N=int(m.DUR*SR); M=np.zeros((N+SR*3,2))
    def letak(x,t,db=0,pan=0):
        i=int(t*SR); j=max(0,-i); x=x[j:]*10**(db/20); i=max(i,0); x=x[:len(M)-i]; a=(pan+1)*np.pi/4; M[i:i+len(x),0]+=x*np.cos(a)*1.41; M[i:i+len(x),1]+=x*np.sin(a)*1.41
    (kapal if t.ADEGAN=="kapal" else benda)(t,m,M,letak); X=M[:N]; X[:882]*=np.linspace(0,1,882)[:,None]; X[-882:]*=np.linspace(1,0,882)[:,None]; X=penuh(X*10**(3/20))
    if t.SUARA:
        x=tapis(fail(t.SUARA),lo=70); v=np.zeros(N)
        for a,b,s in t.POTONG or [(0,len(x)/SR,0)]:
            y=hujung(x[int(a*SR):int(b*SR)].copy(),.01,.03); k=np.abs(y)>.02; g=.125/np.sqrt((y[k]**2).mean()) if k.any() else 0; i=int(s*SR); y=y[:max(0,N-i)]; v[i:i+len(y)]+=y*g
        h=int(.02*SR); e=np.array([rms(v[i:i+h]) for i in range(0,N,h)]); on=(e>.012).astype(float); on=(np.convolve(on,np.ones(18),"same")>0).astype(float); on=np.convolve(on,np.hanning(17)/np.hanning(17).sum(),"same"); d=np.interp(np.arange(N),np.arange(len(on))*h,on)
        X=penuh(X*(1-d*(1-10**(-9/20)))[:,None]+v[:,None])   # bunyi turun 9 dB masa narrator bercakap
    tulis(X,keluar)
