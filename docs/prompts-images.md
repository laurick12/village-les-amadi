# Prompts de génération d'images — Village LES AMADI

Document à copier-coller dans un outil de génération d'images (Midjourney, DALL·E, Firefly,
Ideogram, Flux, Imagen…). Le texte des prompts est en anglais parce que tous ces outils
comprennent mieux l'anglais. Le site, lui, reste 100 % en français.

---

## AVERTISSEMENT IMPORTANT À LIRE AVANT

Ces images seront **générées**, donc elles ne montrent pas le vrai Village LES AMADI.

- **Mieux vaut une vraie photo, même prise au téléphone**, qu'une image générée. Les couples
  qui réservent une salle veulent voir *le* lieu, pas une idée de lieu.
- Utilisez ces images comme **habillage temporaire pour le lancement**, puis remplacez-les
  par de vraies photos dès que possible (le site est déjà construit pour : mêmes noms de
  fichiers, mêmes textes alternatifs).
- **Ne générez jamais** de photos montrant des personnes reconnaissables présentées comme
  de vrais clients, ni des images suggérant des prix, des récompenses ou des certifications.
- Vérifiez les conditions d'utilisation commerciale de l'outil que vous choisissez.

---

## CONTEXTE À DONNER À L'OUTIL (à coller une fois, en préambule)

```
You are generating photography for the website of Village LES AMADI, a wedding and
reception venue in Lubumbashi, Democratic Republic of the Congo. It offers garden
ceremonies, a modern marquee, a multipurpose hall, event decoration, equipment rental,
catering, a hotel, a bar under VIP thatched-roof paillotes, and a restaurant.

Overall visual direction for every image:
- Warm African-contemporary hospitality. Congolese, not Western hotel-brochure.
- Palette must sit next to the brand colours: deep forest green (#2F7D32 / #1F5E28),
  champagne gold (#B88921), burgundy (#65102C), warm ivory and sand neutrals.
- Natural daylight or warm evening light. Soft, believable shadows from one light source.
- Real venue photography feel: shot on a full-frame camera, 35mm or 50mm lens, f/2.8 to f/4,
  slight depth of field, honest colours, mild film grain.
- Uncluttered and calm. Generous negative space. Nothing chaotic.

Hard constraints for every image:
- NO text, NO logos, NO watermarks, NO signage, NO written words anywhere in the image.
- NO recognisable faces. People may appear only distant, blurred, cropped, or from behind.
- NO glossy AI sheen, NO neon, NO purple or teal gradients, NO HDR halos,
  NO oversaturated colours, NO plastic-looking surfaces.
- NO Western church interiors, NO snow, NO European castle architecture.
- Photorealistic. Not illustration, not 3D render, not painting.
- Horizontal (landscape) framing.
```

---

## FORMAT TECHNIQUE

| Réglage | Valeur |
|---|---|
| Format | **3:2 horizontal** (paysage) |
| Taille de sortie | **1800 × 1200 px** minimum |
| Fichier à livrer | JPEG ou PNG de bonne qualité |

> Midjourney : ajouter `--ar 3:2 --style raw --v 7`
> DALL·E / Firefly / Ideogram : choisir le format paysage 3:2 et la qualité maximale.

Après génération, déposez les fichiers dans le dossier `images/` puis lancez
`python images/build-images.py` : le script recadre, compresse et produit
automatiquement les versions WebP et JPEG utilisées par le site.

---

## LES 6 IMAGES MANQUANTES

### 1. `table-honneur`
*Emplacement : galerie. Texte alternatif prévu : « Table d'honneur dressée pour les mariés
avec chaises décorées et nappage ».*

```
A wedding head table set for the bride and groom under a white marquee in Central Africa.
Two tall upholstered chairs dressed in ivory fabric with champagne-gold sashes, placed
behind a long table with a floor-length ivory tablecloth. On the table: low white and
cream floral arrangements, gold-rimmed glassware, folded napkins, gold cutlery.
Soft warm afternoon light coming through the marquee fabric. Shallow depth of field,
background gently blurred. Elegant, restrained, not overloaded. No people, no text,
no logos. Photorealistic venue photography, 50mm lens, f/2.8, horizontal 3:2.
```

---

### 2. `tapis-rouge`
*Emplacement : galerie. Texte alternatif : « Tapis rouge déroulé pour l'entrée des mariés
dans la salle de réception ».*

```
A deep red carpet runner rolled out down the centre aisle of a wedding reception venue in
Central Africa, leading toward a decorated head table in the background. Round guest tables
with ivory linen on both sides of the aisle, chairs dressed in white fabric with gold sashes,
tall white floral arrangements marking the aisle edges. Warm golden evening lighting, soft
glow. Low camera angle following the carpet into the depth of the frame. Empty of guests.
No text, no logos, no faces. Photorealistic, 35mm lens, f/3.2, horizontal 3:2.
```

---

### 3. `service-traiteur`
*Emplacement : galerie. Texte alternatif : « Buffet du service traiteur avec plats de
cuisine congolaise servis lors d'une réception ».*

