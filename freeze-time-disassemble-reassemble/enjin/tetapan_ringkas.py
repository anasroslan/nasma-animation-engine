# Enjin kapal terbang, versi ringkas tanpa narrator. Semua lain sama dengan tetapan.py.
from tetapan import *
from tetapan import LABEL as _L
NAMA, SUARA, POTONG = "enjin-kapal-ringkas", None, None
JADUAL = [(0, 0), (2.2, 1.6), (4, 2.7), (6, 4.2), (7, 5.6), (11.4, 9.4), (12.6, 10.2), (16.7, 14.0), (18, 15.0), (21.9, 18.8), (22.75, 19.6), (26.8, 23.5), (27.4, 24.0), (29.2, 26.9), (29.7, 27.6), (31.9, 31.0), (35.3, 34.2), (36.6, 35.3), (39.4, 37.9), (42, 39.8)]
LABEL = [[n, a, b, p, [[*d[:3], a + .2 + .15 * (i0 > 1) + .45 * i] for i, d in enumerate(D)]] for i0, ((n, _, _, p, D), (a, b)) in enumerate(zip(_L, [(2.6, 4.6), (4.6, 6.1), (10.4, 14.0), (15.1, 18.8), (19.7, 23.5), (24.0, 26.95), (27.7, 31.0)]))]
