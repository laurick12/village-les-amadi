# SEO — Village LES AMADI (page d'accueil)

> Document de travail interne (rédigé en français comme le site).
> Toute la copie visible du site est en français uniquement.

## 1. Stratégie de page

| Élément | Décision |
|---|---|
| URL | `/` (site d'une seule page, ancres internes) |
| Positionnement | **Domaine de mariage et de réception** — les mariages ouvrent le site, les autres événements suivent |
| Objectif | Demandes de disponibilité par formulaire, téléphone et WhatsApp |
| Audience | Couples en préparation de mariage (priorité 1), familles, entreprises/églises, visiteurs à Lubumbashi |
| Intention de recherche | Locale + commerciale ("salle de mariage à Lubumbashi") |
| Titre | Village LES AMADI \| Domaine de mariage et réception à Lubumbashi |
| Meta description | Village LES AMADI, domaine de mariage à Lubumbashi : cérémonies coutumières, civiles et religieuses, chapiteau et jardins, décoration, service traiteur, hôtel, bar et restaurant. |
| Canonique | `https://www.villagelesamadi.cd/` (domaine à remplacer) |
| Indexation | `index, follow, max-image-preview:large` |

## 2. Grappe sémantique

**Principaux :** salle de mariage à Lubumbashi · domaine de mariage Lubumbashi · salle de fête à Lubumbashi · salle polyvalente à Lubumbashi · chapiteau mariage Lubumbashi · location espace événementiel Lubumbashi · service traiteur Lubumbashi · décoration événementielle Lubumbashi · hôtel bar restaurant Lubumbashi

**Secondaires :** mariage coutumier Lubumbashi · mariage civil Lubumbashi · mariage religieux Lubumbashi · demande de mariage · réception de mariage · location tables et chaises Lubumbashi · location vaisselle Lubumbashi · bain de consolation Lubumbashi · salle de conférence Lubumbashi · chambre d'hôtel Lubumbashi · paillote VIP

**Entités :** Lubumbashi · République Démocratique du Congo · cuisine congolaise · chapiteau · arche fleurie · table d'honneur · tapis rouge · dot.

## 3. Architecture des titres

- `H1` (unique) : Le domaine où l'on célèbre les plus beaux mariages de Lubumbashi
- `H2` Village LES AMADI en quelques mots *(masqué visuellement, structure le bloc de citation)*
- `H2` Chaque étape de votre mariage, reçue comme il se doit → 6 × `H3` (coutumier, civil, religieux, demande, réception, nuit des mariés)
- `H2` Des jardins pensés pour la cérémonie
- `H2` Chapiteau moderne et salle polyvalente
- `H2` Tout ce qu'il faut pour votre journée → 4 × `H3` (pôles A–D)
- `H2` Pourquoi les couples choisissent Village LES AMADI → 6 × `H3`
- `H2` Réserver votre date en quatre étapes → 4 × `H3`
- `H2` Le domaine en images
- `H2` Vos questions avant de réserver
- `H2` Vérifions ensemble la disponibilité de votre date → `H3` Demande de disponibilité
- `H2` Prêt à célébrer votre mariage à Lubumbashi ?

## 4. Maillage interne (ancres descriptives)

| Depuis | Ancre | Vers |
|---|---|---|
| Héros | Découvrir nos services | `#services` |
| Chapiteau | Voir le détail de nos services | `#services` |
| FAQ | cérémonie peut se tenir dans les jardins | `#jardins` |
| FAQ | matériel de réception | `#decoration-location` |
| FAQ | service traiteur | `#traiteur-cocktails` |
| FAQ | chambres standards et chambres royales | `#hotel-bar-restaurant` |
| FAQ | formulaire de demande de disponibilité | `#reservation` |
| FAQ | services événementiels | `#mariages-ceremonies` |
| Pied de page | 4 pôles + cérémonies de mariage | ancres correspondantes |

Aucune ancre générique (« cliquez ici », « en savoir plus »).

## 5. Données structurées

`@graph` unique : `WebSite` · `LocalBusiness` + `EventVenue` (logo, image, `addressLocality: Lubumbashi`, `areaServed`, 6 `amenityFeature`, `hasOfferCatalog` des 4 pôles) · `Restaurant` et `LodgingBusiness` en `subOrganization` · `FAQPage` (8 questions alignées mot pour mot sur le contenu visible).

**Volontairement omis (aucune donnée fournie — ne pas inventer) :** `aggregateRating`, `review`, `priceRange`, `openingHoursSpecification`, `award`, `streetAddress`, `geo`, `telephone`, `sameAs`, capacité chiffrée.

## 6. Direction artistique

Palette **échantillonnée dans le logo officiel** : vert `#2F7D32` / `#1F5E28` / `#16341C`, or `#B88921`, bordeaux `#65102C`, neutres ivoire et sable.
Typographie **Cormorant Garamond** (titres, style faire-part) + **Karla** (texte).
Codes de domaine de mariage : surtitres ornés, filets à losange or, cadres décalés autour des photos, sections centrées, boutons à angles nets.

## 7. Images

| Fichier | Source | Usage |
|---|---|---|
| `hero-village`, `ceremonie-jardin`, `allee-ceremonie` | photo de cérémonie fournie | héros, section jardins, galerie |
| `bar-paillote-vip`, `jardins-village` | photo piscine/paillotes fournie | galerie, CTA final |
| `chapiteau-mariage` | photo chapiteau fournie | section réception, galerie |
| `logo-320/640`, `favicon`, `apple-touch-icon`, `og-…` | logo officiel | en-tête, pied de page, partage |
| 6 fichiers `.svg` | habillages temporaires | table d'honneur, tapis rouge, traiteur, chambres, restaurant |

Chaque photo est servie en **WebP avec repli JPEG** via `<picture>`. `images/build-images.py` régénère tous les formats depuis les fichiers `src-*`.

## 8. Passe de redesign (anti-slop)

Mode : **redesign - preserve**. Marque, IA, ancres, libellés de navigation, titre, meta
description et JSON-LD conservés à l'identique. Dials retenus : variance 7, motion 5, densité 3.

| Correctif | Détail |
|---|---|
| Tirets cadratins | 0 restant dans la copie visible (bannis) |
| Grilles de 3 cartes identiques | remplacées : bento asymétrique (cérémonies), liste à filets sur 2 colonnes (raisons) |
| FAQ | accordéon retiré : réponses toujours visibles, sur 2 colonnes. Gain lisibilité **et** indexation |
| États pressés | `:active` avec retour tactile sur tous les boutons |
| Icônes | épaisseurs de trait uniformisées (1.6 décoratif, 2 pour les coches) |
| Texture | grain SVG discret sur les aplats, supprime l'effet « vectoriel plat » |
| Motion | révélation échelonnée au scroll, désactivée sous `prefers-reduced-motion` |
| Formulaire | messages d'erreur en français, `aria-invalid`, `role="alert"`, focus sur le premier champ fautif |
| Rythme vertical | bas de section légèrement plus lourd que le haut (correction optique) |
| Typographie | `text-wrap: pretty` sur le corps de texte |

Sans JavaScript, tout le contenu reste visible et le formulaire conserve la validation native.

## 9. Rapport de validation

| Contrôle | État | Note |
|---|---|---|
| Balise title unique | PASS | 62 caractères |
| Meta description unique | PASS | 178 caractères |
| H1 unique | PASS | |
| Hiérarchie des titres | PASS | 12 × H2, aucun saut de niveau |
| Contenu principal explorable | PASS | HTML statique, aucun rendu JS obligatoire |
| Liens internes / ancres | PASS | 0 ancre morte |
| Texte alternatif | PASS | 0 image sans alt, alt descriptifs en français |
| Données structurées | PASS | JSON-LD valide, aucun champ non justifié |
| Mise en page mobile | PASS | 0 débordement à 390 px et 1440 px |
| Cibles tactiles | PASS | 0 élément < 44 px |
| Accessibilité | PASS | Lien d'évitement, labels, focus visible, `prefers-reduced-motion` |
| Erreurs console | PASS | Aucune |
| Poids des images | PASS | WebP 29–200 Ko, héros préchargé |
| Canonique | WARNING | Domaine fictif à remplacer |
| Contenu dupliqué / cannibalisation | NOT APPLICABLE | Page unique |
| Suivi analytique | NOT VERIFIED | À installer |
| Coordonnées réelles | FAIL | Téléphone, WhatsApp, e-mail, adresse à compléter |
| Traitement du formulaire | FAIL | `action="#"` à brancher |
| Photos manquantes | FAIL | 6 habillages `.svg` à remplacer |

## 10. Actions avant lancement

**Critique**
1. Renseigner téléphone, WhatsApp, e-mail et adresse (page + JSON-LD + barre mobile).
2. Brancher le formulaire sur un service de réception d'e-mails.
3. Remplacer le domaine fictif dans `index.html`, `robots.txt` et `sitemap.xml`.

**Haute**
4. Fournir les 6 photos manquantes : table d'honneur, tapis rouge, service traiteur, chambre standard, chambre royale, restaurant.
5. Fournir une photo du chapiteau en haute définition — la source actuelle ne fait que 475 px de large.
6. Créer et vérifier la fiche Google Business Profile « Village LES AMADI · Lubumbashi ».
7. Compléter le JSON-LD (`telephone`, `streetAddress`, `geo`, horaires, `sameAs` vers la page Facebook).

**Moyenne**
8. Installer GA4 et suivre `clic_whatsapp`, `clic_telephone`, `envoi_formulaire_reservation`.
9. Servir en HTTPS avec compression et cache long sur `/images`.

**Basse**
10. Envisager des pages dédiées quand le contenu le justifiera (`/mariages`, `/traiteur`, `/hotel`) — pas avant, pour éviter les pages minces.

## 11. Google Search Console

1. Valider la propriété du domaine (enregistrement DNS TXT).
2. Soumettre `https://www.villagelesamadi.cd/sitemap.xml`.
3. Demander l'indexation de l'URL racine.
4. Contrôler le rapport « Résultats enrichis » pour `FAQPage` et `LocalBusiness`.
5. Surveiller les Core Web Vitals après ajout des photos manquantes.