```
A catering buffet at an African wedding reception, showing generous Congolese dishes in
polished chafing dishes and large serving bowls: grilled tilapia, chicken in tomato sauce,
rice, fried plantain, cassava leaves (pondu), beans, and fresh salad. Warm terracotta and
cream serving ware on a long table with an ivory tablecloth, a few green leaves and simple
flowers as decoration. Warm natural daylight, appetising and honest colours, steam rising
gently. Close-to-mid shot along the length of the buffet, shallow depth of field.
No people's faces, no text, no logos, no restaurant branding.
Photorealistic food photography, 50mm lens, f/2.8, horizontal 3:2.
```

---

### 4. `chambre-standard`
*Emplacement : galerie. Texte alternatif : « Chambre standard de l'hôtel Village LES AMADI
avec lit préparé ».*

```
A clean, simple hotel guest room in a Congolese countryside venue. One neatly made double
bed with crisp white linen and a folded warm-toned throw blanket at the foot. Dark wooden
headboard and bedside table, a small woven basket lamp, a wooden chair by the window.
Plain warm cream walls, polished concrete or tiled floor with a small woven rug.
Daylight entering through a window with light curtains, view of green tropical vegetation
outside. Modest and welcoming, not luxurious. Tidy, uncluttered, nobody in the room.
No text, no logos, no television brand visible.
Photorealistic interior photography, 24mm lens, f/4, horizontal 3:2.
```

---

### 5. `chambre-royale`
*Emplacement : galerie. Texte alternatif : « Chambre royale plus spacieuse avec coin salon,
pour la nuit des mariés ».*

```
A spacious premium hotel suite in a Congolese countryside venue, clearly larger and richer
than a standard room. A wide king bed with layered white linen and a deep green and gold
runner across the foot. Carved dark wood headboard, two bedside lamps with warm light.
In the same room, a small seating corner with two upholstered armchairs in warm ochre
fabric and a low wooden table with a vase of white flowers. Warm cream walls, one accent
wall with subtle woven African texture, large window with soft daylight and tropical
greenery outside. Calm, elegant, generous space. Nobody in the room.
No text, no logos. Photorealistic interior photography, 24mm lens, f/4, horizontal 3:2.
```

---

### 6. `restaurant`
*Emplacement : galerie. Texte alternatif : « Salle du restaurant du domaine avec tables
dressées pour le service ».*

```
The dining room of a restaurant at an African countryside venue, set and ready before
service. Several wooden tables with warm cream table settings, plates, glassware and folded
napkins, wooden chairs. Open, airy architecture with a high ceiling, exposed dark timber
beams and a partly thatched roof. Warm ochre and green accents, potted tropical plants,
woven pendant lights hanging low. Natural daylight coming in from open sides, view of
garden greenery beyond. Warm, calm, inviting, no guests present.
No text, no logos, no menus visible.
Photorealistic interior photography, 24mm lens, f/3.5, horizontal 3:2.
```

---

## BONUS — À REGÉNÉRER SI POSSIBLE

### 7. `chapiteau-mariage` (remplacement recommandé)
La photo de chapiteau actuellement utilisée ne fait que **475 px de large**, ce qui est trop
petit : elle est floue sur grand écran. Une vraie photo haute définition est préférable.
À défaut, ce prompt :

```
Interior of a large modern white marquee set for a wedding reception in Central Africa.
Round tables with ivory floor-length linen, chairs dressed in white fabric with champagne
gold sashes, low white and green floral centrepieces, gold-rimmed glassware. Clean white
marquee ceiling with structural framing and soft warm uplighting along the edges.
Wide shot showing the depth and scale of the space, ready before guests arrive.
Warm inviting light, honest colours, no harsh flash. Empty of people.
No text, no logos. Photorealistic venue photography, 24mm lens, f/4, horizontal 3:2.
```

---

## APRÈS GÉNÉRATION : QUE FAIRE DES FICHIERS

1. Renommez chaque image avec **exactement** le nom indiqué (par exemple `table-honneur.jpg`).
2. Placez-les dans le dossier `village-les-amadi/images/`.
3. Dans `index.html`, remplacez pour chacune la ligne `<img src="images/xxx.svg" …>` par :

```html
<picture>
  <source srcset="images/xxx.webp" type="image/webp">
  <img src="images/xxx.jpg" alt="LE MÊME TEXTE ALTERNATIF QU'AVANT" width="1200" height="800" loading="lazy" decoding="async">
</picture>
```

4. **Ne changez pas les textes alternatifs** : ils sont rédigés en français et servent au
   référencement et à l'accessibilité.
5. Lancez `python images/build-images.py` après avoir ajouté les nouvelles sources pour
   produire les versions WebP compressées.

---

## CONTRÔLE QUALITÉ AVANT DE PUBLIER

Rejetez et régénérez toute image qui présente l'un de ces défauts :

- du texte, un logo, une enseigne ou un filigrane visible ;
- des mains ou des visages déformés ;
- des couverts, pieds de chaise ou pieds de table incohérents ;
- des reflets ou des ombres qui ne viennent pas de la même source lumineuse ;
- un aspect brillant, plastique ou « rendu 3D » ;
- une ambiance d'hôtel occidental générique sans lien avec Lubumbashi ;
- des couleurs qui jurent avec le vert, l'or et le bordeaux du logo.
