# Plan d'imagerie par section — Village LES AMADI

Complément de `prompts-images.md`. Ce document traite un problème précis remonté par
les visiteurs : **le site est trop chargé en texte pour un site d'événementiel**.

La cause mesurée n'est pas la longueur des phrases, c'est que **plusieurs sections
consécutives n'ont aucune image**. Le lecteur traverse un mur de prose au milieu de la page.

## Mesure avant / après le resserrage de la copie

| Section | Mots visibles | Images | État |
|---|---|---|---|
| `accueil` | 95 | 1 | OK |
| `ceremonies` | 174 | **0** | à illustrer |
| `jardins` | 96 | 1 | OK |
| `salle` | 108 | 1 | OK |
| `services` | 173 | **0** | à illustrer |
| `pourquoi-nous` | 125 | **0** | à illustrer |
| `organisation` | 96 | **0** | acceptable (bloc court, 4 étapes) |
| `galerie` | 57 | 10 | OK |
| `faq` | 48 | 0 | OK depuis le repli |
| `reservation` | 142 | 0 | acceptable (formulaire, texte = étiquettes) |

Le texte visible est passé de **1 647 à 1 218 mots** et les puces de **86 à 54**.
Le reste du problème se règle par l'image, pas par la coupe.

---

## Les 3 images de section à produire

Ces images sont **différentes** de celles de la galerie : elles sont larges, servent de
respiration entre deux blocs de texte, et se lisent au défilement rapide.

### Règle de continuité (à respecter sur les 3)

Toutes doivent sembler prises **le même jour, par le même photographe, au même endroit** :

- même étalonnage : lumière chaude, blancs légèrement crème, verts naturels non saturés ;
- même matière : bois, tissu ivoire, végétation tropicale, laiton ou or mat ;
- même profondeur : premier plan net, arrière-plan doucement flou ;
- aucun texte, aucun logo, aucun visage reconnaissable ;
- format **21:9 panoramique** (bandeau de respiration), 2400 × 1030 px minimum.

Le préambule de contexte de `prompts-images.md` s'applique également ici.

---

### Image A — bandeau `ceremonies`
*Placée juste avant ou après la grille des types de cérémonies.*

```
A wide panoramic view of a wedding ceremony space in a Central African garden venue,
seen from the back of the seating area. Rows of white-dressed chairs on trimmed lawn
lead toward a distant floral arch. Tall trees frame both sides of the frame. Late
afternoon sun rakes across the grass from the left, long soft shadows, warm golden light.
Guests are absent, the space is set and waiting. Calm, expectant, wide open.
Muted natural greens, ivory fabric, warm sand-coloured stone path.
No text, no logos, no faces. Photorealistic venue photography, 35mm lens, f/4,
panoramic 21:9 framing.
```

---

### Image B — bandeau `services`
*Placée en tête de section, avant les quatre pôles.*

```
A wide panoramic detail of a wedding reception table being finished by staff hands only,
in a Central African venue. Ivory linen, gold-rimmed glassware, folded napkins, low white
and green floral arrangements, brass candle holders catching warm light. Hands visible at
the edge of frame arranging a place setting, no faces, no full bodies. Shallow depth of
field, the table receding into soft blur toward the right. Warm afternoon light from a
marquee opening. Intimate, careful, hospitable.
No text, no logos, no faces. Photorealistic detail photography, 50mm lens, f/2.5,
panoramic 21:9 framing.
```

---

### Image C — bandeau `pourquoi-nous`
*Placée en tête de section, avant les quatre raisons.*

```
A wide panoramic establishing view of a Central African countryside venue at golden hour,
showing the relationship between its spaces: thatched-roof paillotes on the left, a white
marquee in the middle distance, mature trees and manicured lawn connecting them, warm
lamplight beginning to glow. Deep green vegetation, warm ochre stone paths, soft hazy sky.
Nobody in frame. The image should communicate that everything sits on one property,
within walking distance.
No text, no logos, no faces. Photorealistic architectural photography, 24mm lens, f/5.6,
panoramic 21:9 framing.
```

---

## Intégration une fois les images produites

Placer les fichiers dans `src/images/` sous les noms `bandeau-ceremonies`,
`bandeau-services`, `bandeau-pourquoi`, puis insérer avant la grille de chaque section :

```html
<figure class="bandeau-section reveler">
  <picture>
    <source srcset="images/bandeau-ceremonies.webp" type="image/webp">
    <img src="images/bandeau-ceremonies.jpg"
         alt="Allée centrale et chaises habillées installées dans les jardins avant une cérémonie"
         width="2400" height="1030" loading="lazy" decoding="async">
  </picture>
</figure>
```

Le style `.bandeau-section` reste à ajouter dans `styles.css` : pleine largeur du
conteneur, `aspect-ratio: 21 / 9`, `object-fit: cover`, marge basse généreuse.

`tools/build-images.py` produira les versions WebP et JPEG à partir des sources.

---

## Vérification après intégration

```bash
node tools/mesure-densite-visible.js
```

Objectif : **plus aucune section marquée « dense »** en dehors de `reservation`
(formulaire) et `organisation` (bloc court).

Ces deux-là peuvent rester sans image : le formulaire est une zone de conversion où
l'image distrairait, et les quatre étapes sont déjà brèves et visuellement rythmées
par leurs numéros.
