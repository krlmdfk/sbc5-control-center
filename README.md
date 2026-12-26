<p align="center">
  <a href="https://github.com/krlmdfk/sbc5-control-center">
    <img src="branding/logo-512.png" alt="SBC5 Control Center" width="180">
  </a>
</p>

<h1 align="center">SBC5 Control Center</h1>

<p align="center">
  Control Raspberry Pi 5 cooling and monitor CPU temperature, fan speed and power in Home Assistant OS.<br>
  Steruj chłodzeniem Raspberry Pi 5 i sprawdzaj temperaturę CPU, obroty wentylatora oraz pobór mocy w Home Assistant OS.
</p>

<p align="center">
  <a href="https://github.com/krlmdfk/sbc5-control-center/actions/workflows/validate.yml"><img src="https://github.com/krlmdfk/sbc5-control-center/actions/workflows/validate.yml/badge.svg" alt="Validate build"></a>
  <a href="https://github.com/krlmdfk/sbc5-control-center/releases"><img src="https://img.shields.io/github/v/release/krlmdfk/sbc5-control-center?display_name=tag" alt="Release"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-Apache--2.0-blue.svg" alt="License"></a>
</p>

<p align="center">
  <a href="https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2Fkrlmdfk%2Fsbc5-control-center">
    <img src="https://my.home-assistant.io/badges/supervisor_add_addon_repository.svg" alt="Add SBC5 Control Center App repository to Home Assistant">
  </a>
</p>

<p align="center">
  <strong><!-- channel -->Field-test<!-- /channel --> · v3.3.15 · Card UI 3.3.15 · aarch64 · HA OS ≥ 18.3 · Core ≥ 2026.10.1 · Apache-2.0</strong>
</p>

<p align="center">
  <a href="https://krlmdfk.github.io/sbc5-control-center/"><strong>Project Website</strong></a> ·
  <a href="https://github.com/krlmdfk/sbc5-control-center"><strong>Main App</strong></a> ·
  <a href="https://github.com/krlmdfk/sbc5-control-center-integration"><strong>HACS Integration</strong></a> ·
  <a href="docs/FIRST_INSTALL.md"><strong>🚀 First Installation / Pierwsza instalacja</strong></a> ·
  <a href="RELEASE_NOTES.md"><strong>Release notes / Wydania</strong></a> ·
  <a href="DOCUMENTATION.md"><strong>Documentation</strong></a> ·
  <a href="docs/QUICK_SETUP.md"><strong>Quick Setup</strong></a> ·
  <a href="https://github.com/krlmdfk/sbc5-control-center/issues"><strong>Issues</strong></a>
</p>

---

