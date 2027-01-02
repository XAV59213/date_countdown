# Changelog

## 1.2.26 — 2027-01-02

### Corrigé
- Remplacement des usages dépréciés de Home Assistant : valeur, unité et attributs des capteurs via `_attr_native_value`, `_attr_native_unit_of_measurement` et `_attr_extra_state_attributes` ; `dt_util.get_default_time_zone()` ; lecture de `DeviceInfo` via `as_dict()` ; options de sélecteur typées `SelectOptionDict` ; chemin texte pour `StaticPathConfig` ; clé `KEY_HASS` pour servir la carte. Comportement inchangé.
- Tests : `tests/test_usages_deprecies.py`.

### Modifié
- 🧱 **Version minimale de Home Assistant : 2026.12.2** (`hacs.json`, README français et anglais) au lieu de 2024.7.0, en raison de la faille de sécurité d’orjson.

## 1.2.25 — 2026-12-31

### Ajouté
- 📆 **Synchro agenda (Google…)** : option par événement, à la création ou dans *Options → Modifier un événement*. On choisit un **agenda cible** parmi les agendas qui acceptent l’ajout d’événements (Google Agenda, agenda local, CalDAV…) et, si on veut, un nombre de **jours d’avance** (0 = dès maintenant). La prochaine occurrence est ajoutée en journée entière via `calendar.create_event`, avec le titre du calendrier de l’intégration et la description « Ajouté par Souvenirs et Célébrations ». Les mémoriaux ajoutent aussi le prochain anniversaire du décès. Anti-doublon persistant (`.storage/date_countdown.calendar_sync`), vérification au démarrage et chaque jour à 00:05. Agenda indisponible ou échec : avertissement dans les logs, nouvel essai plus tard.
- Traductions des nouveaux champs dans les 22 langues.
- 🌍 **README en anglais** : traduction complète du README dans [README.en.md](README.en.md), liée depuis le README français.
- Tests : `tests/test_synchro_agenda.py`.

## 1.2.24 — 2026-11-20

