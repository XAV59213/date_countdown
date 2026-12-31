# Souvenirs et Célébrations

🇫🇷 [Version française](README.md)

[![HACS Custom](https://img.shields.io/badge/HACS-Custom-orange.svg)](https://hacs.xyz) [![Release](https://img.shields.io/github/v/release/XAV59213/date_countdown?label=release)](https://github.com/XAV59213/date_countdown/releases/latest) [![Hassfest](https://img.shields.io/github/actions/workflow/status/XAV59213/date_countdown/hassfest.yml?branch=main&label=Hassfest&logo=github)](https://github.com/XAV59213/date_countdown/actions/workflows/hassfest.yml) [![HACS validation](https://img.shields.io/github/actions/workflow/status/XAV59213/date_countdown/hacs.yml?branch=main&label=HACS%20validation&logo=github)](https://github.com/XAV59213/date_countdown/actions/workflows/hacs.yml) [![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE) [![Downloads](https://img.shields.io/github/downloads/XAV59213/date_countdown/total.svg?label=Downloads)](https://github.com/XAV59213/date_countdown/releases) [![Version](https://img.shields.io/github/v/release/XAV59213/date_countdown?label=VERSION&color=blue)](https://github.com/XAV59213/date_countdown/releases/latest) [![Home Assistant](https://img.shields.io/badge/HOME%20ASSISTANT-%3E%3D2024.7.0-41BDF5.svg)](https://www.home-assistant.io) [![GitHub Stars](https://img.shields.io/github/stars/XAV59213/date_countdown?style=social)](https://github.com/XAV59213/date_countdown/stargazers)

[![Discuss on Forum Domotique](docs/badges/forum-domotique-badge-40.svg)](https://forumdomotique.com/forums/topic/4093-%F0%9F%8E%82-int%C3%A9gration-home-assistant-souvenirs-et-c%C3%A9l%C3%A9brations/) [![Discover my showcase](docs/badges/vitrine-badge-40.svg)](https://xav59213.github.io/)

📖 Full presentation in French on [the Souvenirs et Célébrations page of my showcase](https://xav59213.github.io/sujets/4093-integration-home-assistant-souvenirs-et-celebrations/messages.html) · [all my integrations](https://xav59213.github.io/mes-integrations/)

[![Buy Me A Coffee](https://img.buymeacoffee.com/button-api/?text=xav59213&emoji=&slug=xav59213&button_colour=5F7FFF&font_colour=ffffff&font_family=Cookie&outline_colour=000000&coffee_colour=FFDD00)](https://www.buymeacoffee.com/xav59213)

## Via HACS (recommended)

[![Open your Home Assistant instance and open a repository inside the Home Assistant Community Store.](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=XAV59213&repository=date_countdown&category=integration)

[![Open your Home Assistant instance and start setting up a new integration.](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=date_countdown)


<p align="center">
  <img src="https://raw.githubusercontent.com/XAV59213/date_countdown/main/brand/logo.png" alt="Souvenirs et Célébrations" width="640">
</p>

**Souvenirs et Célébrations** (`date_countdown`) is a custom integration for [Home Assistant](https://www.home-assistant.io) that lets you track the days remaining before personal events: birthdays, wedding anniversaries, promotions, memorials, retirements or special events.

Fully configurable through the graphical interface, no YAML required. Sensors are automatically created for your Lovelace dashboards, automations, notifications or alerts.

<p align="center">
  <img src="https://raw.githubusercontent.com/XAV59213/date_countdown/main/brand/icon.png" alt="Icon" width="128">
</p>

<a href="https://www.buymeacoffee.com/xav59213"> <img src="https://img.buymeacoffee.com/button-api/?text=xav59213&emoji=&slug=xav59213&button_colour=5F7FFF&font_colour=ffffff&font_family=Cookie&outline_colour=000000&coffee_colour=FFDD00" />

---

## ✨ Features

- ✅ Graphical interface to add, edit or delete events
- 📅 Event types:
  - 🎂 Birthday
  - 💍 Wedding anniversary (with traditional anniversary names)
  - 🕯️ Memorial (age the person would have reached, years since death)
  - 🏆 Promotion
  - 🌟 Special event
  - 🏖️ Retirement (estimated date, work medals)
- ⚙️ Automatic sensors:
  - State = number of days remaining
  - Attributes: type, date, first name, years, wedding anniversary name, etc.
- 🎨 Dynamic icons depending on the type
- 🌍 Configuration interface translated into 22 languages (see [Languages](#-languages))
- 🔔 Ready for Lovelace, automations, TTS, notifications
- 📆 Optional calendar sync: the next occurrence of an event can be added to Google Calendar (or a Local Calendar, CalDAV…)

---

## 🧱 Requirements

- Home Assistant `>= 2024.7.0` — actual minimum version required by the code:
  - 2024.7: asynchronous registration of the cards' path (`StaticPathConfig` / `async_register_static_paths`) — **blocking** below this version;
  - 2024.6: `notify.send_message` with a title (notification entities); 2024.5: `notify` entities;
  - 2024.3: translated device names (device `translation_key`);
  - optional, **2026.2**: “Add event” button label (`config.initiate_flow`) — before that, Home Assistant displays its default label (“Add service”).
- Tested in CI with the current version of Home Assistant (tests under 2026.10).
- [HACS](https://hacs.xyz) installed

---

## ⚙️ Installation via HACS

1. Open **HACS > Integrations**
2. Click **⋮ > Custom repositories**
3. Add this repository:
   ```
   https://github.com/XAV59213/date_countdown
   ```
   Type: **Integration**
4. Install **Souvenirs et Célébrations**
5. Restart Home Assistant
6. Go to **Settings > Devices & services > Add integration**
7. Search for **Souvenirs et Célébrations** or **Date Countdown**

---

## 🔧 Configuration

### ➕ Add an event

- In **Settings > Devices & services**, click **Add integration**, then search for **Souvenirs et Célébrations**. Each event corresponds to a separate entry.
- Type: select one of the 6 available types
- Name (required), First name (optional)
- Date: `DD/MM/YYYY`
- For memorials: date of death (optional)
- For retirement: work start date, career type, “Arduous work” option

### 🔁 Edit an event

- In the integration entry: `⋮ > Options`
- The Options flow lets you **edit** the event of this entry and **configure its notifications** (see [🔔 Notifications](#-notifications)); events cannot be added or deleted here.

### 🗑️ Delete an event

- Delete the corresponding entry in **Settings > Devices & services**.

### 📅 29 February

Events dated 29 February are observed on **28 February** in non-leap years (common practice in France). In leap years, the date remains 29 February. The original date entered is not changed.

---

### 🚻 Gender

For birthdays, memorials, retirements and promotions, a **Gender** field (*Not specified* by default, *Man*, *Woman*) adapts the texts: “Disparue depuis 5 ans” (“passed away 5 years ago”, feminine form), “retraitée” (“retired”, feminine form), “and will become a Superheroine of To-Do Lists”. Existing entries are automatically migrated to *Not specified* (neutral texts such as “Disparu(e)”, as before). The `gender` attribute is exposed on every sensor.

With *Woman*, **all** age categories have their feminine form in every supported language (“Reine des Toboggans”, “Queen of the Slides”, “Königin der Rutschen”, “Reina de los Toboganes”, “Regina degli Scivoli”…). Gender-neutral titles remain the same (Ninja, Jedi, Guru, Ace, Rockstar, Sage, Legend…); in English, *Master* and *Champion* remain unchanged. With *Not specified* or *Man*, the usual masculine form is used.

---

## 🐞 Generated sensors

Format:
```
sensor.<type>_<name>_<date>
```

Example:

```yaml
sensor.memorial_jean_01011950:
  state: 15
  attributes:
    friendly_name: "Jean - Memorial"
    first_name: "Jean"
    event_type: "memorial"
    event_date: "01/01/1950"
    years: 76
    death_date: "15/06/2000"
    age_if_alive: 75
    years_since_death: 25
    days_to_death_anniversary: 211   # days before the anniversary of the death
    gender: "male"                   # unspecified / male / female
    notifications_enabled: false
```

> The main sensor has the name of its device (“Jean Dupont - Memorial”, translated according to the type). **Existing** sensors keep their `entity_id`; a sensor **created** after the update gets an `entity_id` based on this name in the Home Assistant language (e.g. `sensor.anais_descamps_anniversaire` in French).

### 📟 One device per event

Each event has its own **device**: name = the event (“Anais Descamps - Birthday”, translated according to the type in all 22 languages), manufacturer `XAV59213`, model = translated event type (“Birthday”), version = integration version, type *service*. The main sensor, the calendar and the entities below are attached to it.

When updating, the entry's former single “Date Countdown” device is **reused** by the first event (same device: area, labels and custom name are kept); the other events in the entry get their own device. The name, model and version are updated at startup **without overwriting a custom name**. Devices of deleted events are removed.

> ℹ️ Before this version, only the **calendar** was attached to the device: the device page therefore showed only one entity with a calendar icon, in the “Off” state. This is the normal state of a `calendar` entity (`off`) when no event is in progress; it switches to “On” (`on`) on the day of the event. The main sensor had no device.

### ➕ Entities per event

In addition to the main sensor (unchanged: state = days remaining, same attributes) and the calendar, each event has separate entities, recalculated at startup and every night at midnight:

| Entity (`translation_key`) | Birthday | Wedding | Memorial | Promotion / Event | Retirement | Details |
|---|:-:|:-:|:-:|:-:|:-:|---|
| Days remaining (`days_remaining`) | ✅ | ✅ | ✅ | ✅ | ✅ | duration in days (`d`), `measurement` |
| Next date (`next_date`) | ✅ | ✅ | ✅ | ✅ | | `device_class: date` |
| Age (`age`) | ✅ | | | | | current age, in years ⁴ |
| Age at next birthday (`next_age`) | ✅ | | | | | years ⁴ |
| Age category (`age_category`) | ✅ | | | | | translated text, matching the gender |
| Years elapsed (`years_elapsed`) | | ✅ | | ✅ | | years ⁴ |
| Wedding anniversary name (`wedding`) | | ✅ | | | | name of the next wedding anniversary |
| Age if alive (`age_if_alive`) | | | ✅ | | | years ⁴ |
| Years since passing (`years_since_death`) | | | ✅¹ | | | years ⁴ |
| Days to death anniversary (`death_anniversary_days`) | | | ✅¹ | | | duration in days |
| Retirement date (`retirement_date`) | | | | | ✅ | `device_class: date` |
| Years worked (`years_worked`) | | | | | ✅ | years ⁴ |
| Work medal (`work_medal`) | | | | | ✅ | `enum`: `none`, `silver`, `vermeil`, `gold`, `grand_gold` (translated) |
| Date of birth (`birth_date`) | ✅ | | ✅ | | | `device_class: date` |
| Wedding date (`wedding_date`) | | ✅ | | | | `device_class: date` |
| Promotion date (`promotion_date`) / Event date (`event_date`) | | | | ✅ | | `device_class: date` (depending on the type) |
| Career start date (`start_date`) | | | | | ✅ | `device_class: date` |
| Date of death (`death_date`) | | | ✅¹ | | | `device_class: date` |
| Today (big day) (`today`, *binary_sensor*) | ✅ | ✅ | ✅² | ✅ | ✅³ | `occasion` attribute |

¹ only if a date of death is set · ² also on the anniversary of the death (`occasion: death_anniversary`) · ³ on the retirement day · ⁴ unit in the Home Assistant language (“ans”, “years”, “Jahre”… 22 languages)

> **Unit for years.** Home Assistant always applies the **English** translation of units declared in translation files (`unit_of_measurement`: intentional, so that statistics do not depend on the language) — hence “years” in 1.2.21–1.2.22. The integration therefore sets the unit itself according to the HA language. Statistics already recorded in “years” are **renamed** at startup (the values are identical, only the label changes): no “unit changed” repair, no loss of history. If you change the HA language, the unit follows at the next restart, in the same way.

Stable `unique_id`: `<unique_id of the main sensor>_<key>` (e.g. `birthday_descamps_15062001_days_remaining`). Example `entity_id` in French: `sensor.anais_descamps_anniversaire_jours_restants`, `binary_sensor.anais_descamps_anniversaire_aujourd_hui_jour_j`.

> Lovelace cards: automatic detection only picks up the main sensors (`event_type` attribute). If you specify a secondary entity (`sensor.…_jours_restants`, `binary_sensor.…_aujourd_hui_jour_j`, a date…), the card uses the main sensor of the **same device**; several entities of the same event display it only once. The editors only offer the main sensors (of the right type for the Information and Memorials cards).

---

## 🎂 Lovelace card

The integration provides its own **“Information”** card, loaded automatically (no resource to add, nothing to copy into `www`).

**Adding via the interface**: Dashboard → ✏️ Edit → **Add card** → search for **“Memories and Celebrations — Information”** (the English name displayed for this Souvenirs et Célébrations card). The editor lets you set the title, choose the event sensors (empty = all detected birthdays) and set the display options.

![Information card](https://raw.githubusercontent.com/XAV59213/date_countdown/main/docs/cartes/informations.png)

Example output:

> **Information** 🎂
> No birthday today.
> The next birthday is in 54 days
> Océane will turn 25
> and will become a Superhero of To-Do Lists!

**YAML**:

```yaml
type: custom:date-countdown-informations-card
title: Information
entities:            # optional
  - sensor.anniversaire_oceane
show_icon: true
show_category: true
show_upcoming: true
```

> If the card does not appear after an update, clear the browser cache. As a last resort, manually add the `/date_countdown/date-countdown-card.js` resource (JavaScript module).

## 🎨 Lovelace cards

In addition to the **Information** card, the integration provides **4 native cards** in the same module (`/date_countdown/date-countdown-card.js`, loaded automatically). You can find them in **Add card** by searching for **“Memories and Celebrations”** (Souvenirs et Célébrations in French), with a live preview and a visual editor in English. They follow the Home Assistant theme (light / dark), automatically detect the integration's sensors, and clicking an event opens its details (*more-info*). No external dependencies.

| Card | Type | Purpose |
|---|---|---|
| List / Agenda | `custom:date-countdown-list-card` | All events, grouped by type or in a single list |
| Countdown | `custom:date-countdown-countdown-card` | One event displayed in large size, progress ring, confetti on the day |
| Month timeline | `custom:date-countdown-timeline-card` | The next N months and their events |
| Memorials | `custom:date-countdown-memorial-card` | Understated card in memory of loved ones who have passed away |

**Overview of all cards** (light theme, then dark):

![Overview of all cards](https://raw.githubusercontent.com/XAV59213/date_countdown/main/docs/cartes/apercu-global.png)

<details><summary>Dark theme</summary>

![Overview of all cards, dark theme](https://raw.githubusercontent.com/XAV59213/date_countdown/main/docs/cartes/apercu-global-sombre.png)

</details>

<details><summary>In English (Home Assistant in English)</summary>

![All cards, English](https://raw.githubusercontent.com/XAV59213/date_countdown/main/docs/cartes/apercu-global-en.png)

</details>

The cards are displayed in the language of the Home Assistant profile (fr, en, de, es, it; otherwise English) and adapt the texts to the gender of the event.

Badges: **Today!** (pink), **Tomorrow / D-1 to D-6** (orange), **D-7 to D-29** (blue), beyond that grey. 🔔 = native notifications enabled for the event.

### 📋 List / Agenda

| | |
|---|---|
| ![List](https://raw.githubusercontent.com/XAV59213/date_countdown/main/docs/cartes/liste.png) | ![List on the day of the event](https://raw.githubusercontent.com/XAV59213/date_countdown/main/docs/cartes/liste-jour-j.png) |
| ![Compact list](https://raw.githubusercontent.com/XAV59213/date_countdown/main/docs/cartes/liste-compacte.png) | ![Compact list, dark theme](https://raw.githubusercontent.com/XAV59213/date_countdown/main/docs/cartes/liste-compacte-sombre.png) |

Sections 🎂 Birthdays, 💍 Weddings, 🕯️ Memorials, 🏆 Promotions, ⭐ Events, 🏖️ Retirements, sorted by proximity. Each row displays the date (“Wednesday 13 January”), the upcoming age, the age category, the wedding anniversary name, the age the person would have reached, the work medal…

| Option | Default | Description |
|---|---|---|
| `title` | `Memories and Celebrations` | Title (empty = no header); `Souvenirs et Célébrations` in French |
| `entities` | *(auto)* | Manual selection of sensors; empty = all sensors of the integration |
| `types` | *(all)* | `birthday`, `anniversary`, `memorial`, `promotion`, `special_event`, `retirement` |
| `group_by_type` | `true` | Sections by type, otherwise a single sorted list |
| `max_items` | `0` | Maximum number of events (0 = unlimited) |
| `horizon_days` | `0` | Only displays the next N days (0 = no limit) |
| `hide_today` | `false` | Hides today's events |
| `hide_past` | `false` | Hides past retirements |
| `compact` | `false` | Compact rows |
| `show_date` / `show_details` | `true` | Date / details (age, wedding anniversary, category…) |
| `show_icon` | `true` | Emoji in the title |

```yaml
type: custom:date-countdown-list-card
title: Souvenirs et Célébrations
group_by_type: true
max_items: 10
horizon_days: 120
```

### ⏳ Countdown

| | |
|---|---|
| ![Countdown](https://raw.githubusercontent.com/XAV59213/date_countdown/main/docs/cartes/compte-a-rebours.png) | ![The big day with confetti](https://raw.githubusercontent.com/XAV59213/date_countdown/main/docs/cartes/compte-a-rebours-jour-j.png) |
| ![Automatic selection (weddings)](https://raw.githubusercontent.com/XAV59213/date_countdown/main/docs/cartes/compte-a-rebours-auto.png) | ![Dark theme](https://raw.githubusercontent.com/XAV59213/date_countdown/main/docs/cartes/compte-a-rebours-sombre.png) |

The next event (or the selected one) displayed in large size: number of days, progress ring over the year (over the career for a retirement), subtitle “Océane will turn 25 · Superhero of To-Do Lists”. On the day: 🎉, festive background and lightweight CSS confetti (never for a memorial; disabled if the system requests reduced motion).

| Option | Default | Description |
|---|---|---|
| `entity` | *(auto)* | Sensor to display; empty = the next event |
| `title` | *(depending on the type)* | “Next birthday”, “Next retirement”… |
| `types` | *(all)* | Types taken into account for automatic selection |
| `show_ring` | `true` | Progress ring |
| `show_date` / `show_details` | `true` | Date / category, wedding anniversary, medal… |
| `celebrate` | `true` | Festive animation on the day |

```yaml
type: custom:date-countdown-countdown-card
entity: sensor.oceane_dupont_anniversaire
celebrate: true
```

### 📅 Month timeline

| | |
|---|---|
| ![Vertical timeline](https://raw.githubusercontent.com/XAV59213/date_countdown/main/docs/cartes/frise.png) | ![Timeline grid](https://raw.githubusercontent.com/XAV59213/date_countdown/main/docs/cartes/frise-grille.png) |

The next 12 (or N) months, as a vertical timeline or a grid; chips coloured by type, badge for events in less than 30 days, legend.

| Option | Default | Description |
|---|---|---|
| `title` | `Celebrations timeline` | Title |
| `months` | `12` | Number of months (1 to 12) |
| `layout` | `frise` | `frise` (vertical) or `grid` (month grid) |
| `show_empty_months` | `true` | Displays months without events |
| `show_details` | `true` | Age / detail next to the name |
| `entities` / `types` | *(auto / all)* | Same as the List card |

```yaml
type: custom:date-countdown-timeline-card
months: 6
layout: grid
show_empty_months: false
```

### 🕯️ Memorials

| | |
|---|---|
| ![Memorials](https://raw.githubusercontent.com/XAV59213/date_countdown/main/docs/cartes/memoriaux.png) | ![Memorials, dark theme](https://raw.githubusercontent.com/XAV59213/date_countdown/main/docs/cartes/memoriaux-sombre.png) |

Understated tone, candle with a gentle flame: “would have turned 92 on 17 December”, “passed away 8 years ago · † 3 May 2018 · aged 83”.

| Option | Default | Description |
|---|---|---|
| `title` | `In memory` | Title |
| `entities` | *(auto)* | Memorial sensors; empty = all |
| `sort` | `date` | `date` (nearest) or `name` |
| `max_items` | `0` | Maximum number (0 = unlimited) |
| `show_death_date` / `show_age_at_death` | `true` | Date of death and age at death |
| `show_countdown` | `true` | “in N days” badge |
| `flicker` | `true` | Animated flame (disabled with “reduce motion”) |

```yaml
type: custom:date-countdown-memorial-card
title: In memory
sort: date
```

More examples (including a complete *sections* view) are available in [`examples/lovelace/`](examples/lovelace/). A local preview with sample data is available in [`docs/apercu-cartes.html`](docs/apercu-cartes.html) (`python3 -m http.server` in the root of the repository, then `/docs/apercu-cartes.html`, `?theme=dark`, `?jourj=1`).

> Attributes added to the sensors for the cards: `notifications_enabled` (🔔) on all sensors, `retirement_date` (DD/MM/YYYY) on retirements.

## 🖼️ Lovelace example (upcoming memorials)

```yaml
type: markdown
content: |
  ## 🕯️ Upcoming memorials
  {% set ns = namespace(events=[]) %}
  {% for entity in states.sensor if entity.entity_id.endswith('memorial') %}
    {% if (entity.state | int(0)) > 0 %}
      {% set ns.events = ns.events + [entity] %}
    {% endif %}
  {% endfor %}
  {% for e in ns.events | sort(attribute='state') | slice(2) %}
  - **{{ state_attr(e.entity_id, 'friendly_name') }}**: {{ e.state }} days
    - Age at next birthday: {{ state_attr(e.entity_id, 'years') }} years
    - Age if alive: {{ state_attr(e.entity_id, 'age_if_alive') }}
    {% if state_attr(e.entity_id, 'death_date') %}
    - Death: {{ state_attr(e.entity_id, 'death_date') }} ({{ state_attr(e.entity_id, 'years_since_death') }} years)
    {% endif %}
  {% endfor %}
```

---

## 🔔 Notifications

Each event can send **a native notification on the day**, without writing any automation.

**Setup:** *Settings → Devices & services → Souvenirs et Célébrations → (your event) → Configure → Configure notifications 🔔*

| Option | Key | Default | Description |
|---|---|---|---|
| Enable notifications | `enabled` | disabled | Enables sending for this entry |
| Notification targets | `targets` | — | One or more classic `notify.*` services (e.g. `notify.mobile_app_my_phone`); the list is built from the available notify services, manual entry is possible |
| Notification entities | `entities` | — | Modern `notify.*` entities (e.g. `notify.my_phone`), sent via `notify.send_message`; can be combined with the services above |
| Sending time | `time` | `09:00` | Home Assistant local time |
| Reminder D-N | `reminder_days` | `0` | Reminder N days before (e.g. `7`); `0` = disabled |
| Death anniversary reminder | `death_anniversary` | disabled | Memorials: separate notification on the anniversary of the death (and D-N reminder if set) |
| Persistent notification | `persistent` | disabled | Also displays the message in Home Assistant notifications |

The options are saved in the entry's options, under the `notifications` key.

**Message examples:**

| Type | On the day |
|---|---|
| 🎂 Birthday | “🎂 Today, Océane turns 25! Superhero of To-Do Lists” |
| 💍 Wedding | “💍 Today, Paul and Marie celebrate 25 years of marriage: Silver anniversary!” |
| 🕯️ Memorial | “🕯️ Today, Jean would have turned 80. Passed away 5 years ago. Thinking of them.” |
| 🏆 Promotion | “🏆 Today, Luc Dupont celebrates 5 years since the promotion!” |
| ⭐ Special event | “⭐ Today: Meeting (10 years)!” |
| 🏖️ Retirement | “🏖️ Today, Alain retires after 45 years of work! Work medal: …” |

Reminder D-N: “⏳ In 7 days: Océane’s birthday (25 years)” (“Tomorrow: …” for D-1).

Death anniversary (`death_anniversary` option): “🕯️ 6 years ago today, Jeanne passed away. Thinking of them.” and, with a D-N reminder, “⏳ In 7 days: anniversary of Jeanne’s passing (6 years)”. Separate duplicate prevention from the day of the event.

> 📅 Independently of this option, a memorial's **calendar** always displays the anniversary of the death, with understated text: “Jeanne Martin - Memorial (Anniversary of passing: 6 years)”. The option only controls the notification (just as the calendar displays birthdays even when notifications are not enabled).

Messages follow the **Home Assistant language** (French, English, German, Spanish, Italian; English for other languages) and the **gender** chosen for the event (“Thinking of him.” / “Thinking of her.” / “Thinking of them.”).

**How it works:**
- the day of the event is the day the sensor is `0` (same calculation as the sensor); for retirement, only the retirement day;
- **duplicate prevention**: each sent notification is recorded (`.storage/date_countdown.notifications`), nothing is resent after a restart;
- **catch-up**: if Home Assistant restarts after the scheduled time on the day of the event, the notification is sent once at startup;
- if one target fails, the others still receive the message (warning in the logs); if everything fails, another attempt is made 10 minutes later.

**Testing:** *Developer tools → Actions →* `date_countdown.send_test_notification`

```yaml
action: date_countdown.send_test_notification
data:
  entity_id: sensor.oceane_dupont_anniversaire   # or entry_id: <entry id>
```

The test immediately sends a message (prefixed with “🧪 Test – ”) to the configured targets, even if notifications are disabled; with no target, it creates a persistent notification.

> Classic `notify.*` services (`notify.mobile_app_…`, `notify.notify`, `notify.persistent_notification`…) **and** modern notification entities (`notify.send_message` with `entity_id`) are supported. An old target entered in `targets` that no longer exists as a service but exists as a `notify.*` entity is automatically sent via `notify.send_message`.

---

## 📆 Calendar sync (Google…)

For each event, you can choose **a target calendar**: Google Calendar, Local Calendar, CalDAV… any Home Assistant calendar that accepts new events. The integration then adds **the next occurrence** to it as an all-day event.

**Setup:**
- when creating an event: *Add integration → Souvenirs et Célébrations*, at the bottom of the details form;
- later: *⋮ > Options → Edit an event*.

| Option | Key | Default | Description |
|---|---|---|---|
| Target calendar | `sync_calendar` | — | Calendar to add the event to (e.g. `calendar.family`). Empty = no sync |
| Days in advance | `sync_days_before` | `0` | `0` = add the next occurrence right away; `N` = add it only from N days before |

**How it works:**
- the event is created with the `calendar.create_event` action; the title is the same as in the integration's calendar (name, type, age or years, wedding anniversary name…), and the description says "Added by Souvenirs et Célébrations" (in the Home Assistant language);
- for a memorial with a date of death, the next anniversary of the death is also added;
- for a retirement, the retirement date is added if it has not passed;
- **no duplicates**: each added occurrence is remembered (`.storage/date_countdown.calendar_sync`). The next one is added only after the day has passed, during the daily check (00:05) or at startup;
- if the calendar is not found or is unavailable, or if adding the event fails, a warning is written to the logs and the integration retries later without blocking anything else;
- events that have already been added are neither deleted nor modified if you change or remove the target calendar.

---

## 🔔 Automation example

```yaml
automation:
  - alias: "Memorial reminder 7 days before"
    trigger:
      platform: numeric_state
      entity_id: sensor.memorial_jean_01011950
      value: 7
    action:
      service: notify.notify
      data:
        message: >
          📅 In 7 days: anniversary of {{ state_attr('sensor.memorial_jean_01011950', 'friendly_name') }}.
          Age if alive: {{ state_attr('sensor.memorial_jean_01011950', 'age_if_alive') }} years.
```

---

## 🛠️ Troubleshooting

### Sensors do not appear?
- Check that the dates are in `DD/MM/YYYY` format
- Restart Home Assistant after adding or deleting events

### Problem with memorials?
- `death_date`: `DD/MM/YYYY` format
- Check the attributes in **Developer Tools > States**

### Download diagnostics

Settings → Devices & services → Souvenirs et Célébrations → ⋮ → **Download diagnostics** (for the entry, or from a device page for a single event). The file contains the version, the language, the options, the events (types, dates, gender), the devices, the states and attributes of the entities and the notification duplicate-prevention records.

Redacted: **names and first names** (replaced by `event_1`, `event_2`… everywhere: options, `entity_id`, `unique_id`, device names, `friendly_name`), the entry title, custom names and **notification targets** (`targets`, `entities`). **Dates** remain visible (essential for checking a day or age calculation): review the file before publishing it.

### Enable debug logs

```yaml
logger:
  default: info
  logs:
    custom_components.date_countdown: debug
```

---

## 🌍 Languages

The configuration interface (add wizard, Options, notifications, test service, error messages) is translated into **22 languages**:

🇫🇷 French (`fr`) · 🇬🇧 English (`en`) · 🇩🇪 German (`de`) · 🇪🇸 Spanish (`es`) · 🇮🇹 Italian (`it`) · 🇵🇹 Portuguese (`pt`) · 🇧🇷 Brazilian Portuguese (`pt-BR`) · 🇳🇱 Dutch (`nl`) · 🇵🇱 Polish (`pl`) · 🇷🇺 Russian (`ru`) · 🇸🇪 Swedish (`sv`) · 🇳🇴 Norwegian Bokmål (`nb`) · 🇩🇰 Danish (`da`) · 🇫🇮 Finnish (`fi`) · 🇨🇿 Czech (`cs`) · 🇸🇰 Slovak (`sk`) · 🇭🇺 Hungarian (`hu`) · 🇹🇷 Turkish (`tr`) · 🇬🇷 Greek (`el`) · 🇷🇴 Romanian (`ro`) · 🇺🇦 Ukrainian (`uk`) · Catalan (`ca`)

Home Assistant automatically chooses your profile language.

**Generated texts** also follow the Home Assistant language (`hass.config.language`):

| Element | Languages |
|---|---|
| Sensor names (`Océane Dupont - Birthday`…), “Event type”, “Career type”, “Gender (for text agreement)” lists | all 22 languages |
| Event type labels, work medals (`work_medal` attribute, calendar), notification title | all 22 languages (same texts as the interface) |
| Notification messages, calendar summaries | fr, en, de, es, it (otherwise English) |
| Humorous age categories (matching the gender), wedding anniversary names | fr, en, de, es, it (otherwise English) |
| Lovelace cards (texts and editors) | fr, en, de, es, it depending on the profile language (otherwise English) |

> Wedding anniversary names follow the integration's French list (Cotton, Leather, Wheat…) translated material by material: “Silberhochzeit”, “Bodas de Plata”, “Nozze d’Oro”… They may differ from local traditions.

> The `age_category`, `wedding_type` and `work_medal` attributes are therefore translated: an automation that compares their value in one language must take this into account. For a language-independent automation, use the **stable keys** instead:
>
> | Translated attribute | Stable key to compare |
> |---|---|
> | `age_category` | `years` (the age: one category per age, 0 to 120 years) |
> | `wedding_type` | `wedding_key` (`cotton`, `leather`… `silver` at 25 years, `gold` at 50 years, `diamond` at 60 years) |
> | `work_medal` | `work_medal_key` (`silver`, `vermeil`, `gold`, `grand_gold`), or the state of the `…_work_medal` sensor |
>
> Example (replace the entity_id with that of your sensor): `{{ state_attr('sensor.paul_et_marie_anniversaire_de_mariage', 'wedding_key') == 'silver' }}`.

In the code, `const.py` now contains only these stable keys; the labels are in `translations/*.json` (types, medals, title) and `i18n_data.py` (age categories and wedding anniversary names in fr/en/de/es/it).

To check the translation files (valid JSON, same keys and same `{...}` placeholders as `en.json`):

```bash
python3 scripts/check_translations.py
```

---

## 📁 Technical structure

| File                                   | Purpose                                          |
|----------------------------------------|--------------------------------------------------|
| `__init__.py`                          | Component initialization                        |
| `config_flow.py`                       | UI configuration flow                           |
| `sensor.py`                            | Creation and update of sensors                  |
| `calendar.py`                          | Calendar of occurrences (50 years)              |
| `calendar_sync.py`                     | Calendar sync (Google Calendar, Local Calendar…) |
| `binary_sensor.py`                     | “Today (big day)” entity                        |
| `entity.py`                            | One device per event                            |
| `diagnostics.py`                       | Diagnostics (personal data redacted)            |
| `date_utils.py`                        | Anniversary dates, including 29 February        |
| `const.py`                             | Types, formats, labels, wedding anniversaries   |
| `i18n.py`, `i18n_data.py`              | Multilingual generated texts (fr, en, de, es, it) |
| `notifications.py`                     | Native notifications                            |
| `translations/*.json`                  | Interface translations (22 languages)           |
| `manifest.json`                        | HACS metadata                                   |
| `brand/icon.png`                       | HACS icon (512×512)                             |
| `brand/logo.png`                       | Logo                                            |

---

## 👨‍💻 Credits

- Author: [@XAV59213](https://github.com/XAV59213)
- License: [MIT](https://github.com/XAV59213/date_countdown/blob/main/LICENSE)
- Repository: [https://github.com/XAV59213/date_countdown](https://github.com/XAV59213/date_countdown)

---

## 📢 Support

💬 For any question, bug or suggestion:
➡️ [Create an issue on GitHub](https://github.com/XAV59213/date_countdown/issues)
