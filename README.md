# Village LES AMADI

Site vitrine du **Village LES AMADI**, domaine de mariage et de réception à Lubumbashi,
République Démocratique du Congo : cérémonies dans les jardins, chapiteau moderne, salle
polyvalente, décoration, location de matériel, service traiteur, hôtel, bar et restaurant.

Site statique, une seule page, **entièrement en français**. Aucune dépendance de build :
HTML, CSS et JavaScript natifs.

## Structure

```
src/                     Site publié (racine du déploiement Azure)
  index.html             Page unique
  404.html               Page d'erreur personnalisée
  styles.css             Feuille de styles (palette dérivée du logo)
  script.js              Menu mobile, révélations au scroll, validation du formulaire
  robots.txt             Directives d'exploration
  sitemap.xml            Plan du site
  staticwebapp.config.json  Routes, en-têtes de sécurité et cache Azure
  images/                Photos, logo, favicon, habillages temporaires
    build-images.py      Régénère les formats web (WebP + JPEG) depuis les sources
    make-placeholders.py Régénère les habillages temporaires
docs/                    Documentation interne (non publiée)
  seo-requirements.md    Stratégie SEO, validation, actions avant lancement
  prompts-images.md      Prompts pour générer les photos manquantes
  captures/              Captures d'écran de référence
tools/                   Scripts de vérification (Playwright)
.github/workflows/       Déploiement continu Azure Static Web Apps
```

Seul le dossier `src/` est publié. La documentation interne et les outils restent dans le
dépôt sans être accessibles en ligne.

## Développement local

```bash
python -m http.server 8080 --directory src
```

Puis ouvrir <http://localhost:8080>.

### Régénérer les images

```bash
python src/images/build-images.py
```

Le script recadre les fichiers `src-*` aux ratios du site et exporte les versions
WebP et JPEG.

### Vérifications automatisées

```bash
npm install playwright
npx playwright install chromium
node tools/verify.js               # titres, alt, ancres, JSON-LD, débordement
node tools/verify-interactions.js  # menu, formulaire, révélations, cibles tactiles
```

## Déploiement Azure Static Web Apps

1. Dans le portail Azure, créer une ressource **Static Web App** (référence *Free* suffisante).
2. Source : **GitHub**, puis sélectionner ce dépôt et la branche `main`.
3. Préréglage de build : **Custom**.
   - App location : `src`
   - Api location : *(vide)*
   - Output location : *(vide)*
4. Azure crée automatiquement le secret `AZURE_STATIC_WEB_APPS_API_TOKEN_WITTY_HILL_0E00EF303` dans le dépôt.
   Le workflow fourni dans `.github/workflows/` s'appuie sur ce nom de secret.
5. Chaque `push` sur `main` déploie en production. Chaque pull request obtient un
   environnement de préversion, supprimé à la fermeture.

### Domaine personnalisé

Dans la Static Web App : **Custom domains → Add**, puis suivre les enregistrements DNS
indiqués. Le certificat TLS est délivré et renouvelé automatiquement par Azure.

## À compléter avant la mise en ligne

Ces éléments sont volontairement laissés en attente, aucune donnée n'ayant été inventée.

- [ ] Téléphone, WhatsApp, e-mail et adresse (dans `src/index.html` : section réservation,
      barre mobile, et bloc JSON-LD en tête de page)
- [ ] Cible du formulaire : remplacer `action="#"` par un service de réception d'e-mails
- [ ] Domaine réel à la place de `https://www.villagelesamadi.cd` dans `src/index.html`,
      `src/robots.txt` et `src/sitemap.xml`
- [ ] Six photos encore en habillage temporaire : table d'honneur, tapis rouge, service
      traiteur, chambre standard, chambre royale, restaurant (voir `docs/prompts-images.md`)
- [ ] Photo du chapiteau en haute définition (la source actuelle ne fait que 475 px de large)

Le détail complet figure dans `docs/seo-requirements.md`.
