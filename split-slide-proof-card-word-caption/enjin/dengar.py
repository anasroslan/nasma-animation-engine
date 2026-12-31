# Transkrip setiap perkataan dan senarai potongan dalam video. Jangan ubah.
import json, subprocess
def panjang(f): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)], capture_output=True, text=True, check=True).stdout)
def beza(f, fps):
    """Beza setiap bingkai dengan bingkai sebelumnya."""
    import numpy as np
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-an", "-vf", f"fps={fps},scale=90:160,format=gray", "-f", "rawvideo", "-"], capture_output=True, check=True).stdout, np.uint8).reshape(-1, 14400).astype(np.int16)
    return np.array([0]+[np.abs(q-p).mean() for p, q in zip(x, x[1:])])
def rentak(f):
    """60 kalau rakaman asal 50 fps ke atas, supaya pergerakan muka tak berubah. Selain tu 30."""
    a, b = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=avg_frame_rate", "-of", "csv=p=0", str(f)], capture_output=True, text=True, check=True).stdout.strip().split(",")[0].split("/"); return 60 if int(a)/int(b) > 45 else 30
def potongan(f, fps=30):
    """Saat rakaman bertukar, supaya bukti masuk tepat pada potongan. Potongan = beza yang jauh lebih besar daripada gerakan di kiri dan kanannya."""
    import numpy as np
    d = beza(f, fps)
    return [round(i/fps, 2) for i in range(1, len(d)) if d[i] > 2.5 and d[i] == d[max(0, i-3):i+4].max() and d[i] > 3*np.median(np.r_[d[max(1, i-8):i], d[i+1:i+9]])]
def kata(f, simpan, bahasa="ms"):
    if simpan.exists() and simpan.stat().st_mtime > f.stat().st_mtime: return json.loads(simpan.read_text(encoding="utf-8"))
    from faster_whisper import WhisperModel
    m = WhisperModel("small", device="cpu", compute_type="int8"); s, _ = m.transcribe(str(f), language=bahasa, word_timestamps=True, condition_on_previous_text=False)
    k = [[round(w.start, 2), round(w.end, 2), w.word.strip()] for x in s for w in x.words]
    for i in range(len(k)-1, 0, -1):      # "berjam" + "-jam" jadi satu perkataan
        if k[i][2][:1] == "-": k[i-1][1] = k[i][1]; k[i-1][2] += k.pop(i)[2]
    simpan.write_text(json.dumps(k, ensure_ascii=False), encoding="utf-8"); return k
def kapsyen(k):
    """Satu hingga tiga perkataan setiap kapsyen, putus pada koma, titik atau ruang senyap."""
    o, b = [], []
    for i, (a, z, w) in enumerate(k):
        b.append((a, w)); depan = i+1 < len(k) and k[i+1][2].lower() in ("yang", "dan", "untuk", "dengan", "malah", "jadi", "tapi", "supaya", "sebab", "kalau", "bila", "sampai"); habis = (depan and len(b) > 1) or i+1 == len(k) or w[-1:] in ",.?!" or k[i+1][0]-z > .25
        if habis or len(b) == 3 or sum(len(x[1])+1 for x in b) > 13: o.append((b[0][0], " ".join(x[1].strip(",.?!") for x in b).upper())); b = []
    return o
