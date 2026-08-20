# Publication vers GitHub puis Azure Static Web Apps

Le dépôt local est prêt : tout est validé et committé sur la branche `main`,
et le remote `origin` pointe déjà vers `laurick12/village-les-amadi`.

---

## Pourquoi la publication n'a pas pu être faite automatiquement

Le compte GitHub actif dans cette session est `laurickamadi_microsoft`.
C'est un **Enterprise Managed User** (compte géré par l'entreprise). GitHub interdit
à ce type de compte de créer ou d'alimenter un dépôt en dehors de son entreprise,
y compris sur un compte personnel comme `laurick12` :

```
GraphQL: Unauthorized: As an Enterprise Managed User,
you cannot access this content (createRepository)
```

Cette restriction est volontaire et ne doit pas être contournée.
La publication doit donc être faite depuis le compte `laurick12`.

---

## Étape 1 : créer le dépôt

Connectez-vous sur GitHub avec le compte **laurick12**, puis créez un dépôt
**vide** (sans README, sans .gitignore, sans licence) :

<https://github.com/new>

- Nom : `village-les-amadi`
- Visibilité : `Public` (requis pour l'offre gratuite d'Azure Static Web Apps)

---

## Étape 2 : pousser le code

Dans un terminal, depuis le dossier du projet :

```powershell
cd "C:\Users\laurickamadi\OneDrive - Microsoft\Documents\Microsoft Scout\village-les-amadi"
git push -u origin main
```

Si Git demande une authentification, connectez-vous avec le compte **laurick12**.

En cas de conflit avec les identifiants Microsoft déjà enregistrés, effacez-les
d'abord pour ce domaine :

```powershell
cmdkey /list | Select-String git
# puis, si une entrée GitHub apparait :
cmdkey /delete:LegacyGeneric:target=git:https://github.com
```

Autre option, avec le GitHub CLI :

```powershell
gh auth logout
gh auth login          # choisir GitHub.com, HTTPS, et se connecter comme laurick12
git push -u origin main
```

---

## Étape 3 : créer la Static Web App sur Azure

1. Portail Azure : **Create a resource → Static Web App**
2. Renseigner :
   - **Plan type** : `Free`
   - **Source** : `GitHub`, puis autoriser le compte `laurick12`
   - **Organization** : `laurick12`
   - **Repository** : `village-les-amadi`
   - **Branch** : `main`
3. Section *Build Details* :
   - **Build Presets** : `Custom`
   - **App location** : `src`
   - **Api location** : *(laisser vide)*
   - **Output location** : *(laisser vide)*
4. Valider avec **Review + create**.

Azure ajoute automatiquement le secret `AZURE_STATIC_WEB_APPS_API_TOKEN_WITTY_HILL_0E00EF303` au dépôt.
Le workflow présent dans `.github/workflows/azure-static-web-apps.yml` utilise
exactement ce nom.

> Azure propose aussi d'ajouter son propre fichier de workflow. Si un second fichier
> apparait dans `.github/workflows/`, supprimez-en un pour éviter deux déploiements
> concurrents. Celui fourni ici est déjà configuré avec `app_location: src`.

---

## Étape 4 : vérifier

- L'onglet **Actions** du dépôt doit afficher un déploiement réussi.
- L'URL fournie par Azure ressemble à `https://<nom-genere>.azurestaticapps.net`.
- Tester une URL inexistante, par exemple `/test`, doit afficher la page 404 en français.

---

## Étape 5 : domaine personnalisé

Dans la Static Web App : **Settings → Custom domains → Add**, puis suivre les
enregistrements DNS indiqués chez le registrar du domaine.
Le certificat TLS est émis et renouvelé automatiquement par Azure.

Une fois le domaine actif, remplacer `https://www.villagelesamadi.cd` par le domaine
réel dans les trois fichiers suivants :

- `src/index.html` (balise canonique, balises Open Graph, bloc JSON-LD)
- `src/robots.txt` (ligne `Sitemap:`)
- `src/sitemap.xml` (balise `<loc>`)

---

## Rappel : à compléter avant de communiquer l'adresse

- [ ] Téléphone, WhatsApp, e-mail et adresse
- [ ] Cible réelle du formulaire (`action="#"` actuellement)
- [ ] Domaine réel dans les trois fichiers ci-dessus
- [ ] Six photos encore en habillage temporaire (voir `docs/prompts-images.md`)
- [ ] Photo du chapiteau en haute définition

Le détail figure dans `docs/seo-requirements.md`.
