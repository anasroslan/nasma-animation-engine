# Tangkap satu page penuh pada lebar phone, jadi satu gambar panjang yang boleh discroll dalam video. Jangan ubah.
import pathlib
SINI = pathlib.Path(__file__).parent
def tangkap(alamat, keluar, tinggi=3200):
    from playwright.sync_api import sync_playwright
    k = pathlib.Path(keluar); k = k if k.is_absolute() else (SINI / k).resolve(); k.parent.mkdir(parents=True, exist_ok=True); u = alamat if "://" in alamat else pathlib.Path(alamat).resolve().as_uri()
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome"); g = b.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=2); g.goto(u, wait_until="load", timeout=60000); g.wait_for_timeout(1200); h = min(tinggi, g.evaluate("document.documentElement.scrollHeight"))
        for y in range(0, h, 500): g.evaluate(f"scrollTo(0,{y})"); g.wait_for_timeout(140)      # supaya gambar dan animation dalam page sempat muncul
        g.evaluate("scrollTo(0,0)"); g.wait_for_timeout(500)
        g.evaluate("document.querySelectorAll('body *').forEach(e=>{if(getComputedStyle(e).position=='fixed')e.style.display='none'})")      # butang terapung akan berulang bila discroll
        g.screenshot(path=str(k), full_page=True, type="jpeg", quality=86, clip={"x": 0, "y": 0, "width": 390, "height": h}); b.close()
    print("Page siap ditangkap:", k, f"| tinggi {h} px")
