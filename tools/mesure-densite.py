"""Mesure la densité de texte par section, pour objectiver le retour
« le site est trop chargé en texte pour un site d'événementiel »."""
import html
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
h = open(os.path.join(ROOT, "src", "index.html"), encoding="utf-8").read()

h = re.sub(r"<!--.*?-->", "", h, flags=re.S)
h = re.sub(r"<script.*?</script>", "", h, flags=re.S)

MOT = re.compile(r"[^\W\d_][\w\u2019'-]*", re.UNICODE)

rows = []
total = 0
for bloc in re.findall(r"<section\b(.*?)</section>", h, flags=re.S):
    sid = re.search(r'id="([a-z-]+)"', bloc)
    txt = html.unescape(re.sub(r"<[^>]+>", " ", bloc))
    mots = len(MOT.findall(txt))
    imgs = len(re.findall(r"<img\b", bloc))
    li = len(re.findall(r"<li\b", bloc))
    total += mots
    rows.append((sid.group(1) if sid else "(sans id)", mots, imgs, li))

print(f'{"SECTION":24}{"MOTS":>6}{"IMG":>5}{"PUCES":>7}   MOTS/IMAGE')
print("-" * 62)
for s, m, i, li in rows:
    ratio = f"{m / i:.0f}" if i else "aucune image"
    alerte = "  <-- dense" if (m > 120 and i == 0) else ""
    print(f"{s:24}{m:6}{i:5}{li:7}   {ratio}{alerte}")

print("-" * 62)
print("TOTAL MOTS   :", total)
print("TOTAL IMAGES :", len(re.findall(r"<img\b", h)))
print("TOTAL PUCES  :", len(re.findall(r"<li\b", h)))
print()
print("Repere : une page vitrine d'evenementiel tient en general")
print("entre 400 et 700 mots, avec une image toutes les 1 a 2 sections.")
