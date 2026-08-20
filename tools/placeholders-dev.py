"""Télécharge des images de substitution pour le développement.

Source : picsum.photos (photos sous licence permissive, servies par graine stable).
Ce sont des IMAGES GENERIQUES : elles servent uniquement à valider la composition
des bandeaux de section. A remplacer par de vraies photos du domaine avant la mise
en ligne (voir docs/plan-imagerie-sections.md).
"""
import io
import os
import sys
import urllib.request

from PIL import Image, ImageDraw

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
IMG = os.path.join(ROOT, "src", "images")
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                    "(KHTML, like Gecko) Chrome/126.0 Safari/537.36"}

# Graines choisies pour des photos plutot lumineuses et naturelles.
BANDEAUX = [
    ("bandeau-ceremonies", "amadi-ceremonie-jardin"),
    ("bandeau-services", "amadi-table-service"),
    ("bandeau-pourquoi", "amadi-domaine-vue"),
]

L, H = 2400, 1030  # 21:9


def teinter(im):
    """Rapproche la photo générique de la palette de la marque (vert et or chauds)."""
    base = im.convert("RGB")
    voile = Image.new("RGB", base.size, (32, 58, 38))
    base = Image.blend(base, voile, 0.16)
    return base


def marquer(im):
    """Bandeau discret pour qu'on ne confonde jamais avec une vraie photo."""
    d = ImageDraw.Draw(im, "RGBA")
    d.rectangle([0, im.height - 54, im.width, im.height], fill=(20, 40, 26, 200))
    d.text((28, im.height - 38), "IMAGE DE DEVELOPPEMENT  -  A REMPLACER AVANT MISE EN LIGNE",
           fill=(228, 206, 147, 255))
    return im


os.makedirs(IMG, exist_ok=True)
for nom, graine in BANDEAUX:
    url = f"https://picsum.photos/seed/{graine}/{L}/{H}"
    try:
        req = urllib.request.Request(url, headers=UA)
        with urllib.request.urlopen(req, timeout=90) as r:
            brut = r.read()
        im = Image.open(io.BytesIO(brut)).convert("RGB")
        im = marquer(teinter(im))
        im.save(os.path.join(IMG, nom + ".webp"), "WEBP", quality=76, method=6)
        im.save(os.path.join(IMG, nom + ".jpg"), "JPEG", quality=76,
                optimize=True, progressive=True)
        ko = os.path.getsize(os.path.join(IMG, nom + ".webp")) / 1024
        print(f"  {nom}: {im.width}x{im.height}  webp {ko:.0f} Ko")
    except Exception as e:
        print(f"  ! echec {nom}: {e!r}")

print("\nImages de developpement generees.")
print("Remplacer par de vraies photos : voir docs/plan-imagerie-sections.md")