**English** · [Polski](#polski)

## English

[Release notes](RELEASE_NOTES.md) cover the App and its HACS integration. See the [latest stable release](https://github.com/krlmdfk/sbc5-control-center/releases/latest). Before installing a field test, keep a backup off the Raspberry Pi.


> **Installation and host access** · [International installation / Instalacja](docs/GLOBAL_INSTALL.md) · [Release gates / Warunki wydania](docs/RELEASE_STANDARD.md) · [Security audit / Audyt uprawnień](docs/SECURITY_PRIVILEGE_AUDIT_3_2_0.md). The App is distributed through a public community repository, not the official Home Assistant Apps catalog. Full host access and disabling Protection Mode are currently required; review the security warning before installation.

The App adjusts the Active Cooler to your target temperature. Choose a CPU or GPU profile and check the cooling log to see how fan speed and power change under load.

The [HACS integration](https://github.com/krlmdfk/sbc5-control-center-integration) turns these readings into Home Assistant entities for dashboards and automations. Install and start the App first, then install the same version of the integration.

### Cooling diagnostics

The log shows fan speed (RPM), the control signal (PWM) and power together. The 30-minute report shows how long Adaptive Trim reached its limit. If AI Cooling skips a sample, check whether the current temperature, the average or both prevented learning.

[Changes and upgrade steps for 3.3.15](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.3.15)

### Automatic updates

Check **Settings → Apps → SBC5 Control Center → Info**. The store can offer field tests. Turn off **Auto update** to review each release before installing it. Supervisor checks the repository independently of HAOS upgrades. Update the matching HACS integration separately. [Local ZIP installations and recovery](docs/APP_UPDATE.md).

### Project repositories

| Repository | Purpose |
|---|---|
| **[sbc5-control-center](https://github.com/krlmdfk/sbc5-control-center)** | Complete project: App/runtime, native integration source, cards, package, documentation, branding and release tooling. |
| **[sbc5-control-center-integration](https://github.com/krlmdfk/sbc5-control-center-integration)** | HACS-managed Home Assistant integration distributed separately for correct HACS ownership. |

### Highlights

| Area | Capabilities |
|---|---|
| **Cooling** | Active Cooler, `custom1`, Automatic / Hybrid / Manual, PWM→RPM calibration |
| **Adaptive PWM** | `custom1(T)` base, bounded trim, deadband, anti-windup, Sign Guard, slew limiter |
| **AI Cooling + Thermal Predictor** | local Learning/Assist, workload buckets, qualified samples, +30/+60/+120 s forecasts, Predictor quality/MAE, Shadow Assist |
| **CPU / OC** | Factory → Experimental + Advanced profiles, Boot Verification, CPU0–CPU3 telemetry |
| **GPU / V3D / ISP** | Factory / Eco / Balanced / Performance / Experimental / Advanced profiles |
| **System** | power, PMIC, memory, storage, throttling, network, firmware and bootloader diagnostics |
| **`config.txt`** | managed blocks, backup, validation, rollback, semantic change detection |
| **Updates** | local ZIP, manifest, SHA-256 verification, Health Check, Restart Manager |

### Popular use cases

- Raspberry Pi 5 fan control in Home Assistant
- Raspberry Pi 5 Active Cooler control and RPM monitoring
- Raspberry Pi 5 CPU temperature and per-core frequency monitoring
- Raspberry Pi 5 GPU/V3D/ISP monitoring and profiles
- adaptive PWM cooling and custom fan curves
- local AI-assisted and workload-aware cooling
- Raspberry Pi 5 overclocking and performance profiles
- hardware, PMIC, power, storage and throttling diagnostics
- Home Assistant Lovelace Raspberry Pi monitoring dashboard
- managed Raspberry Pi `config.txt` backup, validation and rollback

### Mobile-first Lovelace

The main card is optimized for phones. Detailed sections stay collapsed until requested:

- **SBC5 Control Center** expands update controls;
- **AI Cooling** expands learning, prediction and grid diagnostics;
- **CPU Clock** expands CPU0–CPU3 frequency and load;
- CPU and GPU profiles have independent expandable controls.

Performance layout: **CPU/PWM temperature chart → CPU / Overclocking → GPU/V3D/ISP**.

### Architecture

```text
Home Assistant OS
├── SBC5 Control Center App/runtime
│   ├── cooling / AI / profiles / config.txt
│   ├── update + restart manager
│   └── host telemetry
├── native integration: sbc5_control_center
├── Home Assistant package
└── Lovelace cards
```

### Lovelace dependencies

The native SBC5 integration works independently of third-party frontend cards. For the **complete SBC5 Control Center dashboard**, install through HACS:

- **Mushroom** — tiles, selectors and controls;
- **card-mod** — styling and dynamic layout;
- **ApexCharts Card** — temperature, PWM, AI prediction and history charts.

### Quick start

> **Installing SBC5 for the first time?** Start with the complete beginner guide: **[`docs/FIRST_INSTALL.md`](docs/FIRST_INSTALL.md)**.

1. Install and start the SBC5 Control Center App/runtime.
2. Verify `Platform Guard` and `Host Access`.
3. Calibrate the Active Cooler before aggressively reducing minimum PWM.
4. Install **Mushroom**, **card-mod**, and **ApexCharts Card** in HACS for the complete Lovelace dashboard.
5. Add or synchronize the main Lovelace card.
6. Change CPU/GPU profiles gradually and restart the Raspberry Pi host only when Restart Manager reports a real boot-configuration change.
7. Install the companion **[HACS integration](https://github.com/krlmdfk/sbc5-control-center-integration)** if you want native Home Assistant entities and device diagnostics.

Full guide: [`docs/QUICK_SETUP.md`](docs/QUICK_SETUP.md).

### Documentation

- [Project website / GitHub Pages](https://krlmdfk.github.io/sbc5-control-center/)
- [First Installation / Pierwsza instalacja](docs/FIRST_INSTALL.md)
- [Current project information](INFO.md)
- [Full documentation](DOCUMENTATION.md)
- [Quick Setup](docs/QUICK_SETUP.md)
- [Discoverability & search coverage](DISCOVERABILITY.md)
- [Changelog](CHANGELOG.md)
- [`config.txt` reference](docs/CONFIG_TXT_REFERENCE.md)
- [Local ZIP updates](docs/LOCAL_ZIP_UPDATE.md)

### Safety and compatibility

SBC5 targets Raspberry Pi 5 with Home Assistant OS. The App requires extended host access because it manages cooling and optionally boot configuration. Overclocking and Device Tree changes can affect stability; verify temperature, power and throttling status after hardware-profile changes.

SBC5 Control Center is an independent project. Raspberry Pi and Home Assistant are names/trademarks of their respective owners. The project is not sponsored, endorsed or maintained by Raspberry Pi Ltd., Home Assistant or the Open Home Foundation. See `LICENSE`, `NOTICE`, `TRADEMARKS.md` and `THIRD_PARTY_NOTICES.md`.

---

## Polski

[Informacje o wydaniach](RELEASE_NOTES.md) obejmują aplikację i integrację HACS. Sprawdź [ostatnią wersję stabilną](https://github.com/krlmdfk/sbc5-control-center/releases/latest). Przed instalacją wersji testowej zapisz kopię danych poza Raspberry Pi.


Aplikacja reguluje obroty wentylatora Active Cooler, aby utrzymać zadaną temperaturę. Wybierz profil CPU lub GPU i sprawdź w logu, jak pod obciążeniem zmieniają się obroty i pobór mocy.

[Integracja HACS](https://github.com/krlmdfk/sbc5-control-center-integration) udostępnia te pomiary jako encje w panelach i automatyzacjach Home Assistant. Najpierw uruchom aplikację, a potem zainstaluj integrację w tej samej wersji.

### Diagnostyka chłodzenia

W logu porównasz obroty wentylatora (RPM), sygnał sterujący (PWM) i pobór mocy. Raport co 30 minut pokazuje, jak długo korekta Adaptive Trim osiągała limit. Jeśli AI Cooling pominie próbkę, sprawdź, czy uczenie zablokowała temperatura chwilowa, średnia czy obie.

[Zmiany i aktualizacja do wersji 3.3.15](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.3.15)

### Aktualizacje automatyczne

Otwórz **Ustawienia → Aplikacje → SBC5 Control Center → Informacje**. Sklep może oferować wydania testowe. Wyłącz **Automatyczne aktualizacje**, jeśli chcesz zatwierdzać każde wydanie ręcznie. Supervisor sprawdza repozytorium niezależnie od aktualizacji HAOS. Integrację HACS zaktualizuj osobno do tej samej wersji. [Instalacje lokalne i naprawa profilu](docs/APP_UPDATE.md).

### Repozytoria projektu

| Repozytorium | Przeznaczenie |
|---|---|
| **[sbc5-control-center](https://github.com/krlmdfk/sbc5-control-center)** | Kompletny projekt: aplikacja/runtime, źródło natywnej integracji, karty, package, dokumentacja, branding i narzędzia publikacji. |
| **[sbc5-control-center-integration](https://github.com/krlmdfk/sbc5-control-center-integration)** | Integracja Home Assistant zarządzana przez HACS, dystrybuowana osobno dla prawidłowej własności HACS. |

### Najważniejsze możliwości

| Obszar | Zakres |
|---|---|
| **Cooling** | Active Cooler, `custom1`, Automatic / Hybrid / Manual, kalibracja PWM→RPM |
| **Adaptive PWM** | baza `custom1(T)`, bounded trim, deadband, anti-windup, Sign Guard, slew limiter |
| **AI Cooling + Thermal Predictor** | lokalny Learning/Assist, buckety obciążenia, próbki jakościowe, prognozy +30/+60/+120 s, jakość/MAE Predictora, Shadow Assist |
| **CPU / OC** | profile Factory → Experimental + Advanced, Boot Verification, taktowanie CPU0–CPU3 |
| **GPU / V3D / ISP** | profile Factory / Eco / Balanced / Performance / Experimental / Advanced |
| **System** | zasilanie, PMIC, pamięć, storage, throttling, sieć, firmware i bootloader |
| **`config.txt`** | zarządzane bloki, backup, walidacja, rollback, semantyczne wykrywanie zmian |
| **Updates** | lokalne ZIP, manifest, SHA-256, Health Check, Restart Manager |

### Mobile-first Lovelace

Główna karta jest zoptymalizowana pod telefon. Szczegółowe sekcje pozostają zwinięte do czasu ich wywołania:

- **SBC5 Control Center** rozwija opcje aktualizacji;
- **AI Cooling** rozwija diagnostykę uczenia, predykcji i siatki;
- **Zegar CPU** rozwija częstotliwość i obciążenie CPU0–CPU3;
- profile CPU i GPU mają niezależne rozwijane sterowanie.

Układ części wydajnościowej: **wykres temperatury CPU/PWM → CPU / Overclocking → GPU/V3D/ISP**.

### Zależności Lovelace

Natywna integracja SBC5 działa niezależnie od zewnętrznych kart frontendowych. Do działania **kompletnego dashboardu SBC5 Control Center** zainstaluj przez HACS:

- **Mushroom** — kafelki, selektory i elementy sterujące;
- **card-mod** — stylowanie i dynamiczny układ;
- **ApexCharts Card** — wykresy temperatury, PWM, predykcji AI i historii.

### Szybki start

> **Instalujesz SBC5 po raz pierwszy?** Zacznij od pełnego przewodnika dla początkujących: **[`docs/FIRST_INSTALL.md`](docs/FIRST_INSTALL.md)**.

1. Zainstaluj i uruchom SBC5 Control Center App/runtime.
2. Sprawdź `Platform Guard` i `Host Access`.
3. Uruchom kalibrację Active Coolera przed agresywnym obniżaniem minimalnego PWM.
4. Zainstaluj w HACS **Mushroom**, **card-mod** i **ApexCharts Card** dla kompletnego dashboardu Lovelace.
5. Dodaj lub zsynchronizuj główną kartę Lovelace.
6. Zmieniaj profile CPU/GPU etapami i restartuj host Raspberry Pi tylko wtedy, gdy Restart Manager zgłosi rzeczywistą zmianę konfiguracji boot.
7. Zainstaluj towarzyszącą **[integrację HACS](https://github.com/krlmdfk/sbc5-control-center-integration)**, jeśli chcesz natywne encje i diagnostykę urządzenia w Home Assistant.

Pełna instrukcja: [`docs/QUICK_SETUP.md`](docs/QUICK_SETUP.md).

### Dokumentacja

- [Strona projektu / GitHub Pages](https://krlmdfk.github.io/sbc5-control-center/)
- [Informacje o aktualnym stanie](INFO.md)
- [Pełna dokumentacja](DOCUMENTATION.md)
- [Quick Setup](docs/QUICK_SETUP.md)
- [Discoverability & search coverage](DISCOVERABILITY.md)
- [Changelog](CHANGELOG.md)
- [Reference `config.txt`](docs/CONFIG_TXT_REFERENCE.md)
- [Aktualizacje lokalne ZIP](docs/LOCAL_ZIP_UPDATE.md)

### Zgodność i bezpieczeństwo

SBC5 jest przeznaczony dla Raspberry Pi 5 z Home Assistant OS. Aplikacja ma rozszerzony dostęp do hosta, ponieważ zarządza chłodzeniem i opcjonalnie konfiguracją boot. Overclocking i zmiany Device Tree mogą wpływać na stabilność — po zmianach profili sprzętowych zawsze weryfikuj temperatury, zasilanie i stan throttlingu.

SBC5 Control Center jest niezależnym projektem. Raspberry Pi i Home Assistant są nazwami/znakami odpowiednich właścicieli; projekt nie jest przez nich sponsorowany, zatwierdzony ani utrzymywany. Zobacz `LICENSE`, `NOTICE`, `TRADEMARKS.md` i `THIRD_PARTY_NOTICES.md`.
