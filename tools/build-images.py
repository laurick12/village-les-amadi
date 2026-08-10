"""Prépare les images web à partir des visuels fournis par le client.
- Recadre aux ratios utilisés par le site (avec cadrage vertical réglable)
- Exporte en WebP + JPEG de repli
- Génère logo, favicon et image de partage Open Graph
"""
import os, sys
from PIL import Image

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
IMG = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "images"))
SRC = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets-sources"))


SRC = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets-sources"))


def recadrer(im, ratio, biais=0.5):
    """Recadre au ratio voulu. biais=0 garde le haut, 1 garde le bas, 0.5 centre."""
    w, h = im.size
    cible_h = w / ratio
    if cible_h <= h:
        haut = int((h - cible_h) * biais)
        return im.crop((0, haut, w, haut + int(cible_h)))
    cible_w = int(h * ratio)
    gauche = int((w - cible_w) / 2)
    return im.crop((gauche, 0, gauche + cible_w, h))


def exporter(im, nom, largeur, ratio, biais=0.5, q=82):
    out = recadrer(im.convert("RGB"), ratio, biais)
    if out.width > largeur:
        out = out.resize((largeur, max(1, int(largeur / ratio))), Image.LANCZOS)
    out.save(os.path.join(IMG, nom + ".webp"), "WEBP", quality=q, method=6)
    out.save(os.path.join(IMG, nom + ".jpg"), "JPEG", quality=q, optimize=True, progressive=True)
    ko = os.path.getsize(os.path.join(IMG, nom + ".webp")) / 1024
    print(f"  {nom}: {out.width}x{out.height}  webp {ko:.0f} Ko")


ceremonie = Image.open(os.path.join(SRC, "src-ceremonie.png"))
piscine = Image.open(os.path.join(SRC, "src-piscine-paillotes.png"))
chapiteau = Image.open(os.path.join(SRC, "src-chapiteau.jpeg"))

print("Photos du site :")
# Héros : cadrage haut pour garder l'arche fleurie et les lustres
exporter(ceremonie, "hero-village", 1400, 16 / 9, biais=0.30)
exporter(ceremonie, "ceremonie-jardin", 1100, 3 / 2, biais=0.28)
exporter(ceremonie, "allee-ceremonie", 900, 3 / 2, biais=0.62)

exporter(piscine, "bar-paillote-vip", 1200, 3 / 2)
exporter(piscine, "jardins-village", 1200, 16 / 9, biais=0.45)
exporter(chapiteau, "chapiteau-mariage", 950, 4 / 3)

# ---- Logo ----------------------------------------------------------------
logo = Image.open(os.path.join(SRC, "logo-village-les-amadi.png")).convert("RGBA")
bbox = logo.split()[3].getbbox()
if bbox:
    logo = logo.crop(bbox)

for w in (320, 640):
    l = logo.copy()
    l.thumbnail((w, w), Image.LANCZOS)
    l.save(os.path.join(IMG, f"logo-{w}.png"), "PNG", optimize=True)
    print(f"  logo-{w}.png: {l.width}x{l.height}")

fav = Image.new("RGBA", (512, 512), (255, 253, 248, 255))
l = logo.copy()
l.thumbnail((470, 470), Image.LANCZOS)
fav.paste(l, ((512 - l.width) // 2, (512 - l.height) // 2), l)
fav.convert("RGB").save(os.path.join(IMG, "favicon.png"), "PNG", optimize=True)
fav.convert("RGB").resize((180, 180), Image.LANCZOS).save(
    os.path.join(IMG, "apple-touch-icon.png"), "PNG", optimize=True)
print("  favicon.png + apple-touch-icon.png")

# Image de partage Open Graph : photo de cérémonie assombrie + logo
og = recadrer(ceremonie.convert("RGB"), 1200 / 630, 0.30).resize((1200, 630), Image.LANCZOS)
og = Image.alpha_composite(og.convert("RGBA"),
                           Image.new("RGBA", (1200, 630), (24, 46, 32, 140)))
l = logo.copy()
l.thumbnail((400, 400), Image.LANCZOS)
og.paste(l, ((1200 - l.width) // 2, (630 - l.height) // 2), l)
og.convert("RGB").save(os.path.join(IMG, "og-village-les-amadi.jpg"), "JPEG",
                       quality=86, optimize=True)
print("  og-village-les-amadi.jpg: 1200x630")
