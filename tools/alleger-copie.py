"""Allège le contenu de la page : FAQ repliée et raccourcie, listes de services
tronquées, sections de texte resserrées. Objectif : passer sous ~1000 mots.
Le JSON-LD n'est pas touché (les réponses complètes y restent pour le référencement).
"""
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
CHEMIN = os.path.join(ROOT, "src", "index.html")
h = open(CHEMIN, encoding="utf-8").read()

# --------------------------------------------------------------- FAQ ------
# Réponses raccourcies. La version longue reste dans le JSON-LD.
FAQ = [
    ("Quels types de mariages pouvez-vous accueillir ?",
     'Mariages coutumiers, civils et religieux, demandes de mariage et fiançailles. '
     'La <a href="#jardins">cérémonie se tient dans les jardins</a>, sous le chapiteau '
     'ou en salle, et la réception enchaîne sur place.'),
    ("Combien d’invités pouvez-vous recevoir ?",
     'Cela dépend du format : cérémonie assise, dîner sous chapiteau ou réception debout. '
     'Indiquez votre nombre d’invités, nous confirmons la disposition adaptée.'),
    ("Décorez-vous en dehors du domaine ?",
     'Oui, au lieu de votre choix à Lubumbashi. Nous transportons et installons le matériel.'),
    ("Peut-on louer seulement le matériel ?",
     'Oui. <a href="#decoration-location">Tables, chaises, couverts, verres, tapis rouge</a> '
     'et charrette à gâteau se louent sans réserver le domaine.'),
    ("Assurez-vous le repas ?",
     'Oui. Notre <a href="#traiteur-cocktails">service traiteur</a> prépare une cuisine '
     'congolaise, africaine et occidentale, avec cocktails avec ou sans alcool.'),
    ("Peut-on dormir sur place ?",
     'Oui. <a href="#hotel-bar-restaurant">Chambres standards et royales</a>, pour les '
     'mariés comme pour la famille venue d’ailleurs.'),
    ("Comment réserver une date ?",
     'Par téléphone, WhatsApp ou le <a href="#reservation">formulaire</a>. Précisez la date, '
     'le type de cérémonie et le nombre d’invités.'),
    ("Recevez-vous d’autres événements ?",
     'Oui : anniversaires, réceptions, conférences, conventions et bains de consolation. '
     'Voir nos <a href="#mariages-ceremonies">services événementiels</a>.'),
]

items = "\n".join(
    '        <details class="faq__item">\n'
    f'          <summary>{q}</summary>\n'
    f'          <div class="faq__reponse"><p>{r}</p></div>\n'
    '        </details>'
    for q, r in FAQ
)

h, n = re.subn(
    r'(<div class="faq" style="text-align:left">).*?(\n      </div>)',
    lambda m: m.group(1) + "\n" + items + m.group(2),
    h, flags=re.S)
print("FAQ reconstruite :", n)

# ------------------------------------------------- Listes de services -----
# Au-delà de 6 puces, le reste passe derrière un dépliant.
def tronquer(m):
    ouv, corps = m.group(1), m.group(2)
    puces = re.findall(r"<li>.*?</li>", corps, flags=re.S)
    if len(puces) <= 6:
        return m.group(0)
    visibles = "\n            ".join(puces[:6])
    reste = "\n              ".join(puces[6:])
    return (f"{ouv}\n            {visibles}\n          </ul>\n"
            f'          <details class="service__plus">\n'
            f"            <summary>Voir les {len(puces) - 6} autres prestations</summary>\n"
            f'            <ul class="service__liste service__liste--suite">\n'
            f"              {reste}\n"
            f"            </ul>\n"
            f"          </details>")

h, n = re.subn(r'(<ul class="service__liste">)(.*?)</ul>', tronquer, h, flags=re.S)
print("Listes de services traitées :", n)

