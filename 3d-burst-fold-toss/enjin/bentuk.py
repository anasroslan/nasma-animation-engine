# Foto 2D jadi bentuk 3D: tebal di tengah, nipis di tepi. Jangan ubah.
import base64, io, pathlib, numpy as np, cv2
from PIL import Image, ImageFilter
SINI = pathlib.Path(__file__).parent
def uri(im, fmt="PNG"):
    b = io.BytesIO(); im.save(b, fmt, quality=92); return f"data:image/{fmt.lower()};base64,"+base64.b64encode(b.getvalue()).decode()
def b64(z): return base64.b64encode(z.astype("<f4").tobytes()).decode()
def buka(p, had=1500):
    im = Image.open(SINI/p); im = im.convert("RGBA")
    if max(im.size) > had: k = had/max(im.size); im = im.resize((round(im.width*k), round(im.height*k)), Image.LANCZOS)
    if im.getchannel("A").getextrema()[0] > 200: raise SystemExit(f"{p} masih ada latar. Buang latar dulu: python enjin/buat.py potong")
    return im
def bleed(im):          # warna tepi dilebarkan supaya tiada garis gelap di siluet
    o = np.asarray(im.convert("RGB")).astype(np.float32); m = (np.asarray(im)[..., 3] > 200).astype(np.float32); acc = o*m[..., None]
    for r in (3, 8, 20):
        q = (2*r+1, 2*r+1); s = cv2.blur(acc, q); w = cv2.blur(m, q); f = (m < .5) & (w > .02); acc[f] = s[f]/w[f][:, None]; m[f] = 1
    return Image.fromarray(np.dstack([acc.clip(0, 255).astype("uint8"), np.asarray(im)[..., 3]]), "RGBA")
def relief(im, gw=150, detail=.035, belah=None, rongga=None, tepi=True):
    if belah is not None: a, b = belah; im = im.crop((int(a*im.width), 0, int(b*im.width), im.height)); im = im.crop(im.getchannel("A").point(lambda v: 255*(v > 40)).getbbox())
    W0, H0 = im.size; p = 12; q = Image.new("RGBA", (W0+2*p, H0+2*p)); q.paste(im, (p, p)); im = bleed(q)
    if im.height > im.width: gw = round(gw*im.width/im.height)
    gh = round(gw*im.height/im.width); s = im.resize((gw, gh), Image.LANCZOS); M = np.asarray(s)[..., 3] > 110; z = np.zeros((gh, gw), np.float32); K = np.float32([[0, .25, 0], [.25, 0, .25], [0, .25, 0]])
    for _ in range(4000): z = cv2.filter2D(z, -1, K, borderType=cv2.BORDER_CONSTANT)+1; z[~M] = 0
    z = np.sqrt(z); z /= z.max(); L = np.asarray(s.convert("L")).astype(float)/255; Lb = np.asarray(s.convert("L").filter(ImageFilter.GaussianBlur(5))).astype(float)/255; z = (z*.30+detail*(L-Lb)*np.minimum(1, z*3))*M
    if rongga:          # lubang ditolak masuk supaya cahaya ikut bentuknya
        x, y, rx, ry = rongga; Y, X = np.mgrid[0:gh, 0:gw]; X = (X/gw*im.width-p)/W0; Y = (Y/gh*im.height-p)/H0; d = np.clip(1-np.sqrt(((X-x)/rx)**2+((Y-y)/ry)**2), 0, 1); d = d*d*(3-2*d); z = np.where(z > 0, np.maximum(z-d*.10, .004), 0)
    if tepi: d = cv2.distanceTransform((z > 0).astype("uint8"), cv2.DIST_L2, 5); k = np.clip((d-1)/7, 0, 1); z = np.where(z > 0, np.maximum(z*np.sqrt(k*(2-k)), .0005), 0)
    return {"w": gw, "h": gh, "z": b64(z), "img": uri(im)}
