# Bunyi kerja (dibina guna code) pada saat setiap kejadian, kemudian narrator di atas. Jangan ubah.
import wave
import numpy as np
from suara import SINI, baca, fade
from asas import S, H1, H2
SR = 44100
def campur(t_, m, keluar):
    T = m.DUR; vids = m.video; vid = lambda t: m.video(S(t)); N = int(T*SR); q = np.zeros(N); s = np.zeros(N); r = np.random.default_rng(8); ax = lambda d: np.arange(int(d*SR))/SR
    def put(z, t, x, g): i = int(t*SR); x = x[:max(0, N-i)]; z[i:i+len(x)] += x*g
    def bis(d, w): return np.convolve(r.normal(0, 1, int(d*SR)), np.ones(w)/w, "same")*np.sqrt(w)
    if t_.SUARA:
        v = baca(SINI / t_.SUARA)
        for t, a, b in t_.AYAT or [(0, 0, len(v)/SR)]:
            y = v[int(a*SR):int(b*SR)]; k = np.abs(y) > .015
            if k.any(): put(q, t, fade(y, .012, .05), min(2.6, .15/np.sqrt((y[k]**2).mean())))
    def ketuk(f,k,d=.12,b=.25): x=ax(d); return fade((np.sin(2*np.pi*f*x)+.5*np.sin(2*np.pi*f*2.76*x))*np.exp(-x*k)+b*bis(d,5)*np.exp(-x*k*2.2),.001,.02)
    def tanah(d,w=60): x=ax(d); return fade(bis(d,w)*(.6+.4*np.sin(2*np.pi*3.1*x+r.random()*6)**2),.12,.25)
    put(s,vid(6.3),fade(bis(1.9,7)*np.sin(np.pi*ax(1.9)/1.9)**2,.1,.3),.010)                          # kertas jadi tanah
    for i in range(10): put(s,vid(7.7+i*.1),ketuk(300+20*(i%3),45),.030)                              # pancang
    put(s,vid(11),tanah(vid(12.4)-vid(11)),.022)                                                    # tanah dibuka
    for i in range(6): put(s,vid(12.4+i*.24),tanah(.42,34),.030)                                      # korek
    for i in range(7): put(s,vid(14.0)+i*.17+.05*r.random(),ketuk(1500+260*r.random(),26,.25,.05),.012) # besi
    put(s,vid(15.3),tanah(vid(17.2)-vid(15.3),24),.020)                                             # tuang konkrit
    for i in range(7): put(s,vid(20.3)+i*.16,ketuk(420,40),.022)                                      # papan rasuk
    put(s,vid(21.4),fade(bis(1.3,10),.3,.4),.010)                                                    # pasir
    for f in(22.4,22.9,23.4,23.8): put(s,vid(f),ketuk(620,34,.16,.1),.026)                             # paip
    put(s,vid(25),fade(bis(1.1,4)*(.5+.5*np.sin(2*np.pi*9*ax(1.1))**2),.1,.3),.008)                   # plastik
    for i in range(6): put(s,vid(25.6)+i*.15,ketuk(1700+200*r.random(),28,.2,.05),.010)
    put(s,vid(26.6),tanah(vid(28.1)-vid(26.6),24),.022)
    for i in range(8): put(s,vid(29.0)+i*.12,ketuk(380+30*(i%3),42),.022)                             # acuan tiang
    for i in range(9): put(s,vid(31.8)+i*.17,ketuk(170,22,.25,.3),.030)                               # rasuk atas
    a,b=vid(33.1),vid(38.8); n=30
    for i in range(n): put(s,a+(b-a)*(i+.4*r.random())/n,ketuk(760+240*r.random(),55,.09,.35),.011)     # bata
    for i in range(5): put(s,vid(41.4+i*.42),ketuk(900,60,.08),.016)                                  # wayar, paip
    for i in range(3): put(s,vid(45.7)+i*.62,fade(bis(.55,8)*np.sin(np.pi*ax(.55)/.55)**2,.05,.1),.015) # plaster
    for i in range(14): put(s,vid(48.4)+i*.17,ketuk(1050+150*(i%4),20,.3,.05),.011)                    # kekuda
    put(s,vid(50.3),fade(bis(1.2,5)*(.4+.6*np.sin(2*np.pi*7*ax(1.2))**2),.1,.3),.008)
    a,b=vid(51.7),vid(54.2); n=22
    for i in range(n): put(s,a+(b-a)*(i+.3*r.random())/n,ketuk(1250+300*r.random(),50,.1,.3),.010)      # genting
    for i in range(9): put(s,vid(55.1)+i*.17,ketuk(520,46,.12,.3),.018)                               # tingkap, panel
    for f,g in((57.8,.020),(65.2,.016)): put(s,vid(f),tanah(1.5,120),g)                                # bumbung bergerak
    x=ax(.35); put(s,vid(66.95),fade((np.sin(2*np.pi*70*x)+.4*bis(.35,30))*np.exp(-x*14),.002,.1),.050)  # bumbung duduk
    put(s,vid(69.5),ketuk(1900,120,.05,.4),.035)                                                    # suis lampu
    a=vid(55); d=vid(67.5)-a
    for t in np.arange(a,a+d,1.7): k=ax(.11); f=3300+500*r.random(); [put(s,t+r.random()*.6+j*.14,fade(np.sin(2*np.pi*(f*k+1500*k*k)),.02,.04),.0035) for j in range(3)]
    a=vid(68.4); x=ax(T-a); put(s,a,fade(np.sin(2*np.pi*4300*x)*np.clip(np.sin(2*np.pi*17*x),0,1)*(np.sin(2*np.pi*.9*x)>-.2),1.2,.6),.0045)  # cengkerik
    # tangki septik, tangki air, longkang
    put(s,vids(24.0),tanah(.9,40),.028); put(s,vids(25.45),ketuk(120,16,.35,.4),.045); put(s,vids(26.5),tanah(vids(27.2)-vids(26.5),40),.026)
    put(s,vids(54.75),ketuk(150,14,.4,.3),.040)
    for i in range(3): put(s,vids(55.0)+i*.3,ketuk(620,34,.16,.1),.020)
    put(s,vid(54.25),tanah(vid(55.4)-vid(54.25),34),.026)
    for i in range(10): put(s,vid(54.5)+i*.2,ketuk(260+30*(i%3),34,.2,.3),.022)
    s += bis(T, 60)[:N]*.0018; x = np.tanh((q+s*1.15)*1.2); x *= .89/max(1e-6, np.abs(x).max())
    with wave.open(str(keluar), "wb") as o: o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes((x*32767).astype("<i2").tobytes())