# ------------------------------------------------ Resserrage de copie -----
REMPLACEMENTS = [
    # Intro
    ("À Lubumbashi, préparer un mariage oblige souvent à courir entre la salle, le décorateur,\n"
     "        le traiteur, le loueur de chaises et l’hôtel. Village LES AMADI rassemble tout cela\n"
     "        dans un même domaine. Une seule personne suit votre dossier, du premier appel\n"
     "        jusqu’au rangement du lendemain.",
     "À Lubumbashi, préparer un mariage oblige à courir entre la salle, le décorateur, le\n"
     "        traiteur et l’hôtel. Ici, tout est réuni, et une seule personne suit votre dossier."),

    # Cérémonies : intro
    ("La dot ne se prépare pas comme la messe, et la fête civile n’a pas le même rythme\n"
     "          que la réception du soir. Nous adaptons l’espace, la décoration et le service\n"
     "          à chacune de ces journées.",
     "La dot ne se prépare pas comme la messe. Nous adaptons l’espace, la décoration\n"
     "          et le service à chaque journée."),

    # Carte vedette
    ("La remise de la dot et la rencontre des deux familles, dans un cadre calme et ombragé "
     "qui laisse la place aux discours, aux présentations et au respect des usages. C’est la "
     "journée qui demande le plus de préparation, et celle que nous recevons le plus souvent.",
     "La remise de la dot et la rencontre des deux familles, dans un cadre calme et ombragé "
     "qui laisse toute la place aux discours et aux usages."),

    # Jardins
    ("Tout se joue en extérieur, à l’ombre des arbres, puis la réception se poursuit\n"
     "          sous le chapiteau ou en salle. Vos invités n’ont aucun trajet à faire entre\n"
     "          les deux moments.",
     "Tout se joue en extérieur, puis la réception se poursuit sous le chapiteau.\n"
     "          Vos invités n’ont aucun trajet à faire."),

    # Chapiteau
    ("La mise en place est arrêtée avec vous avant le jour J : nombre de tables,\n"
     "          emplacement de la table d’honneur, passage du tapis rouge, entrée du gâteau\n"
     "          et réglage de la sonorisation.",
     "La mise en place est arrêtée avec vous avant le jour J, jusqu’au passage du\n"
     "          tapis rouge et à l’entrée du gâteau."),

    # Services : intro
    ("Réservez l’ensemble, ou seulement ce dont vous avez besoin : le domaine seul,\n"
     "          le matériel seul, le traiteur seul, ou une formule complète avec hébergement.",
     "Réservez l’ensemble, ou seulement ce dont vous avez besoin."),

    ("Cérémonie dans les jardins, réception sous le chapiteau ou en salle,\n"
     "            avec une mise en place adaptée au type d’événement et au nombre d’invités.",
     "Cérémonie dans les jardins, réception sous le chapiteau ou en salle."),

    ("Nous décorons au domaine ou au lieu de votre choix, et nous louons le matériel\n"
     "            de réception à l’unité si votre fête se tient ailleurs.",
     "Au domaine ou chez vous. Le matériel se loue aussi à l’unité."),

    ("Le menu se construit avec vous : plats congolais et africains pour les familles,\n"
     "            options occidentales pour les invités et le vin d’honneur.",
     "Plats congolais, africains et occidentaux. Le menu se construit avec vous."),

    ("Le domaine reste ouvert au-delà des mariages : on peut y dormir, y dîner,\n"
     "            ou simplement venir prendre un verre sous les paillotes VIP.",
     "Le domaine reste ouvert au-delà des mariages : y dormir, y dîner, ou prendre\n"
     "            un verre sous les paillotes."),

    # Réservation
    ("Dites-nous la date, le type de cérémonie et le nombre d’invités.\n"
     "            Nous revenons vers vous avec la disponibilité et les services adaptés\n"
     "            à votre mariage.",
     "Dites-nous la date, le type de cérémonie et le nombre d’invités.\n"
     "            Nous revenons vers vous avec la disponibilité."),
]

for avant, apres in REMPLACEMENTS:
    if avant in h:
        h = h.replace(avant, apres)
    else:
        print("  ! non trouvé :", avant[:58].replace("\n", " "), "...")

# ------------------------- Pourquoi nous : 6 raisons ramenées à 4 ---------
for titre in ("Du matériel de qualité pour les réceptions",
              "Un accompagnement du premier appel au lendemain"):
    motif = re.compile(
        r'\n        <article class="confiance__item reveler">(?:(?!</article>).)*?'
        + re.escape(titre) + r'.*?</article>', re.S)
    h, n = motif.subn("", h)
    print(f"  retiré « {titre[:38]}… » :", n)

open(CHEMIN, "w", encoding="utf-8").write(h)
print("\nFichier écrit.")