def alas(p):            # bahan bulat rata (doh, kulit, kain): jejari tepi sebenar ikut sudut
    im = buka(p, 1200); s = round(max(im.size)/.86); q = Image.new("RGBA", (s, s)); q.paste(im, ((s-im.width)//2, (s-im.height)//2)); g = np.asarray(q)[..., 3] > 128; ys, xs = np.where(g); cx, cy = xs.mean(), ys.mean(); R = []
    for i in range(96):
        a = i/96*2*np.pi; r = 0
        while r < s and g[int(np.clip(cy+r*np.sin(a), 0, s-1)), int(np.clip(cx+r*np.cos(a), 0, s-1))]: r += 1
        R.append(round((r-3)/s, 4))
    return {"img": uri(bleed(q).convert("RGB"), "JPEG"), "cx": cx/s, "cy": cy/s, "R": R}
def dulang(p):
    im = buka(p, 1200); g = (np.asarray(im)[..., 3] > 128).astype(np.uint8); H, W = g.shape; d = cv2.distanceTransform(cv2.copyMakeBorder(g, 1, 1, 1, 1, cv2.BORDER_CONSTANT), cv2.DIST_L2, 5)[1:-1, 1:-1]/W
    z = np.where(g > 0, np.interp(d, [0, .012, .035, .10], [.05, .085, .085, .004]), 0).astype(np.float32); gw = 190; gh = round(gw*H/W); return {"w": gw, "h": gh, "z": b64(cv2.resize(z, (gw, gh), interpolation=cv2.INTER_AREA)), "img": uri(bleed(im))}
def papan(p, panel):    # papan tanda kosong. panel = (kiri, atas, kanan, bawah) dalam pecahan, tempat logo
    im = buka(p); a = np.asarray(im)[..., 3]; H, W = a.shape; gw = 230; gh = round(gw*H/W); g = (a > 128).astype(np.uint8); z = np.minimum(cv2.distanceTransform(g, cv2.DIST_L2, 5)/26, 1)**.5*.10; Y, X = np.mgrid[0:H, 0:W]; x0, y0, x1, y1 = panel
    k = np.clip(np.minimum.reduce([X-x0*W, x1*W-X, Y-y0*H, y1*H-Y])/9, 0, 1); z = np.where(g > 0, z*(1-k)+.045*k, 0).astype(np.float32); return {"w": gw, "h": gh, "z": b64(cv2.resize(z, (gw, gh), interpolation=cv2.INTER_AREA)), "img": uri(bleed(im)), "panel": list(panel), "tengah": (y0+y1)/2}
def latar(p, w, kabur, potong=None):
    im = Image.open(SINI/p).convert("RGB")
    if potong: im = im.crop([int(a*b) for a, b in zip(potong, im.size*2)])
    im = im.resize((w, round(w*im.height/im.width)), Image.LANCZOS); return uri(im.filter(ImageFilter.GaussianBlur(kabur)) if kabur else im, "JPEG")
def dalam(p, d=None):   # foto penuh jadi babak yang ada kedalaman. d = gambar kelabu, cerah = dekat
    im = Image.open(SINI/p).convert("RGB"); im = im.resize((1080, round(1080*im.height/im.width)), Image.LANCZOS); h = min(im.height, 1920); im = im.crop((0, (im.height-h)//2, 1080, (im.height+h)//2)); gw = 260; gh = round(gw*im.height/1080)
    if d: z = np.asarray(Image.open(SINI/d).convert("L").resize((gw, gh), Image.LANCZOS)).astype(np.float32)/255
    else: v = np.linspace(0, 1, gh)[:, None]; z = np.repeat(.10+np.clip((v-.35)/.65, 0, 1)*.6, gw, 1).astype(np.float32)
    return {"w": gw, "h": gh, "z": b64(z), "img": uri(im, "JPEG")}
def timbun(ps):         # isi bertimbun, dibina dari gambar isi yang sama
    R = np.random.default_rng(5); W = Image.new("RGBA", (700, 700)); ks = [buka(p, 260) for p in ps]; pt = sorted([(r*np.cos(a), r*np.sin(a), r) for r, a in zip(np.sqrt(R.random(110))*265, R.random(110)*6.283)], key=lambda q: -q[2])
    for i, (x, y, r) in enumerate(pt):
        k = ks[i % len(ks)]; s = 125/max(k.size); k = k.resize((max(1, round(k.width*s)), max(1, round(k.height*s))), Image.LANCZOS).rotate(R.random()*360, expand=True, resample=Image.BICUBIC); q = .72+.28*(1-r/265); b = Image.eval(k.convert("RGB"), lambda v: int(v*q)); b.putalpha(k.getchannel("A")); W.alpha_composite(b, (int(350+x-k.width/2), int(350+y-k.height/2)))
    return W
