# Souvenirs et Célébrations

🇬🇧 [English version](README.en.md)

[![HACS Custom](https://img.shields.io/badge/HACS-Custom-orange.svg)](https://hacs.xyz) [![Release](https://img.shields.io/github/v/release/XAV59213/date_countdown?label=release)](https://github.com/XAV59213/date_countdown/releases/latest) [![Hassfest](https://img.shields.io/github/actions/workflow/status/XAV59213/date_countdown/hassfest.yml?branch=main&label=Hassfest&logo=github)](https://github.com/XAV59213/date_countdown/actions/workflows/hassfest.yml) [![HACS validation](https://img.shields.io/github/actions/workflow/status/XAV59213/date_countdown/hacs.yml?branch=main&label=HACS%20validation&logo=github)](https://github.com/XAV59213/date_countdown/actions/workflows/hacs.yml) [![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE) [![Downloads](https://img.shields.io/github/downloads/XAV59213/date_countdown/total.svg?label=Downloads)](https://github.com/XAV59213/date_countdown/releases) [![Version](https://img.shields.io/github/v/release/XAV59213/date_countdown?label=VERSION&color=blue)](https://github.com/XAV59213/date_countdown/releases/latest) [![Home Assistant](https://img.shields.io/badge/HOME%20ASSISTANT-%3E%3D2024.7.0-41BDF5.svg)](https://www.home-assistant.io) [![GitHub Stars](https://img.shields.io/github/stars/XAV59213/date_countdown?style=social)](https://github.com/XAV59213/date_countdown/stargazers)

[![Discuter sur Forum Domotique](docs/badges/forum-domotique-badge-40.svg)](https://forumdomotique.com/forums/topic/4093-%F0%9F%8E%82-int%C3%A9gration-home-assistant-souvenirs-et-c%C3%A9l%C3%A9brations/) [![Découvre ma vitrine](docs/badges/vitrine-badge-40.svg)](https://xav59213.github.io/)

📖 Présentation complète en français sur [la page Souvenirs et Célébrations de ma vitrine](https://xav59213.github.io/sujets/4093-integration-home-assistant-souvenirs-et-celebrations/messages.html) · [toutes mes intégrations](https://xav59213.github.io/mes-integrations/)

[![Buy Me A Coffee](https://img.buymeacoffee.com/button-api/?text=xav59213&emoji=&slug=xav59213&button_colour=5F7FFF&font_colour=ffffff&font_family=Cookie&outline_colour=000000&coffee_colour=FFDD00)](https://www.buymeacoffee.com/xav59213)

## Via HACS (recommandé)

[![Open your Home Assistant instance and open a repository inside the Home Assistant Community Store.](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=XAV59213&repository=date_countdown&category=integration)

[![Open your Home Assistant instance and start setting up a new integration.](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=date_countdown)


<p align="center">
  <img src="https://raw.githubusercontent.com/XAV59213/date_countdown/main/brand/logo.png" alt="Souvenirs et Célébrations" width="640">
</p>

**Souvenirs et Célébrations** (`date_countdown`) est une intégration personnalisée pour [Home Assistant](https://www.home-assistant.io) qui permet de suivre les jours restants avant des événements personnels : anniversaires, anniversaires de mariage, promotions, mémoriaux, retraites ou événements spéciaux.

Entièrement configurable via l’interface graphique, aucun YAML requis. Les capteurs sont automatiquement créés pour vos dashboards Lovelace, automatisations, notifications ou alertes.

<p align="center">
  <img src="https://raw.githubusercontent.com/XAV59213/date_countdown/main/brand/icon.png" alt="Icône" width="128">
</p>

<a href="https://www.buymeacoffee.com/xav59213"> <img src="https://img.buymeacoffee.com/button-api/?text=xav59213&emoji=&slug=xav59213&button_colour=5F7FFF&font_colour=ffffff&font_family=Cookie&outline_colour=000000&coffee_colour=FFDD00" />

---

## ✨ Fonctionnalités

- ✅ Interface graphique pour ajouter, modifier ou supprimer des événements
- 📅 Types d’événements :
  - 🎂 Anniversaire
  - 💍 Anniversaire de mariage (avec intitulés des noces)
  - 🕯️ Mémorial (âge qu’aurait eu la personne, années depuis le décès)
  - 🏆 Promotion
  - 🌟 Événement spécial
  - 🏖️ Retraite (estimation de la date, médailles du travail)
- ⚙️ Capteurs automatiques :
  - État = nombre de jours restants
  - Attributs : type, date, prénom, années, intitulé des noces, etc.
- 🎨 Icônes dynamiques selon le type
- 🌍 Interface de configuration traduite en 22 langues (voir [Langues](#-langues))
- 🔔 Prêt pour Lovelace, automatisations, TTS, notifications
- 📆 Synchro agenda optionnelle : la prochaine occurrence d’un événement peut être ajoutée dans Google Agenda (ou un agenda local, CalDAV…)

---

## 🧱 Prérequis

- Home Assistant `>= 2024.7.0` — version minimale réelle du code :
  - 2024.7 : enregistrement asynchrone du chemin des cartes (`StaticPathConfig` / `async_register_static_paths`) — **bloquant** en dessous ;
  - 2024.6 : `notify.send_message` avec titre (entités de notification) ; 2024.5 : entités `notify` ;
  - 2024.3 : noms d’appareils traduits (`translation_key` des appareils) ;
  - facultatif, **2026.2** : libellé « Ajouter un événement » du bouton (`config.initiate_flow`) — avant, Home Assistant affiche son libellé par défaut (« Ajouter un service »).
- Testé en CI avec la version actuelle de Home Assistant (tests sous 2026.10).
- [HACS](https://hacs.xyz) installé

---

## ⚙️ Installation via HACS

1. Ouvrez **HACS > Intégrations**
2. Cliquez sur **⋮ > Dépôt personnalisé**
3. Ajoutez ce dépôt :
   ```
   https://github.com/XAV59213/date_countdown
   ```
   Type : **Intégration**
4. Installez **Souvenirs et Célébrations**
5. Redémarrez Home Assistant
6. Allez dans **Paramètres > Appareils & Services > Ajouter une intégration**
7. Recherchez **Souvenirs et Célébrations** ou **Date Countdown**

---

## 🔧 Configuration

### ➕ Ajouter un événement

- Dans **Paramètres > Appareils & services**, cliquez sur **Ajouter une intégration**, puis recherchez **Souvenirs et Célébrations**. Chaque événement correspond à une entrée distincte.
- Type : sélectionnez parmi les 6 types disponibles
- Nom (obligatoire), Prénom (optionnel)
- Date : `JJ/MM/AAAA`
- Pour les mémoriaux : date de décès (optionnelle)
- Pour la retraite : date de début du travail, type de carrière, option « travaux pénibles »

### 🔁 Modifier un événement

- Dans l’entrée de l’intégration : `⋮ > Options`
- L’Options flow permet de **modifier** l’événement de cette entrée et de **configurer ses notifications** (voir [🔔 Notifications](#-notifications)) ; pas d’ajout ni de suppression d’événement.

### 🗑️ Supprimer un événement

- Supprimez l’entrée correspondante dans **Paramètres > Appareils & services**.

### 📅 29 février

Les événements datés du 29 février sont observés le **28 février** les années non bissextiles (usage courant en France). Les années bissextiles, la date reste le 29 février. La date d’origine saisie n’est pas modifiée.

---

### 🚻 Genre

Pour les anniversaires, mémoriaux, retraites et promotions, un champ **Genre** (*Non précisé* par défaut, *Homme*, *Femme*) accorde les textes : « Disparue depuis 5 ans », « retraitée », « et sera une Super-Héroïne des To-Do Lists ». Les entrées existantes sont migrées automatiquement en *Non précisé* (textes neutres « Disparu(e) », comme avant). L’attribut `gender` est exposé sur chaque capteur.

Avec *Femme*, **toutes** les catégories d’âge ont leur forme féminine, dans chaque langue prise en charge (« Reine des Toboggans », « Queen of the Slides », « Königin der Rutschen », « Reina de los Toboganes », « Regina degli Scivoli »…). Les titres épicènes restent identiques (Ninja, Jedi, Guru, As, Rockstar, Sage, Légende…) ; en anglais, *Master* et *Champion* restent tels quels. Avec *Non précisé* ou *Homme*, c’est la forme masculine habituelle.

---

## 🐞 Capteurs générés

Format :
```
sensor.<type>_<nom>_<date>
```

Exemple :

```yaml
sensor.memorial_jean_01011950:
  state: 15
  attributes:
    friendly_name: "Jean - Mémorial"
    first_name: "Jean"
    event_type: "memorial"
    event_date: "01/01/1950"
    years: 76
    death_date: "15/06/2000"
    age_if_alive: 75
    years_since_death: 25
    days_to_death_anniversary: 211   # jours avant la date anniversaire du décès
    gender: "male"                   # unspecified / male / female
    notifications_enabled: false
```

> Le capteur principal porte le nom de son appareil (« Jean Dupont - Mémorial », traduit selon le type). Les capteurs **existants** gardent leur `entity_id` ; un capteur **créé** après la mise à jour reçoit un `entity_id` basé sur ce nom dans la langue de Home Assistant (ex. `sensor.anais_descamps_anniversaire`).

### 📟 Un appareil par événement

Chaque événement a son **appareil** : nom = l’événement (« Anais Descamps - Anniversaire », traduit selon le type dans les 22 langues), fabricant `XAV59213`, modèle = type d’événement traduit (« Anniversaire »), version = version de l’intégration, type *service*. Le capteur principal, le calendrier et les entités ci-dessous y sont rattachés.

À la mise à jour, l’ancien appareil unique « Date Countdown » de l’entrée est **repris** par le premier événement (même appareil : pièce, étiquettes et nom personnalisé conservés) ; les autres événements de l’entrée reçoivent leur propre appareil. Le nom, le modèle et la version sont mis à jour au démarrage **sans écraser un nom personnalisé**. Les appareils d’événements supprimés sont retirés.

> ℹ️ Avant cette version, seul le **calendrier** était rattaché à l’appareil : la page de l’appareil n’affichait donc qu’une entité avec une icône calendrier, à l’état « Désactivé ». C’est l’état normal d’une entité `calendar` (`off`) quand aucun événement n’est en cours ; elle passe à « Activé » (`on`) le jour J. Le capteur principal n’avait pas d’appareil.

### ➕ Entités par événement

En plus du capteur principal (inchangé : état = jours restants, mêmes attributs) et du calendrier, chaque événement a des entités séparées, recalculées au démarrage et chaque nuit à minuit :

| Entité (`translation_key`) | Anniversaire | Mariage | Mémorial | Promotion / Événement | Retraite | Détails |
|---|:-:|:-:|:-:|:-:|:-:|---|
| Jours restants (`days_remaining`) | ✅ | ✅ | ✅ | ✅ | ✅ | durée en jours (`d`), `measurement` |
| Prochaine date (`next_date`) | ✅ | ✅ | ✅ | ✅ | | `device_class: date` |
| Âge (`age`) | ✅ | | | | | âge actuel, en années ⁴ |
| Âge au prochain anniversaire (`next_age`) | ✅ | | | | | années ⁴ |
| Catégorie d’âge (`age_category`) | ✅ | | | | | texte traduit, accordé au genre |
| Années écoulées (`years_elapsed`) | | ✅ | | ✅ | | années ⁴ |
| Noces (`wedding`) | | ✅ | | | | noces du prochain anniversaire |
| Âge si vivant (`age_if_alive`) | | | ✅ | | | années ⁴ |
| Années depuis le décès (`years_since_death`) | | | ✅¹ | | | années ⁴ |
| Jours avant l’anniversaire du décès (`death_anniversary_days`) | | | ✅¹ | | | durée en jours |
| Date de retraite (`retirement_date`) | | | | | ✅ | `device_class: date` |
| Années travaillées (`years_worked`) | | | | | ✅ | années ⁴ |
| Médaille du travail (`work_medal`) | | | | | ✅ | `enum` : `none`, `silver`, `vermeil`, `gold`, `grand_gold` (traduits) |
| Date de naissance (`birth_date`) | ✅ | | ✅ | | | `device_class: date` |
| Date du mariage (`wedding_date`) | | ✅ | | | | `device_class: date` |
| Date de la promotion (`promotion_date`) / Date de l’événement (`event_date`) | | | | ✅ | | `device_class: date` (selon le type) |
| Date de début de carrière (`start_date`) | | | | | ✅ | `device_class: date` |
| Date de décès (`death_date`) | | | ✅¹ | | | `device_class: date` |
| Aujourd’hui (jour J) (`today`, *binary_sensor*) | ✅ | ✅ | ✅² | ✅ | ✅³ | attribut `occasion` |

¹ seulement si une date de décès est renseignée · ² aussi le jour anniversaire du décès (`occasion: death_anniversary`) · ³ le jour du départ à la retraite · ⁴ unité dans la langue de Home Assistant (« ans », « years », « Jahre »… 22 langues)

> **Unité des années.** Home Assistant applique toujours la traduction **anglaise** des unités déclarées dans les fichiers de traduction (`unit_of_measurement` : volontaire, pour que les statistiques ne dépendent pas de la langue) — d’où « years » en 1.2.21–1.2.22. L’intégration fixe donc elle-même l’unité selon la langue de HA. Les statistiques déjà enregistrées en « years » sont **renommées** au démarrage (les valeurs sont identiques, seul le libellé change) : pas de réparation « unité modifiée », pas de perte d’historique. Si vous changez la langue de HA, l’unité suit au redémarrage suivant, de la même façon.

`unique_id` stables : `<unique_id du capteur principal>_<clé>` (ex. `birthday_descamps_15062001_days_remaining`). Exemple d’`entity_id` en français : `sensor.anais_descamps_anniversaire_jours_restants`, `binary_sensor.anais_descamps_anniversaire_aujourd_hui_jour_j`.

> Cartes Lovelace : la détection automatique ne prend que les capteurs principaux (attribut `event_type`). Si vous indiquez une entité secondaire (`sensor.…_jours_restants`, `binary_sensor.…_aujourd_hui_jour_j`, une date…), la carte utilise le capteur principal du **même appareil** ; plusieurs entités d’un même événement ne l’affichent qu’une fois. Les éditeurs ne proposent que les capteurs principaux (du bon type pour les cartes Informations et Mémoriaux).

---

## 🎂 Carte Lovelace

L'intégration fournit sa propre carte **« Informations »**, chargée automatiquement (aucune ressource à ajouter, rien à copier dans `www`).

**Ajout via l'interface** : Tableau de bord → ✏️ Modifier → **Ajouter une carte** → chercher **« Souvenirs et Célébrations — Informations »**. L'éditeur permet de régler le titre, de choisir les capteurs d'événements (vide = tous les anniversaires détectés) et les options d'affichage.

![Carte Informations](https://raw.githubusercontent.com/XAV59213/date_countdown/main/docs/cartes/informations.png)

Exemple de rendu :

> **Informations** 🎂
> Aujourd'hui, pas d'anniversaire.
> Le prochain anniversaire est dans 54 jours
> Océane aura 25 ans
> et sera un(e) Super-Héros des To-Do Lists !

**YAML** :

```yaml
type: custom:date-countdown-informations-card
title: Informations
entities:            # facultatif
  - sensor.anniversaire_oceane
show_icon: true
show_category: true
show_upcoming: true
```

> Si la carte n'apparaît pas après une mise à jour, vider le cache du navigateur. En dernier recours, ajouter manuellement la ressource `/date_countdown/date-countdown-card.js` (module JavaScript).

## 🎨 Cartes Lovelace

En plus de la carte **Informations**, l'intégration livre **4 cartes natives** dans le même module (`/date_countdown/date-countdown-card.js`, chargé automatiquement). Elles se trouvent dans **Ajouter une carte** en cherchant **« Souvenirs et Célébrations »**, avec aperçu en direct et éditeur visuel en français. Elles suivent le thème Home Assistant (clair / sombre), détectent seules les capteurs de l'intégration, et un clic sur un événement ouvre sa fiche (*more-info*). Aucune dépendance externe.

| Carte | Type | Rôle |
|---|---|---|
| Liste / Agenda | `custom:date-countdown-list-card` | Tous les événements, groupés par type ou en liste unique |
| Compte à rebours | `custom:date-countdown-countdown-card` | Un événement en grand, anneau de progression, confettis le jour J |
| Frise des mois | `custom:date-countdown-timeline-card` | Les N prochains mois et leurs événements |
| Mémoriaux | `custom:date-countdown-memorial-card` | Carte sobre en mémoire des disparus |

**Aperçu de toutes les cartes** (thème clair, puis sombre) :

![Aperçu de toutes les cartes](https://raw.githubusercontent.com/XAV59213/date_countdown/main/docs/cartes/apercu-global.png)

<details><summary>Thème sombre</summary>

![Aperçu de toutes les cartes, thème sombre](https://raw.githubusercontent.com/XAV59213/date_countdown/main/docs/cartes/apercu-global-sombre.png)

</details>

<details><summary>In English (Home Assistant en anglais)</summary>

![All cards, English](https://raw.githubusercontent.com/XAV59213/date_countdown/main/docs/cartes/apercu-global-en.png)

</details>

Les cartes s’affichent dans la langue du profil Home Assistant (fr, en, de, es, it ; anglais sinon) et accordent les textes selon le genre de l’événement.

Badges : **Aujourd'hui !** (rose), **Demain / J-1 à J-6** (orange), **J-7 à J-29** (bleu), au-delà gris. 🔔 = notifications natives actives pour l'événement.

### 📋 Liste / Agenda

| | |
|---|---|
| ![Liste](https://raw.githubusercontent.com/XAV59213/date_countdown/main/docs/cartes/liste.png) | ![Liste le jour J](https://raw.githubusercontent.com/XAV59213/date_countdown/main/docs/cartes/liste-jour-j.png) |
| ![Liste compacte](https://raw.githubusercontent.com/XAV59213/date_countdown/main/docs/cartes/liste-compacte.png) | ![Liste compacte, thème sombre](https://raw.githubusercontent.com/XAV59213/date_countdown/main/docs/cartes/liste-compacte-sombre.png) |

Sections 🎂 Anniversaires, 💍 Mariages, 🕯️ Mémoriaux, 🏆 Promotions, ⭐ Événements, 🏖️ Retraites, triées par proximité. Chaque ligne affiche la date (« mercredi 13 janvier »), l'âge à venir, la catégorie d'âge, les noces, l'âge qu'aurait eu la personne, la médaille du travail…

| Option | Défaut | Description |
|---|---|---|
| `title` | `Souvenirs et Célébrations` | Titre (vide = pas d'en-tête) |
| `entities` | *(auto)* | Sélection manuelle de capteurs ; vide = tous les capteurs de l'intégration |
| `types` | *(tous)* | `birthday`, `anniversary`, `memorial`, `promotion`, `special_event`, `retirement` |
| `group_by_type` | `true` | Sections par type, sinon liste unique triée |
| `max_items` | `0` | Nombre maximum d'événements (0 = illimité) |
| `horizon_days` | `0` | N'affiche que les N prochains jours (0 = sans limite) |
| `hide_today` | `false` | Masque les événements du jour |
| `hide_past` | `false` | Masque les retraites déjà passées |
| `compact` | `false` | Lignes resserrées |
| `show_date` / `show_details` | `true` | Date / détails (âge, noces, catégorie…) |
| `show_icon` | `true` | Emoji dans le titre |

```yaml
type: custom:date-countdown-list-card
title: Souvenirs et Célébrations
group_by_type: true
max_items: 10
horizon_days: 120
```

### ⏳ Compte à rebours

| | |
|---|---|
| ![Compte à rebours](https://raw.githubusercontent.com/XAV59213/date_countdown/main/docs/cartes/compte-a-rebours.png) | ![Jour J avec confettis](https://raw.githubusercontent.com/XAV59213/date_countdown/main/docs/cartes/compte-a-rebours-jour-j.png) |
| ![Choix automatique (mariages)](https://raw.githubusercontent.com/XAV59213/date_countdown/main/docs/cartes/compte-a-rebours-auto.png) | ![Thème sombre](https://raw.githubusercontent.com/XAV59213/date_countdown/main/docs/cartes/compte-a-rebours-sombre.png) |

Le prochain événement (ou celui choisi) en grand : nombre de jours, anneau de progression sur l'année (sur la carrière pour une retraite), sous-titre « Océane aura 25 ans · Super-Héros des To-Do Lists ». Le jour J : 🎉, fond festif et confettis CSS légers (jamais pour un mémorial ; désactivés si le système demande de réduire les animations).

| Option | Défaut | Description |
|---|---|---|
| `entity` | *(auto)* | Capteur à afficher ; vide = le prochain événement |
| `title` | *(selon le type)* | « Prochain anniversaire », « Prochaine retraite »… |
| `types` | *(tous)* | Types pris en compte pour le choix automatique |
| `show_ring` | `true` | Anneau de progression |
| `show_date` / `show_details` | `true` | Date / catégorie, noces, médaille… |
| `celebrate` | `true` | Animation festive le jour J |

```yaml
type: custom:date-countdown-countdown-card
entity: sensor.oceane_dupont_anniversaire
celebrate: true
```

### 📅 Frise des mois

| | |
|---|---|
| ![Frise verticale](https://raw.githubusercontent.com/XAV59213/date_countdown/main/docs/cartes/frise.png) | ![Frise en grille](https://raw.githubusercontent.com/XAV59213/date_countdown/main/docs/cartes/frise-grille.png) |

Les 12 (ou N) prochains mois, en frise verticale ou en grille ; puces colorées par type, badge pour les événements à moins de 30 jours, légende.

| Option | Défaut | Description |
|---|---|---|
| `title` | `Frise des célébrations` | Titre |
| `months` | `12` | Nombre de mois (1 à 12) |
| `layout` | `frise` | `frise` (verticale) ou `grid` (grille de mois) |
| `show_empty_months` | `true` | Affiche les mois sans événement |
| `show_details` | `true` | Âge / détail à côté du nom |
| `entities` / `types` | *(auto / tous)* | Comme la carte Liste |

```yaml
type: custom:date-countdown-timeline-card
months: 6
layout: grid
show_empty_months: false
```

### 🕯️ Mémoriaux

| | |
|---|---|
| ![Mémoriaux](https://raw.githubusercontent.com/XAV59213/date_countdown/main/docs/cartes/memoriaux.png) | ![Mémoriaux, thème sombre](https://raw.githubusercontent.com/XAV59213/date_countdown/main/docs/cartes/memoriaux-sombre.png) |

Ton sobre, bougie à la flamme douce : « aurait eu 92 ans le 17 décembre », « disparu(e) depuis 8 ans · † 3 mai 2018 · à 83 ans ».

| Option | Défaut | Description |
|---|---|---|
| `title` | `En mémoire` | Titre |
| `entities` | *(auto)* | Capteurs de mémoriaux ; vide = tous |
| `sort` | `date` | `date` (le plus proche) ou `name` |
| `max_items` | `0` | Nombre maximum (0 = illimité) |
| `show_death_date` / `show_age_at_death` | `true` | Date et âge au décès |
| `show_countdown` | `true` | Badge « dans N jours » |
| `flicker` | `true` | Flamme animée (désactivée si « réduire les animations ») |

```yaml
type: custom:date-countdown-memorial-card
title: En mémoire
sort: date
```

D'autres exemples (dont une vue *sections* complète) sont dans [`examples/lovelace/`](examples/lovelace/). Un aperçu local avec des données fictives est disponible dans [`docs/apercu-cartes.html`](docs/apercu-cartes.html) (`python3 -m http.server` à la racine du dépôt, puis `/docs/apercu-cartes.html`, `?theme=dark`, `?jourj=1`).

> Attributs ajoutés aux capteurs pour les cartes : `notifications_enabled` (🔔) sur tous les capteurs, `retirement_date` (JJ/MM/AAAA) sur les retraites.

## 🖼️ Exemple Lovelace (mémoriaux à venir)

```yaml
type: markdown
content: |
  ## 🕯️ Mémoriaux à venir
  {% set ns = namespace(events=[]) %}
  {% for entity in states.sensor if entity.entity_id.endswith('memorial') %}
    {% if (entity.state | int(0)) > 0 %}
      {% set ns.events = ns.events + [entity] %}
    {% endif %}
  {% endfor %}
  {% for e in ns.events | sort(attribute='state') | slice(2) %}
  - **{{ state_attr(e.entity_id, 'friendly_name') }}** : {{ e.state }} jours
    - Âge au prochain anniversaire : {{ state_attr(e.entity_id, 'years') }} ans
    - Âge s’il était en vie : {{ state_attr(e.entity_id, 'age_if_alive') }}
    {% if state_attr(e.entity_id, 'death_date') %}
    - Décès : {{ state_attr(e.entity_id, 'death_date') }} ({{ state_attr(e.entity_id, 'years_since_death') }} ans)
    {% endif %}
  {% endfor %}
```

---

## 🔔 Notifications

Chaque événement peut envoyer **une notification native le jour J**, sans automatisation à écrire.

**Réglage :** *Paramètres → Appareils et services → Souvenirs et Célébrations → (votre événement) → Configurer → Configurer les notifications 🔔*

| Option | Clé | Défaut | Description |
|---|---|---|---|
| Activer les notifications | `enabled` | désactivé | Active l’envoi pour cette entrée |
| Cibles de notification | `targets` | — | Un ou plusieurs services `notify.*` classiques (ex. `notify.mobile_app_mon_telephone`) ; la liste est construite à partir des services notify disponibles, saisie manuelle possible |
| Entités de notification | `entities` | — | Entités `notify.*` modernes (ex. `notify.mon_telephone`), envoyées via `notify.send_message` ; combinables avec les services ci-dessus |
| Heure d’envoi | `time` | `09:00` | Heure locale de Home Assistant |
| Rappel J-N | `reminder_days` | `0` | Rappel N jours avant (ex. `7`) ; `0` = désactivé |
| Rappel de l’anniversaire du décès | `death_anniversary` | désactivé | Mémoriaux : notification distincte à la date anniversaire du décès (et rappel J-N si réglé) |
| Notification persistante | `persistent` | désactivé | Affiche aussi le message dans les notifications de Home Assistant |

Les options sont enregistrées dans les options de l’entrée, sous la clé `notifications`.

**Exemples de messages :**

| Type | Jour J |
|---|---|
| 🎂 Anniversaire | « 🎂 Aujourd’hui, Océane a 25 ans ! Super-Héros des To-Do Lists » |
| 💍 Mariage | « 💍 Aujourd’hui, Paul et Marie fête 25 ans de mariage : Noces d'Argent ! » |
| 🕯️ Mémorial | « 🕯️ Aujourd’hui, Jean aurait eu 80 ans. Disparu(e) depuis 5 ans. Une pensée en sa mémoire. » |
| 🏆 Promotion | « 🏆 Aujourd’hui, Luc Dupont fête 5 ans de promotion ! » |
| ⭐ Événement spécial | « ⭐ Aujourd’hui : Rencontre (10 ans) ! » |
| 🏖️ Retraite | « 🏖️ Aujourd’hui, Alain part à la retraite après 45 ans de travail ! Médaille du travail : … » |

Rappel J-N : « ⏳ Dans 7 jours : anniversaire d’Océane (25 ans) » (« Demain : … » pour J-1).

Anniversaire du décès (option `death_anniversary`) : « 🕯️ Il y a 6 ans aujourd’hui, Jeanne nous quittait. Une pensée en sa mémoire. » et, avec un rappel J-N, « ⏳ Dans 7 jours : anniversaire du décès de Jeanne (6 ans) ». Anti-doublon séparé de celui du jour J.

> 📅 Indépendamment de cette option, le **calendrier** d’un mémorial affiche toujours l’anniversaire du décès, avec un texte sobre : « Jeanne Martin - Mémorial (Anniversaire du décès : 6 ans) ». L’option ne règle que la notification (comme le calendrier affiche les anniversaires sans que les notifications soient actives).

Les messages suivent la **langue de Home Assistant** (français, anglais, allemand, espagnol, italien ; anglais pour les autres langues) et le **genre** choisi pour l’événement (« Disparu » / « Disparue » / « Disparu(e) »).

**Fonctionnement :**
- le jour J est celui où le capteur vaut `0` (même calcul que le capteur) ; pour la retraite, uniquement le jour du départ ;
- **anti-doublon** : chaque envoi est mémorisé (`.storage/date_countdown.notifications`), rien n’est renvoyé après un redémarrage ;
- **rattrapage** : si Home Assistant redémarre après l’heure prévue le jour J, la notification est envoyée une fois au démarrage ;
- si une cible échoue, les autres reçoivent quand même le message (avertissement dans les logs) ; si tout échoue, un nouvel essai a lieu 10 minutes plus tard.

**Tester :** *Outils de développement → Actions →* `date_countdown.send_test_notification`

```yaml
action: date_countdown.send_test_notification
data:
  entity_id: sensor.oceane_dupont_anniversaire   # ou entry_id: <id de l’entrée>
```

Le test envoie immédiatement un message (préfixé « 🧪 Test – ») aux cibles configurées, même si les notifications sont désactivées ; sans cible, il crée une notification persistante.

> Les services `notify.*` classiques (`notify.mobile_app_…`, `notify.notify`, `notify.persistent_notification`…) **et** les entités de notification modernes (`notify.send_message` avec `entity_id`) sont pris en charge. Une ancienne cible saisie dans `targets` qui n’existe plus comme service mais comme entité `notify.*` est envoyée automatiquement via `notify.send_message`.

---

## 📆 Synchro agenda (Google…)

Pour chaque événement, vous pouvez choisir **un agenda cible** : Google Agenda, agenda local, CalDAV… n’importe quel agenda de Home Assistant qui accepte l’ajout d’événements. L’intégration y ajoute alors **la prochaine occurrence**, en journée entière.

**Réglage :**
- à la création : *Ajouter une intégration → Souvenirs et Célébrations*, en bas du formulaire des détails ;
- ensuite : *⋮ > Options → Modifier un événement*.

| Option | Clé | Défaut | Description |
|---|---|---|---|
| Agenda cible | `sync_calendar` | — | Agenda où ajouter l’événement (ex. `calendar.famille`). Vide = pas de synchro |
| Jours d’avance | `sync_days_before` | `0` | `0` = ajouter la prochaine occurrence dès maintenant ; `N` = l’ajouter seulement à partir de N jours avant |

**Fonctionnement :**
- l’événement est créé avec l’action `calendar.create_event` ; le titre reprend celui du calendrier de l’intégration (nom, type, âge ou années, noces…), et la description indique « Ajouté par Souvenirs et Célébrations » (dans la langue de Home Assistant) ;
- pour un mémorial avec date de décès, le prochain anniversaire du décès est aussi ajouté ;
- pour une retraite, la date de retraite est ajoutée si elle n’est pas passée ;
- **pas de doublon** : chaque occurrence ajoutée est mémorisée (`.storage/date_countdown.calendar_sync`). La suivante n’est ajoutée qu’une fois le jour passé, lors de la vérification quotidienne (00:05) ou au démarrage ;
- si l’agenda est introuvable, indisponible ou si l’ajout échoue, un avertissement est écrit dans les logs et l’intégration réessaie plus tard, sans bloquer le reste ;
- les événements déjà ajoutés ne sont pas supprimés ni modifiés si vous changez ou retirez l’agenda cible.

---

## 🔔 Exemple d’automatisation

```yaml
automation:
  - alias: "Rappel mémorial 7 jours avant"
    trigger:
      platform: numeric_state
      entity_id: sensor.memorial_jean_01011950
      value: 7
    action:
      service: notify.notify
      data:
        message: >
          📅 Dans 7 jours : anniversaire de {{ state_attr('sensor.memorial_jean_01011950', 'friendly_name') }}.
          Âge s’il était en vie : {{ state_attr('sensor.memorial_jean_01011950', 'age_if_alive') }} ans.
```

---

## 🛠️ Dépannage

### Les capteurs n’apparaissent pas ?
- Vérifiez que les dates sont bien au format `JJ/MM/AAAA`
- Redémarrez Home Assistant après ajout ou suppression d’événements

### Problème avec les mémoriaux ?
- `death_date` : format `JJ/MM/AAAA`
- Vérifiez les attributs dans **Développeur > États**

### Télécharger les diagnostics

Paramètres → Appareils et services → Souvenirs et Célébrations → ⋮ → **Télécharger les diagnostics** (pour l’entrée, ou depuis la page d’un appareil pour un seul événement). Le fichier contient la version, la langue, les options, les événements (types, dates, genre), les appareils, les états et attributs des entités et l’anti-doublon des notifications.

Masqué : les **noms et prénoms** (remplacés par `event_1`, `event_2`… partout : options, `entity_id`, `unique_id`, noms d’appareils, `friendly_name`), le titre de l’entrée, les noms personnalisés et les **cibles de notification** (`targets`, `entities`). Les **dates** restent visibles (indispensables pour vérifier un calcul de jours ou d’âge) : relisez le fichier avant de le publier.

### Activer les logs de debug

```yaml
logger:
  default: info
  logs:
    custom_components.date_countdown: debug
```

---

## 🌍 Langues

L’interface de configuration (assistant d’ajout, Options, notifications, service de test, messages d’erreur) est traduite en **22 langues** :

🇫🇷 français (`fr`) · 🇬🇧 anglais (`en`) · 🇩🇪 allemand (`de`) · 🇪🇸 espagnol (`es`) · 🇮🇹 italien (`it`) · 🇵🇹 portugais (`pt`) · 🇧🇷 portugais du Brésil (`pt-BR`) · 🇳🇱 néerlandais (`nl`) · 🇵🇱 polonais (`pl`) · 🇷🇺 russe (`ru`) · 🇸🇪 suédois (`sv`) · 🇳🇴 norvégien bokmål (`nb`) · 🇩🇰 danois (`da`) · 🇫🇮 finnois (`fi`) · 🇨🇿 tchèque (`cs`) · 🇸🇰 slovaque (`sk`) · 🇭🇺 hongrois (`hu`) · 🇹🇷 turc (`tr`) · 🇬🇷 grec (`el`) · 🇷🇴 roumain (`ro`) · 🇺🇦 ukrainien (`uk`) · catalan (`ca`)

Home Assistant choisit automatiquement la langue de votre profil.

Les **textes générés** suivent aussi la langue de Home Assistant (`hass.config.language`) :

| Élément | Langues |
|---|---|
| Noms des capteurs (`Océane Dupont - Birthday`…), listes « Type d’événement », « Type de carrière », « Genre » | les 22 langues |
| Libellés des types d’événements, médailles du travail (attribut `work_medal`, calendrier), titre des notifications | les 22 langues (mêmes textes que l’interface) |
| Messages des notifications, résumés du calendrier | fr, en, de, es, it (anglais sinon) |
| Catégories d’âge humoristiques (accordées au genre), noces | fr, en, de, es, it (anglais sinon) |
| Cartes Lovelace (textes et éditeurs) | fr, en, de, es, it selon la langue du profil (anglais sinon) |

> Les noms des noces suivent la liste française de l’intégration (Coton, Cuir, Froment…) traduite matière par matière : « Silberhochzeit », « Bodas de Plata », « Nozze d’Oro »… Ils peuvent différer des traditions locales.

> Les attributs `age_category`, `wedding_type` et `work_medal` sont donc traduits : une automatisation qui compare leur valeur en français doit en tenir compte. Pour une automatisation indépendante de la langue, utilisez plutôt les **clés stables** :
>
> | Attribut traduit | Clé stable à comparer |
> |---|---|
> | `age_category` | `years` (l’âge : une catégorie par âge, 0 à 120 ans) |
> | `wedding_type` | `wedding_key` (`cotton`, `leather`… `silver` à 25 ans, `gold` à 50 ans, `diamond` à 60 ans) |
> | `work_medal` | `work_medal_key` (`silver`, `vermeil`, `gold`, `grand_gold`), ou l’état du capteur `…_work_medal` |
>
> Exemple (remplacez l’entity_id par celui de votre capteur) : `{{ state_attr('sensor.paul_et_marie_anniversaire_de_mariage', 'wedding_key') == 'silver' }}`.

Côté code, `const.py` ne contient plus que ces clés stables ; les libellés sont dans `translations/*.json` (types, médailles, titre) et `i18n_data.py` (catégories d’âge et noces fr/en/de/es/it).

Pour vérifier les fichiers de traduction (JSON valide, mêmes clés et mêmes placeholders `{...}` que `en.json`) :

```bash
python3 scripts/check_translations.py
```

---

## 📁 Structure technique

| Fichier                                | Rôle                                             |
|----------------------------------------|--------------------------------------------------|
| `__init__.py`                          | Initialisation du composant                     |
| `config_flow.py`                       | Flux de configuration UI                        |
| `sensor.py`                            | Création et mise à jour des capteurs            |
| `calendar.py`                          | Calendrier des occurrences (50 ans)             |
| `calendar_sync.py`                     | Synchro agenda (Google Agenda, agenda local…)   |
| `binary_sensor.py`                     | Entité « Aujourd’hui (jour J) »                  |
| `entity.py`                            | Appareil par événement                           |
| `diagnostics.py`                       | Diagnostics (données personnelles masquées)      |
| `date_utils.py`                        | Dates d’anniversaire, y compris le 29 février   |
| `const.py`                             | Types, formats, intitulés, noces                |
| `i18n.py`, `i18n_data.py`              | Textes générés multilingues (fr, en, de, es, it) |
| `notifications.py`                     | Notifications natives                           |
| `translations/*.json`                  | Traductions de l’interface (22 langues)         |
| `manifest.json`                        | Métadonnées HACS                                |
| `brand/icon.png`                       | Icône HACS (512×512)                            |
| `brand/logo.png`                       | Logo                                            |

---

## 👨‍💻 Crédits

- Auteur : [@XAV59213](https://github.com/XAV59213)
- Licence : [MIT](https://github.com/XAV59213/date_countdown/blob/main/LICENSE)
- Dépôt : [https://github.com/XAV59213/date_countdown](https://github.com/XAV59213/date_countdown)

---

## 📢 Support

💬 Pour toute question, bug ou suggestion :
➡️ [Créer une issue sur GitHub](https://github.com/XAV59213/date_countdown/issues)
