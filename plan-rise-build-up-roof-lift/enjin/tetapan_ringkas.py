# Contoh rumah lain: segi empat, dua bilik, satu bumbung besar, tanpa narrator. Penerangan setiap tetapan ada dalam tetapan.py.
from tetapan import *
NAMA="rumah-ringkas"; NAMA_BISNES="Bina Rumah Seri"; KAD=("860 kaki persegi","2 bilik tidur, 1 bilik air"); LOGO=None; SKALA_PLAN=1
TINGGI, CERUN, CUCUR = 3.5, 28, .7; DEPAN = 8
WARNA=dict(dinding="#f3e3c8",panel="#7a4a2c",batu="#8a8f92",pintu="#6b3b22",genting="#9a4a35")
BLOK=[(0,0,10,8)]
DINDING=[("x",8,1,0,10,[(1,2.6,.9,2.6,""),(4.2,5.1,0,2.4,"pintu"),(7,8.6,.9,2.6,"")]),("x",0,-1,0,10,[(1.2,2.4,.9,2.6,""),(7.6,8.8,.9,2.6,""),(4.4,5,2,2.6,"kecil")]),
("z",0,-1,0,8,[(5,6.4,.9,2.6,"")]),("z",10,1,0,8,[(5,6.4,.9,2.6,""),(1.4,2.6,.9,2.6,"")]),
("z",6,0,0,8,[(2.2,3.05,0,2.4,"d",1,1),(4.6,5.45,0,2.4,"d",1,1)]),("x",4,0,6,10,[]),("x",2.6,0,3.8,6,[]),("z",3.8,0,0,2.6,[(1.6,2.35,0,2.4,"d",1,1)])]
BILIK=[("Ruang tamu","lain",[(0,2.6,6,8)],None),("Dapur","lain",[(0,0,3.8,2.6)],None),("Bilik air","air",[(3.8,0,6,2.6)],None),("Bilik 1","tidur",[(6,4,10,8)],None),("Bilik 2","tidur",[(6,0,10,4)],None)]
BUMBUNG=[dict(rabung="x",tengah=4,separuh=4,mula=-.7,tamat=10.7,dinding_mula=0,dinding_tamat=10,rabung_penuh=True),dict(rabung="z",tengah=4.65,separuh=1.5,mula=4,tamat=10.5,dinding_tamat=9.8)]
ANJUNG=[(3.2,8,6.1,9.9,"depan",.35)]
LANTAI_LUAR=[(3.2,8,6.1,9.9,.2),(3.4,9.9,5.9,18)]
PANEL=[("x",8,1,5.3,5.9,.1,2.6,"gelap")]
PERABOT=[("sofa",.2,3.6,1.05,6,"kiri"),("tv",5.4,6.2,5.85,7.6,"kanan"),("meja_kopi",1.6,4.3,2.2,5.3),("kabinet",.2,.15,2.8,.72,"atas"),("peti_ais",3.0,.15,3.6,.75,"atas"),("tandas",4.1,.15,4.5,.9,"atas"),("sinki",5.2,.15,5.7,.6),("katil",8.1,5,9.85,6.9,"kanan"),("almari",6.4,7.3,8.4,7.85,"bawah"),("katil",7.6,.15,9.2,2.1,"atas")]
POKOK=[(7,9,.4),(8,9.1,.42),(9,9,.4)]
TITIK_AIR=[(1,.4),(4.3,.4),(5.45,.4)]; FIUS=(5.5,7.9); SUARA=None; TITIK={}
LABEL=dict(LABEL,genting=("Genting","Cerun 28 darjah"))