### Ajouté
- 🏷️ Badge **Forum Domotique** en haut du README : bouton cliquable vers le [sujet de présentation](https://forumdomotique.com/forums/topic/4093-%F0%9F%8E%82-int%C3%A9gration-home-assistant-souvenirs-et-c%C3%A9l%C3%A9brations/) sur Forum Domotique.
- ⭐ Badge **GitHub Stars** en haut du README, à côté des autres badges, vers la [page des étoiles](https://github.com/XAV59213/date_countdown/stargazers) du dépôt.

## 1.2.23 — 2026-11-20

### Ajouté
- 📅 **Capteurs de dates d’origine** : « Date de naissance » (anniversaires, mémoriaux), « Date du mariage », « Date de la promotion », « Date de l’événement », « Date de début de carrière » (retraites) et « Date de décès » (mémoriaux avec date de décès). `device_class: date`, `unique_id` `<principal>_<clé>` (`birth_date`, `wedding_date`, `promotion_date`, `event_date`, `start_date`, `death_date`), noms en 22 langues.
- 🩺 **Diagnostics** (entrée et appareil) : version, langue, options, événements, appareils, entités (états, attributs), anti-doublon des notifications. Noms des personnes pseudonymisés (`event_1`…), titre, noms personnalisés et cibles de notification masqués ; dates conservées.
- 🎨 **Cartes** : une entité secondaire (jours restants, âge, date, `binary_sensor` « Aujourd’hui »…) est remplacée par le capteur principal du même appareil (`hass.entities` / `device_id`) ; pas de doublon dans les listes. Les éditeurs ne proposent que les capteurs principaux (du bon type pour Informations et Mémoriaux).
- Tests : `tests/test_unites_diagnostics.py`, `tests/test_statistiques.py`, `tests/test_cards_js.py` (+ `tests/js/resolve_test.js`).

### Modifié
- 🌍 **Unité des années localisée** (« ans », « Jahre », « años »… 22 langues) au lieu de « years » : Home Assistant n’applique que la traduction anglaise des unités déclarées en traduction, l’intégration fixe donc l’unité selon la langue de HA. Les statistiques existantes en « years » sont renommées au démarrage (mêmes valeurs) : pas de réparation « unité modifiée ».
- `unit_of_measurement` retiré des fichiers de traduction (remplacé par l’unité localisée).
- `manifest.json` : `recorder` ajouté à `after_dependencies` (réétiquetage des statistiques, l’enregistreur reste facultatif).
- 🧱 **Version minimale de Home Assistant : 2024.7.0** (`hacs.json`, README) au lieu de 2024.6.0 : le code utilise `StaticPathConfig` / `async_register_static_paths` (2024.7), les entités `notify.send_message` avec titre (2024.6) et les noms d’appareils traduits (2024.3). Le libellé « Ajouter un événement » (`config.initiate_flow`) n’apparaît qu’à partir de 2026.2 (libellé par défaut avant).

## 1.2.22 — 2026-11-20

### Modifié
- 🌍 **Plus de français en dur dans les constantes** : `const.py` ne contient plus que des clés stables. Catégories d’âge : la clé est l’âge, et les icônes sont indexées par âge. Noces : `cotton` … `silver` (25 ans) … `gold` (50 ans) … `diamond` (60 ans). Médailles : `silver`, `vermeil`, `gold`, `grand_gold`. Les libellés sont traduits à l’affichage : `i18n_data.py` pour les catégories d’âge et les noces (fr, en, de, es, it), `translations/*.json` pour le reste.
- 🌍 **22 langues** pour les libellés des types d’événements (titre des entrées, résumés), les médailles du travail (attribut `work_medal`, calendrier, notifications) et le titre des notifications. Ils reprennent les textes de `translations/*.json`, au lieu de 5 langues avec repli anglais. Aucun changement en fr, en, de, es et it.
- Titre d’une entrée vide traduit (fr, en, de, es, it). Suppression des descriptions françaises inutilisées des champs de l’assistant (le frontend affiche les traductions) et de la constante `NOTIFY_TITLE`, inutilisée.

### Ajouté
- Attributs stables pour les automatisations, indépendants de la langue : `wedding_key` (anniversaires de mariage) et `work_medal_key` (retraites). Les attributs traduits `wedding_type`, `work_medal` et `age_category` sont inchangés.
- Tests : `tests/test_constantes.py`.

## 1.2.21 — 2026-11-20

### Ajouté
- 📟 **Un appareil par événement** : nom = l’événement (« Anais Descamps - Anniversaire », traduit selon le type, 22 langues), fabricant `XAV59213`, modèle = type d’événement traduit, version de l’intégration, type *service*. Le capteur principal (qui n’avait pas d’appareil) et le calendrier y sont rattachés.
- ➕ **Entités séparées par événement** (créées selon le type) : jours restants, prochaine date, âge et âge au prochain anniversaire, catégorie d’âge, années écoulées, noces, âge si vivant, années depuis le décès, jours avant l’anniversaire du décès, date de retraite, années travaillées, médaille du travail (`enum` traduit) et `binary_sensor` « Aujourd’hui (jour J) ». Noms via `translation_key` (22 langues), `unique_id` stables, icônes, `device_class` / unités adaptés, recalcul au démarrage et à minuit.
- Le service `send_test_notification` accepte aussi une entité secondaire de l’événement.
- Tests : `tests/test_capteurs.py` (appareils, entités par type, valeurs, minuit, jour J, migration de l’ancien appareil, nom personnalisé conservé, entity_id inchangés).

### Modifié
- L’ancien appareil unique « Date Countdown » de chaque entrée est repris par le premier événement (même appareil, nom personnalisé conservé) ; nom, modèle et version mis à jour au démarrage ; appareils d’événements supprimés retirés.
- Le capteur principal prend le nom de son appareil (texte identique : « Anais Descamps - Anniversaire ») ; ses attributs et son état sont inchangés, les `entity_id` existants aussi.
- 🏷️ **Page de l’intégration** (Paramètres → Appareils et services → Souvenirs et Célébrations) : le bouton « Ajouter un hub » devient **« Ajouter un événement »** (traduction `config.initiate_flow.user`, 22 langues), et la section des entrées s’appelle **« Services »** au lieu de « Ponts » (`integration_type` : `hub` → `service`, comme les intégrations de calcul de dates du cœur : Workday, Season, Moon, Sun). Aucun effet sur les entrées, appareils, capteurs ou automatisations existants.
- Tests : `tests/test_libelles.py`.

## 1.2.20 — 2026-11-20

### Ajouté
- 📅 **Calendrier des mémoriaux** : l’anniversaire du décès apparaît chaque année (à partir de l’année suivant le décès, 29 février → 28 février) avec un texte sobre « Jeanne Martin - Mémorial (Anniversaire du décès : 6 ans) », traduit en fr, en, de, es, it. Toujours affiché, indépendamment de l’option de notification `death_anniversary`. L’état du calendrier (prochain événement) prend la date la plus proche entre anniversaire de naissance et anniversaire du décès.
- 🌍 **Catégories d’âge et noces en allemand, espagnol et italien** (121 catégories, 60 noces par langue) ; repli anglais conservé pour les autres langues.
- 🚻 **Formes féminines pour toutes les catégories d’âge** en fr, en, de, es, it (« Impératrice », « Königin », « Emperatriz », « Campionessa », « Weise »…) ; titres épicènes inchangés.
- 🎨 Éditeurs des cartes Lovelace et sélecteur de cartes en allemand, espagnol et italien.
- Tests : `tests/test_finitions.py` (tables complètes, féminin de chaque catégorie dans chaque langue, noces, calendrier des mémoriaux, clés des éditeurs).

### Modifié
- Formes féminines appliquées par mot entier (plus de remplacement partiel) ; nouveau module `i18n_data.py` pour les tables de/es/it.

### Corrigé
- 🐛 **Options → Modifier un événement** : l’écran « Sélectionnez un événement à modifier » s’affichait d’emblée avec l’erreur « Veuillez sélectionner un événement… », même avec l’événement coché. L’étape de sélection était appelée avec une saisie vide (`{}`) au lieu d’être simplement affichée. Le formulaire s’affiche maintenant sans erreur, le premier événement est pré-sélectionné et la valeur est validée de façon robuste.
- Message d’erreur « event_required » : « dans la liste » au lieu de « dans la liste déroulante » (fr, en).
- Tests : `tests/test_options_flow.py` (parcours complet des Options : sélection → type → édition → sauvegarde, notifications ; entrées migrées depuis 1.2.18 et neuves, un ou plusieurs événements).

## 1.2.19 — 2026-11-20

### Ajouté
- 🔔 **Entités de notification modernes** : nouveau champ « Entités de notification » (`entities`) dans *Configurer les notifications*, envoi via `notify.send_message` avec `entity_id`, combinable avec les services `notify.*` classiques. Une ancienne cible `targets` qui n’est plus un service mais une entité est envoyée automatiquement par `notify.send_message`.
- 🕯️ **Rappel de l’anniversaire du décès** (mémoriaux, option `death_anniversary`) : notification distincte à la date anniversaire du décès (29 février → 28 février les années non bissextiles), et rappel J-N si réglé ; anti-doublon séparé. Attribut `days_to_death_anniversary`.
- 🚻 **Genre par événement** (*Non précisé* / *Homme* / *Femme*) dans l’assistant et les Options (anniversaires, mémoriaux, retraites, promotions) : accords des notifications (« Disparue », « Thinking of her »), des catégories d’âge au féminin (« Super-Héroïne », « Reine », « Impératrice »…) et des cartes Lovelace. Attribut `gender`.
- 🌍 **Textes générés traduits selon la langue de Home Assistant** : noms des capteurs via `translation_key` (22 langues), notifications, types, médailles et résumés du calendrier (fr, en, de, es, it), catégories d’âge et noces (fr, en) ; repli anglais.
- 🌍 **Cartes Lovelace multilingues** (fr, en, de, es, it selon `hass.locale.language`, repli anglais) ; éditeurs et sélecteur de cartes en fr / en.
- Listes « Type d’événement », « Type de carrière » et « Genre » de l’assistant traduites (`translation_key` des sélecteurs).
- Tests : `tests/test_ameliorations.py` (langues, genre, anniversaire du décès, entités notify, migration, calendrier).

### Modifié
- Migration douce des entrées (version 1.2) : `gender: unspecified` ajouté aux événements existants, textes inchangés.
- Le nom du calendrier affiche le type traduit (« Océane Dupont - Anniversaire ») au lieu de la clé brute (`birthday`).
- Les attributs `age_category`, `wedding_type` et `work_medal` suivent la langue de Home Assistant (en français pour une instance en français, comme avant).
- Aperçu `docs/apercu-cartes.html` : paramètre `?lang=` et genres d’exemple.

## 1.2.18 — 2026-11-20

### Ajouté
- 🌍 **Traductions de l’interface en 22 langues** : allemand (`de`), espagnol (`es`), italien (`it`), portugais (`pt`), portugais du Brésil (`pt-BR`), néerlandais (`nl`), polonais (`pl`), russe (`ru`), suédois (`sv`), norvégien bokmål (`nb`), danois (`da`), finnois (`fi`), tchèque (`cs`), slovaque (`sk`), hongrois (`hu`), turc (`tr`), grec (`el`), roumain (`ro`), ukrainien (`uk`) et catalan (`ca`), en plus du français et de l’anglais. Couvre l’assistant d’ajout, les Options, les notifications, le service de test et les messages d’erreur.
- Script `scripts/check_translations.py` (et test `tests/test_translations.py`) : chaque fichier de traduction doit être du JSON valide, avoir exactement les mêmes clés que `en.json` et les mêmes placeholders `{...}`.
- 📋 **Carte Liste / Agenda** `custom:date-countdown-list-card` : tous les capteurs de l'intégration détectés automatiquement, sections par type (🎂 💍 🕯️ 🏆 ⭐ 🏖️) ou liste unique, badge J-N coloré, âge à venir, noces, catégorie d'âge, médaille, date en français, 🔔, filtres (types, horizon, max, masquer aujourd'hui / retraites passées), mode compact.
- ⏳ **Carte Compte à rebours** `custom:date-countdown-countdown-card` : un événement en grand (prochain automatique ou choisi), anneau de progression, sous-titre, confettis CSS le jour J (désactivables, respectent « réduire les animations »).
- 📅 **Carte Frise des mois** `custom:date-countdown-timeline-card` : les 12 (ou N) prochains mois en frise verticale ou en grille, puces colorées par type, légende.
- 🕯️ **Carte Mémoriaux** `custom:date-countdown-memorial-card` : ton sobre, « aurait eu N ans », « disparu(e) depuis N ans », date et âge au décès.
- Éditeur visuel natif en français, aperçu dans le sélecteur de cartes, thème clair/sombre, clic = fiche de l'entité, compatibles vue *sections*.
- Attributs de capteur `notifications_enabled` et `retirement_date` (retraites), utilisés par les cartes.
- Exemples `examples/lovelace/`, aperçu local `docs/apercu-cartes.html` et captures `docs/cartes/`.

### Corrigé
- `fr.json` : titres des étapes d’ajout et erreur `creation_failed` manquants.
- `strings.json` aligné sur `en.json` / `fr.json` (étapes et erreurs des Options qui manquaient).

### Remarque
- Les textes générés en Python (messages de notification, catégories d’âge, noces, noms des capteurs, listes de types) et les cartes Lovelace restent en français pour l’instant.

## 1.2.17 — 2026-11-20

### Ajouté
- 🔔 **Notifications natives le jour J** : dans les Options de chaque événement (*Configurer les notifications*), choix d’une ou plusieurs cibles `notify.*`, de l’heure d’envoi (09:00 par défaut, heure locale HA), d’un rappel J-N (0 = désactivé) et d’une notification persistante HA.
  - Messages en français adaptés au type (âge et catégorie d’âge, noces, âge qu’aurait eu la personne, retraite et médaille, promotion, événement spécial).
  - Anti-doublon persistant (`.storage/date_countdown.notifications`) et rattrapage si HA redémarre après l’heure prévue le jour J.
  - Un échec sur une cible n’empêche pas les autres ; nouvel essai 10 minutes plus tard si tout a échoué.
- Service `date_countdown.send_test_notification` (par `entry_id` ou `entity_id`).
- Tests automatisés (`tests/`, pytest-homeassistant-custom-component).

### Corrigé
- Options : le menu ne s’ouvrait plus sur les versions récentes de Home Assistant (`_config_entry_id` réservé par HA).
- Options : la modification d’un événement échouait (`KeyError` après le choix du type, erreur à l’enregistrement) ; les autres options de l’entrée sont désormais conservées.
- Traductions des étapes des Options (section `options`).
- README : 6 types d’événements (ajout de la retraite et des médailles du travail) ; l’Options flow permet de modifier un événement (et ses notifications), sans ajout ni suppression. L’ajout se fait via « Ajouter une entrée » (une entrée par événement), la suppression en supprimant l’entrée.
- Les occurrences d’une date au 29 février tombent le 28 février les années non bissextiles (usage courant en France), pour le prochain événement, le calendrier (50 ans) et la date de retraite estimée.

### Modifié
- CI : `actions/checkout` v4 → v7 dans le workflow du zip de release (Dependabot, #9).
- `manifest.json` et `const.py` (`VERSION`, cache de la carte) : version 1.2.17.

## 1.2.16 — 2026-10-31

### Modifié
- README : images en URLs raw (affichage correct dans HACS).
- `manifest.json` : version 1.2.16.

## 1.2.15 — 2026-10-31

### Modifié
- README : badges d’en-tête alignés (HACS, release, Hassfest, validation HACS, licence, téléchargements, version, Home Assistant), bouton Buy Me a Coffee, badges My Home Assistant (dépôt HACS et config flow).
- `manifest.json` : version 1.2.15.

## 1.2.14 — 2026-10-31

### Ajouté
- Traduction anglaise (`translations/en.json`).

### Corrigé
- Traductions : options d’action déplacées vers le sélecteur (conformité hassfest).

### Modifié
- `manifest.json` : version 1.2.14.

## 1.2.13 — 2026-10-31

### Ajouté
- Carte Lovelace native **« Informations » 🎂** (`custom:date-countdown-informations-card`), servie et enregistrée automatiquement par l'intégration (aucune ressource manuelle).
  - Affiche l'anniversaire du jour (« Aujourd'hui, c'est l'anniversaire de … ! ») ou « Aujourd'hui, pas d'anniversaire. »
  - Affiche le prochain anniversaire : nombre de jours, âge (« Océane aura 25 ans ») et catégorie d'âge (« et sera un(e) Super-Héros des To-Do Lists ! »).
  - Éditeur visuel en français (`getConfigForm`) : titre, choix des capteurs d'événements, options d'affichage ; détection automatique des anniversaires.
- Exemple YAML : `examples/lovelace/carte-informations.yaml`.

### Modifié
- `manifest.json` : dépendances `http` et `frontend`, version 1.2.13.
