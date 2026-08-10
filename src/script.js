/* Village LES AMADI - comportements d'interface (amélioration progressive).
   Tout le contenu reste accessible et visible sans JavaScript. */
(function () {
  "use strict";

  var reduit = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  // Active les styles qui dépendent de JS (voir .js .reveler dans styles.css)
  document.documentElement.classList.add("js");

  /* --- Menu mobile ------------------------------------------------------ */
  var bascule = document.querySelector(".nav-bascule");
  var nav = document.getElementById("navigation-principale");

  if (bascule && nav) {
    bascule.addEventListener("click", function () {
      var ouvert = bascule.getAttribute("aria-expanded") === "true";
      bascule.setAttribute("aria-expanded", String(!ouvert));
      nav.setAttribute("data-ouvert", String(!ouvert));
    });

    nav.addEventListener("click", function (e) {
      if (e.target.closest("a") && window.matchMedia("(max-width: 1023px)").matches) {
        bascule.setAttribute("aria-expanded", "false");
        nav.setAttribute("data-ouvert", "false");
      }
    });

    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && bascule.getAttribute("aria-expanded") === "true") {
        bascule.setAttribute("aria-expanded", "false");
        nav.setAttribute("data-ouvert", "false");
        bascule.focus();
      }
    });
  }

  /* --- Lien de navigation actif selon la section visible ---------------- */
  var liens = Array.prototype.slice.call(document.querySelectorAll('.nav__lien[href^="#"]'));
  var cibles = liens
    .map(function (a) { return document.querySelector(a.getAttribute("href")); })
    .filter(Boolean);

  if ("IntersectionObserver" in window && cibles.length) {
    var obsNav = new IntersectionObserver(function (entrees) {
      entrees.forEach(function (entree) {
        if (!entree.isIntersecting) return;
        liens.forEach(function (a) {
          if (a.getAttribute("href") === "#" + entree.target.id) {
            a.setAttribute("aria-current", "true");
          } else {
            a.removeAttribute("aria-current");
          }
        });
      });
    }, { rootMargin: "-45% 0px -50% 0px", threshold: 0 });

    cibles.forEach(function (c) { obsNav.observe(c); });
  }

  /* --- Révélation échelonnée au scroll ---------------------------------- */
  var aReveler = Array.prototype.slice.call(document.querySelectorAll(".reveler"));

  if (reduit || !("IntersectionObserver" in window)) {
    aReveler.forEach(function (el) { el.classList.add("est-visible"); });
  } else {
    var obsReveal = new IntersectionObserver(function (entrees, obs) {
      var rang = 0;
      entrees.forEach(function (entree) {
        if (!entree.isIntersecting) return;
        // Décalage léger entre éléments voisins, plafonné pour rester vif
        entree.target.style.transitionDelay = Math.min(rang * 70, 280) + "ms";
        entree.target.classList.add("est-visible");
        obs.unobserve(entree.target);
        rang++;
      });
    }, { rootMargin: "0px 0px -12% 0px", threshold: 0.12 });

    aReveler.forEach(function (el) { obsReveal.observe(el); });
  }

  /* --- Année du pied de page -------------------------------------------- */
  var annee = document.getElementById("annee");
  if (annee) { annee.textContent = String(new Date().getFullYear()); }

  /* --- Validation du formulaire, messages en français ------------------- */
  var formulaire = document.querySelector(".formulaire");
  if (!formulaire) return;

  var MESSAGES = {
    nom: "Merci d’indiquer votre nom et prénom.",
    telephone: "Merci d’indiquer un numéro de téléphone ou WhatsApp.",
    email: "Cette adresse e-mail ne semble pas valide.",
    invites: "Indiquez un nombre d’invités supérieur à zéro."
  };

  function messagePour(champ) {
    if (champ.validity.valueMissing) { return MESSAGES[champ.name] || "Ce champ est obligatoire."; }
    if (champ.validity.typeMismatch && champ.type === "email") { return MESSAGES.email; }
    if (champ.validity.rangeUnderflow || champ.validity.stepMismatch) { return MESSAGES.invites; }
    return "Merci de vérifier cette information.";
  }

  function erreurPour(champ) {
    var id = champ.id + "-erreur";
    var el = document.getElementById(id);
    if (!el) {
      el = document.createElement("p");
      el.id = id;
      el.className = "champ__erreur";
      el.setAttribute("role", "alert");
      champ.insertAdjacentElement("afterend", el);
    }
    return el;
  }

  function valider(champ) {
    var el = erreurPour(champ);
    if (champ.checkValidity()) {
      el.textContent = "";
      champ.removeAttribute("aria-invalid");
      champ.removeAttribute("aria-describedby");
      return true;
    }
    el.textContent = messagePour(champ);
    champ.setAttribute("aria-invalid", "true");
    champ.setAttribute("aria-describedby", el.id);
    return false;
  }

  var champs = Array.prototype.slice.call(
    formulaire.querySelectorAll("input, select, textarea")
  );

  champs.forEach(function (champ) {
    // On ne signale l'erreur qu'après une première interaction, pas à la saisie
    champ.addEventListener("blur", function () { valider(champ); });
    champ.addEventListener("input", function () {
      if (champ.getAttribute("aria-invalid") === "true") { valider(champ); }
    });
  });

  formulaire.addEventListener("submit", function (e) {
    var premierInvalide = null;
    champs.forEach(function (champ) {
      if (!valider(champ) && !premierInvalide) { premierInvalide = champ; }
    });
    if (premierInvalide) {
      e.preventDefault();
      premierInvalide.focus();
      premierInvalide.scrollIntoView({ block: "center", behavior: reduit ? "auto" : "smooth" });
    }
  });
})();
