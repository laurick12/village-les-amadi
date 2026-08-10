"""Placeholders élégants pour les photos non encore fournies par le client.
Palette alignée sur le logo Village LES AMADI (vert, or, bordeaux).
Remplacer chaque fichier par une vraie photo en conservant le nom.
"""
import os, sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
OUT = os.path.dirname(os.path.abspath(__file__))
if os.path.basename(OUT) != "images":
    OUT = os.path.abspath(os.path.join(OUT, "..", "images"))

# Couleurs échantillonnées dans le logo officiel
VERT, VERT_F, OR, BORDEAUX = "#2F7D32", "#1F5E28", "#B88921", "#65102C"

PALETTES = [
    (VERT_F, VERT, "#E4CE93"),
    (BORDEAUX, "#8A2440", "#E8D3A6"),
    ("#2A3B2C", VERT_F, OR),
]

# Uniquement les visuels encore manquants (les autres viennent des photos client)
ITEMS = [
    ("table-honneur", "Table d’honneur", "Cérémonie"),
    ("tapis-rouge", "Tapis rouge", "Entrée des mariés"),
    ("service-traiteur", "Service traiteur", "Buffet"),
    ("chambre-standard", "Chambre standard", "Hôtel"),
    ("chambre-royale", "Chambre royale", "Hôtel"),
    ("restaurant", "Restaurant", "Cuisine"),
]

TPL = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 800" role="img" aria-hidden="true">
  <defs>
    <linearGradient id="g" x1="0" y1="0" x2="0.6" y2="1">
      <stop offset="0%" stop-color="{c1}"/>
      <stop offset="100%" stop-color="{c2}"/>
    </linearGradient>
  </defs>
  <rect width="1200" height="800" fill="url(#g)"/>
  <g stroke="{c3}" stroke-opacity="0.3" fill="none" stroke-width="1.5">
    <rect x="48" y="48" width="1104" height="704"/>
    <rect x="60" y="60" width="1080" height="680" stroke-opacity="0.15"/>
  </g>
  <g fill="{c3}" fill-opacity="0.16">
    <circle cx="600" cy="300" r="96"/>
  </g>
  <g stroke="{c3}" stroke-opacity="0.55" stroke-width="2" fill="none">
    <path d="M540 300 L580 340 L660 260"/>
  </g>
  <text x="600" y="470" text-anchor="middle" font-family="Georgia, serif" font-size="54" fill="#FFFFFF">{title}</text>
  <text x="600" y="516" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="21" letter-spacing="7" fill="{c3}">{sub}</text>
  <text x="600" y="712" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="16" letter-spacing="3" fill="#FFFFFF" fill-opacity="0.5">PHOTO A REMPLACER</text>
</svg>
"""


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


os.makedirs(OUT, exist_ok=True)
for i, (name, title, sub) in enumerate(ITEMS):
    c1, c2, c3 = PALETTES[i % len(PALETTES)]
    svg = TPL.format(c1=c1, c2=c2, c3=c3, title=esc(title), sub=esc(sub.upper()))
    with open(os.path.join(OUT, name + ".svg"), "w", encoding="utf-8") as f:
        f.write(svg)
print("Placeholders régénérés :", len(ITEMS))
