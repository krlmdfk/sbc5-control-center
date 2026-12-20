<p align="center">
  <a href="https://github.com/krlmdfk/sbc5-control-center">
    <img src="branding/icon-256.png" alt="SBC5 Control Center" width="128">
  </a>
</p>


# SBC5 Control Center — Documentation / Dokumentacja

**[Main App / Główna aplikacja](https://github.com/krlmdfk/sbc5-control-center)** · **[HACS Integration / Integracja HACS](https://github.com/krlmdfk/sbc5-control-center-integration)**

> [Release notes](RELEASE_NOTES.md) · Install the App first, then select the matching HACS version. Check the release channel and restart instructions before upgrading.
>
> [Informacje o wydaniach](RELEASE_NOTES.md) · Najpierw zainstaluj aplikację, potem wybierz tę samą wersję w HACS. Przed aktualizacją sprawdź kanał i wymagany restart.

---

## English

### 1. Requirements

#### Core

- Raspberry Pi 5 / `aarch64`;
- Home Assistant OS `>= 18.3`;
- Home Assistant Core `>= 2026.10.1`;
- SBC5 Control Center App with host access;
- native `sbc5_control_center` integration (HACS-managed installation recommended).

#### Complete Lovelace dashboard

Install through HACS:

- **Mushroom** — SBC5 tiles, selectors and controls;
- **card-mod** — card styling and dynamic layout;
- **ApexCharts Card** — CPU temperature/PWM, AI prediction and history charts.

The native SBC5 integration can expose device information, telemetry and control entities without these frontend cards; they are required for the complete dashboard.

### 2. Architecture

SBC5 consists of four layers:

1. **Home Assistant App** — runtime, host access, Ingress, updates, `config.txt`, cooling, and hardware profiles.
2. **Native `sbc5_control_center` integration** — device, sensors, binary sensors, Update entity, services, and Repairs.
3. **Home Assistant Package** — UI helpers, scripts, and safe actions used by Lovelace.
4. **Lovelace** — diagnostics card and update card.

Persistent AI model data, calibration data, profiles, and update markers are stored in the App's `/data` directory.

### 3. Installation and first start

For a **first installation from zero**, use **[`docs/FIRST_INSTALL.md`](docs/FIRST_INSTALL.md)**. It includes the Home Assistant App repository path, App/runtime installation, first-start checks, HACS integration installation, required frontend dependencies and final verification.

For an already prepared SBC5 environment, or to install the App directly from GitHub through the Home Assistant Apps store:

1. Open **Settings → Apps → Install app → ⋮ → Repositories** and add `https://github.com/krlmdfk/sbc5-control-center`.
2. Refresh the Apps store, install **SBC5 Control Center**, enable **Start on boot**, and start it.
3. Verify that `Platform Guard` and `Host Access` report a healthy state.
4. Add `https://github.com/krlmdfk/sbc5-control-center-integration` separately in **HACS → ⋮ → Custom repositories** as category **Integration**, then install the companion integration.
5. Restart Home Assistant if the installer/HACS requires the package or integration to be reloaded.
6. Install Mushroom, card-mod and ApexCharts Card through HACS for the complete dashboard.
7. Add `dashboard/sbc5_control_center_diagnostics_card.yaml` and, optionally, `dashboard/update_status_card.yaml`.
8. Verify that the **SBC5 Control Center** device is present in the Home Assistant device registry.

A concise first-start procedure is available in `docs/QUICK_SETUP.md`.

### 4. Active Cooler

SBC5 supports the factory profile and the `custom1` profile. For `custom1`, the runtime verifies that the kernel exposes the expected 1% grid (`max_state >= 100`). If the factory profile is active, Adaptive PWM does not take over control and cooling remains managed by the kernel.

#### Control modes

- **Automatic** — the controller selects PWM automatically;
- **Hybrid** — automatic control with a limited user correction;
- **Manual** — control based on the manual configuration.

#### Calibration

PWM→RPM calibration is used to determine the safe minimum fan operating point. It should be repeated after mechanical changes or after replacing the cooler.

### 5. Adaptive PWM

The base is the `custom1(T)` curve. The controller may apply a limited trim, but it does not replace the curve with an unrestricted controller state. Protection mechanisms include deadband, confirmation cycles, anti-windup, Sign Guard, direction limits, and a slew limiter. The emergency 100% path remains immediate.

### 6. AI Cooling

AI runs locally and does not send the model to external services. Learning uses qualified samples assigned to the `idle`, `low`, `medium`, and `high` load buckets. The model can operate in Learning mode or in a limited Assist mode.

On the card, the **AI Cooling** tile expands the complete diagnostics view: bucket maturity, samples, prediction, model coverage, load classification, sample qualification diagnostics, and grid suggestions. The section is collapsed by default.

#### Reading the cooling log

| App log | What to check |
|---|---|
| `Cooling Sample` | Compare RPM at similar PWM and power. Samples use existing telemetry about every two minutes. Zero RPM means a measured stop. `na` marks unavailable readings. |
| `Adaptive Curve Observe` | Divide `trim_at_limit` by `window`. For example, 900 s in 1800 s means the positive correction reached its limit for half the window. The fan can still be below 100% PWM. |
| `+temp` after `+qual` | For medium and high loads, `W` means the mean temperature failed the check, `I` the current reading and `WI` both. The errors `w` and `i` are signed differences from the target in °C. |

These readings are in the App log. The HACS integration exposes the existing entities. PMIC temperature measures the chip. Record room temperature separately.

### 7. CPU / Overclocking

Available presets are Factory, Mild, Balanced, Performance, Experimental, and Advanced. Profiles do not force `over_voltage` manually; voltage remains under firmware/DVFS control unless the user explicitly configures advanced settings otherwise.

Changing a profile writes the boot configuration only when the resulting configuration actually differs from the current managed file. After a real change, a full Raspberry Pi restart is required, followed by saved/runtime verification.

On the card, the CPU/OC section is located **directly below the CPU/PWM temperature chart and above GPU/V3D/ISP**.

#### CPU clock

The **CPU Clock** tile shows a compact status of all four core frequencies. Tapping it expands individual CPU0–CPU3 tiles with frequency and usage. Long-press opens the standard `more-info` dialog.

### 8. GPU / V3D / ISP

GPU profiles include Factory, Eco, Balanced, Performance, Experimental, and Advanced. Frequency changes are boot settings and, after a real write, require a full Raspberry Pi restart. The Factory profile leaves clock management under firmware control.

### 9. `config.txt` management

SBC5 writes its own managed configuration fragments, creates a backup before changes, and should not overwrite user entries outside blocks owned by the App. Comparison is semantic: changing the version number in a header comment is not treated as a boot configuration change.

### 10. Restart Manager

Restart Manager distinguishes between:

- App restart;
- Home Assistant restart;
- full Raspberry Pi host restart.

Priority is monotonic: `host > home_assistant > app`. An App update cannot by itself escalate the required restart to `host` if there is no real boot configuration change.

### 11. Local updates

The canonical directory for local ZIP packages is `/config/sbc5_control_center_updates/`. A package is verified using the manifest and SHA-256, and after installation the Health Check verifies the runtime, bridge, and Home Assistant entities.

The **SBC5 Control Center** tile on the update card expands only after tapping and then shows package status, check action, log, installation controls, and any Restart Manager messages. The section starts collapsed.

### 12. Telemetry and Recorder

Fast control data is separated from heavier diagnostics. Typical cadences are:

| Data | Cadence |
|---|---:|
| Temperature / RPM / PWM | 5 s |
| Adaptive PWM / AI evaluator | 10 s |
| Full bridge telemetry | 15 s |
| Host relay | 30 s |
| System diagnostics | 60 s |
| Hardware/firmware identification | 300 s |

Heavy transport entities are not stored in Recorder. Dedicated measurement entities are provided for AI parameter history.

### 13. Hardware and firmware identification

The SBC5 device publishes the Raspberry Pi model, model ID/revision, HW Rev, serial number, MAC addresses, and software version. Diagnostics expose the operating system, kernel, architecture, Raspberry Pi firmware, and EEPROM bootloader information.

### 14. Diagnostics

If a problem occurs, check the following in order:

1. App status and runtime log;
2. `Platform Guard` and `Host Access`;
3. `SBC5 Cooling Problem`, `Throttling Status`, and power state;
4. `Config Differs From Active` and `Restart Required`;
5. saved and active profile after boot;
6. bridge status and Package/Card UI version.

### 15. Backup and recovery

Before boot changes, SBC5 creates a backup of the managed configuration. A rollback is used if a write or verification fails. For cooling-related problems, a safe fallback to kernel control remains available if the user profile cannot be activated.

### 16. Safety

Overclocking, Device Tree settings, USB limits, and boot configuration can affect system stability. Change them incrementally and verify the actual runtime state after every full restart. Do not ignore throttling, power, or temperature warnings.

### 17. Store migration and hybrid updates

SBC5 can migrate from the historical local App identity to the Apps Store identity without directly accessing another App's private `/data`. The local source exports an allow-listed handoff to `/config/sbc5_control_center/migration/store_handoff_v1/`; every file is verified by SHA-256. The Store identity refuses to start the controller while the local source is still running, imports the handoff before profile/bootstrap startup, and creates a rollback backup under its own `/data/migration_backups/`. A migration-finalization guard then gives the imported durable CPU/GPU profile state priority over stale Store/Supervisor schema defaults until the native App configuration has been synchronized successfully.

For Store-managed installations, full runtime updates are owned by Home Assistant Apps. A verified local ZIP may trigger that native Store update only when the ZIP version exactly matches the Store's `version_latest`. UI-only/dashboard-only ZIP updates remain direct. Historical local installations retain direct full-ZIP rebuilds. See `docs/STORE_MIGRATION.md`.

### 18. Reference files

- `docs/QUICK_SETUP.md` — quick setup;
- `docs/CONFIG_TXT_REFERENCE.md` — `config.txt` parameters;
- `docs/LOCAL_ZIP_UPDATE.md` — local updates;
- `docs/STORE_MIGRATION.md` — Local → Apps Store migration and hybrid updates;
- `docs/GPU_V3D_ISP_PROFILES.md` — GPU profiles;
- `CHANGELOG.md` — release history.

---

## Polski

### 1. Wymagania

#### Rdzeń

- Raspberry Pi 5 / `aarch64`;
- Home Assistant OS `>= 18.3`;
- Home Assistant Core `>= 2026.10.1`;
- aplikacja SBC5 Control Center z dostępem do hosta;
- natywna integracja `sbc5_control_center` (zalecana instalacja zarządzana przez HACS).

#### Kompletny dashboard Lovelace

Zainstaluj przez HACS:

- **Mushroom** — kafelki, selektory i elementy sterujące SBC5;
- **card-mod** — stylowanie kart i dynamiczny układ;
- **ApexCharts Card** — wykresy temperatury CPU/PWM, predykcji AI oraz historii.

Natywna integracja SBC5 może udostępniać informacje o urządzeniu, telemetrię i encje sterujące bez tych kart frontendowych; są one wymagane do kompletnego dashboardu.

### 2. Architektura

SBC5 składa się z czterech warstw:

1. **Home Assistant App** — runtime, host access, Ingress, aktualizacje, `config.txt`, chłodzenie i profile sprzętowe.
2. **Natywna integracja `sbc5_control_center`** — urządzenie, sensory, binary sensory, encja Update, usługi i Repairs.
3. **Package Home Assistant** — helpery UI, skrypty i bezpieczne akcje z Lovelace.
4. **Lovelace** — karta diagnostyczna oraz karta aktualizacji.

Dane trwałe modelu AI, kalibracji, profili i markerów aktualizacji są przechowywane w `/data` aplikacji.

### 3. Instalacja i pierwszy start

Przy **pierwszej instalacji od zera** użyj **[`docs/FIRST_INSTALL.md`](docs/FIRST_INSTALL.md)**. Przewodnik obejmuje dodanie repozytorium aplikacji w Home Assistant, instalację App/runtime, kontrolę pierwszego startu, integrację HACS, wymagane zależności frontendowe i końcową weryfikację.

Dla przygotowanego już środowiska SBC5 lub przy instalacji aplikacji bezpośrednio z GitHub przez sklep Apps Home Assistant:

1. Otwórz **Ustawienia → Apps → Install app / Zainstaluj aplikację → ⋮ → Repositories / Repozytoria** i dodaj `https://github.com/krlmdfk/sbc5-control-center`.
2. Odśwież sklep Apps, zainstaluj **SBC5 Control Center**, włącz **Start on boot / Uruchamiaj przy starcie** i uruchom aplikację.
3. Sprawdź, czy `Platform Guard` oraz `Host Access` zgłaszają stan prawidłowy.
4. Dodaj osobno `https://github.com/krlmdfk/sbc5-control-center-integration` w **HACS → ⋮ → Custom repositories / Niestandardowe repozytoria** jako **Integration / Integracja**, a następnie zainstaluj integrację towarzyszącą.
5. Zrestartuj Home Assistant, jeśli instalator/HACS wymaga przeładowania package lub integracji.
6. Dla kompletnego dashboardu zainstaluj przez HACS Mushroom, card-mod i ApexCharts Card.
7. Dodaj kartę `dashboard/sbc5_control_center_diagnostics_card.yaml` oraz opcjonalną `dashboard/update_status_card.yaml`.
8. Zweryfikuj obecność urządzenia **SBC5 Control Center** w rejestrze urządzeń.

Szczegółowa ścieżka startowa znajduje się w `docs/QUICK_SETUP.md`.

### 4. Active Cooler

SBC5 obsługuje profil fabryczny oraz profil `custom1`. Dla `custom1` runtime sprawdza, czy kernel udostępnia oczekiwaną siatkę 1% (`max_state >= 100`). Jeśli aktywny jest profil fabryczny, Adaptive PWM nie przejmuje sterowania i chłodzenie pozostaje po stronie kernela.

#### Tryby sterowania

- **Automatic** — regulator dobiera PWM automatycznie;
- **Hybrid** — automat z ograniczoną korektą użytkownika;
- **Manual** — sterowanie według ręcznej konfiguracji.

#### Kalibracja

Kalibracja PWM→RPM służy do wyznaczenia bezpiecznego minimum pracy wentylatora. Po zmianach mechanicznych lub wymianie coolera warto wykonać ją ponownie.

### 5. Adaptive PWM

Bazą jest krzywa `custom1(T)`. Regulator może nakładać ograniczony trim, ale nie zastępuje krzywej nieograniczonym stanem sterownika. Mechanizmy ochronne obejmują deadband, confirm cycles, anti-windup, Sign Guard, limity kierunku i slew limiter. Ścieżka awaryjna 100% pozostaje natychmiastowa.

### 6. AI Cooling

AI działa lokalnie i nie wysyła modelu do usług zewnętrznych. Uczenie wykorzystuje próbki jakościowe przypisane do bucketów obciążenia `idle`, `low`, `medium`, `high`. Model może pracować w trybie Learning lub ograniczonym Assist.

Na karcie kafelek **AI Cooling** rozwija pełną diagnostykę: dojrzałość bucketu, próbki, predykcję, pokrycie modelu, klasyfikację obciążenia, diagnostykę kwalifikacji i sugestie siatki. Sekcja jest domyślnie zwinięta.

#### Jak czytać log chłodzenia

| Wpis aplikacji | Co sprawdzić |
|---|---|
| `Cooling Sample` | Porównaj obroty przy podobnym PWM i mocy. Aplikacja zapisuje dostępne odczyty co około dwie minuty. 0 RPM oznacza zmierzony postój, a `na` brak wiarygodnego odczytu. |
| `Adaptive Curve Observe` | Podziel `trim_at_limit` przez `window`. Na przykład 900 s z 1800 s oznacza, że korekta osiągała górny limit przez połowę czasu. Wentylator może wtedy pracować poniżej 100% PWM. |
| `+temp` po `+qual` | Przy średnim i wysokim obciążeniu `W` oznacza blokadę przez średnią temperaturę, `I` przez odczyt chwilowy, a `WI` przez oba warunki. Pola `w` i `i` podają odchylenia od celu w °C ze znakiem. |

Te dane znajdziesz w logu aplikacji. Integracja HACS udostępnia dotychczasowe encje. Temperatura PMIC dotyczy układu zasilania. Temperaturę pomieszczenia zanotuj oddzielnie.

### 7. CPU / Overclocking

Dostępne są presety Factory, Mild, Balanced, Performance, Experimental oraz Advanced. Profile nie wymuszają ręcznie `over_voltage`; napięcie pozostaje pod kontrolą firmware/DVFS, o ile użytkownik nie skonfiguruje inaczej ustawień zaawansowanych.

Zmiana profilu zapisuje konfigurację boot tylko wtedy, gdy wynik faktycznie różni się od bieżącego pliku zarządzanego. Po realnej zmianie wymagany jest pełny restart Raspberry Pi i późniejsza weryfikacja saved/runtime.

Na karcie sekcja CPU/OC znajduje się **bezpośrednio pod wykresem temperatury CPU/PWM i nad GPU/V3D/ISP**.

#### Zegar CPU

Kafelek **Zegar CPU** pokazuje skrócony stan częstotliwości czterech rdzeni. Dotknięcie rozwija osobne kafelki CPU0–CPU3 z częstotliwością i obciążeniem. Długie przytrzymanie otwiera standardowe `more-info`.

### 8. GPU / V3D / ISP

Profile GPU obejmują Factory, Eco, Balanced, Performance, Experimental i Advanced. Zmiany częstotliwości są ustawieniami boot i po realnym zapisie wymagają pełnego restartu Raspberry Pi. Profil Factory pozostawia zegary pod kontrolą firmware.

### 9. Zarządzanie `config.txt`

SBC5 zapisuje własne, zarządzane fragmenty konfiguracji, wykonuje backup przed zmianą i nie powinien nadpisywać wpisów użytkownika poza blokami należącymi do aplikacji. Porównanie jest semantyczne: zmiana numeru wersji w komentarzu nagłówka nie jest traktowana jako zmiana boot.

### 10. Restart Manager

Restart Manager rozróżnia:

- restart aplikacji;
- restart Home Assistant;
- pełny restart hosta Raspberry Pi.

Priorytet jest monotoniczny: `host > home_assistant > app`. Aktualizacja aplikacji nie może sama podnieść restartu do `host`, jeśli nie istnieje rzeczywista zmiana konfiguracji boot.

### 11. Aktualizacje lokalne

Kanoniczny katalog lokalnych ZIP-ów to `/config/sbc5_control_center_updates/`. Paczka jest weryfikowana przez manifest i SHA-256, a po instalacji Health Check sprawdza runtime, bridge i encje Home Assistanta.

Kafelek **SBC5 Control Center** na karcie aktualizacji rozwija dopiero po dotknięciu status paczki, akcję sprawdzenia, log, instalację i ewentualne komunikaty Restart Managera. Sekcja startuje zwinięta.

### 12. Telemetria i Recorder

Szybkie dane sterujące są odseparowane od cięższej diagnostyki. Typowe kadencje:

| Dane | Kadencja |
|---|---:|
| Temperatura / RPM / PWM | 5 s |
| Adaptive PWM / AI evaluator | 10 s |
| Pełna telemetria bridge | 15 s |
| Relay hosta | 30 s |
| Diagnostyka systemowa | 60 s |
| Identyfikacja sprzętu/firmware | 300 s |

Ciężkie encje transportowe nie są zapisywane w Recorder. Dla historii parametrów AI istnieją osobne encje pomiarowe.

### 13. Identyfikacja sprzętu i firmware

Urządzenie SBC5 publikuje model Raspberry Pi, model ID/rewizję, HW Rev, serial, MAC i wersję oprogramowania. Diagnostyka udostępnia system operacyjny, kernel, architekturę, firmware Raspberry Pi oraz bootloader EEPROM.

### 14. Diagnostyka

W razie problemu sprawdź kolejno:

1. stan aplikacji i log runtime;
2. `Platform Guard` i `Host Access`;
3. `SBC5 Cooling Problem`, `Throttling Status` i zasilanie;
4. `Config Differs From Active` i `Restart Required`;
5. profil zapisany oraz aktywny po boot;
6. status bridge i wersję package/Card UI.

Jeżeli log pokazuje `Host Access Health: DEGRADED`, `PID1=run.sh`, brak `config.txt`, PMIC lub `/dev/vcio_gencmd`, sprawdź w **Apps → SBC5 Control Center → Info**, czy **Protection Mode jest wyłączony**. Aplikacja deklaruje `host_pid: true` i pełny dostęp hosta; po zmianie Protection Mode uruchom ponownie aplikację. W stanie DEGRADED SBC5 nie wykonuje zapisów boot/config i ogranicza powtarzane ostrzeżenia, aby nie obciążać logu.

Runtime korzysta z krótkotrwałych plików roboczych. Przy starcie SBC5 gwarantuje istnienie zapisywalnego `/tmp` z prawami `1777`, a narzędzia wydaniowe korzystają z natywnego katalogu tymczasowego platformy zamiast zakładać istnienie `/tmp` w Termux.

### 15. Backup i odzyskiwanie

Przed zmianami boot SBC5 tworzy backup zarządzanej konfiguracji. Przy błędzie zapisu lub weryfikacji używany jest rollback. Dla problemów z chłodzeniem zawsze zachowany jest bezpieczny fallback do sterowania kernela, jeśli użytkownikowy profil nie może zostać aktywowany.

### 16. Bezpieczeństwo

Overclocking, Device Tree, limity USB i ustawienia boot mogą wpływać na stabilność. Zmieniaj je etapami i po każdym pełnym restarcie weryfikuj rzeczywisty stan runtime. Nie ignoruj komunikatów o throttlingu, problemach z zasilaniem lub temperaturze.

### 17. Migracja do sklepu i aktualizacje hybrydowe

SBC5 potrafi przejść z historycznej lokalnej tożsamości aplikacji do tożsamości Apps Store bez bezpośredniego dostępu do prywatnego `/data` drugiej aplikacji. Lokalna instancja eksportuje jawnie dozwolony handoff do `/config/sbc5_control_center/migration/store_handoff_v1/`, a każdy plik jest weryfikowany SHA-256. Instancja sklepowa nie uruchamia regulatora, dopóki lokalne źródło nadal działa, importuje handoff przed bootstrapem profili i tworzy backup rollback we własnym `/data/migration_backups/`. Guard finalizacji migracji nadaje następnie pierwszeństwo zaimportowanemu trwałemu stanowi profili CPU/GPU przed starymi domyślnymi wartościami Store/Supervisor do czasu poprawnej synchronizacji natywnej Konfiguracji aplikacji.

W instalacji sklepowej pełny runtime jest aktualizowany przez Home Assistant Apps. Zweryfikowany lokalny ZIP może wyzwolić tę natywną aktualizację tylko wtedy, gdy wersja ZIP dokładnie odpowiada `version_latest` sklepu. Aktualizacje UI-only/dashboard-only pozostają bezpośrednie. Historyczna instalacja lokalna zachowuje bezpośrednie pełne przebudowy z ZIP. Szczegóły: `docs/STORE_MIGRATION.md`.

### 18. Pliki referencyjne

- `docs/QUICK_SETUP.md` — szybka konfiguracja;
- `docs/CONFIG_TXT_REFERENCE.md` — parametry `config.txt`;
- `docs/LOCAL_ZIP_UPDATE.md` — lokalne aktualizacje;
- `docs/STORE_MIGRATION.md` — migracja Local → Apps Store i aktualizacje hybrydowe;
- `docs/GPU_V3D_ISP_PROFILES.md` — profile GPU;
- `CHANGELOG.md` — historia zmian.


---

## AI Thermal Predictor v2 / Predyktor termiczny AI v2

**EN.** Thermal Predictor is an observe-only forecasting layer fed by the existing AI runtime window; it adds no separate fast polling loop. Forecasts are published for +30, +60 and +120 seconds. Version 2 uses the measured temperature slope, horizon-specific target anchoring and a bounded signed bias correction learned online per horizon. Use `Average MAE`, `MAE 30s/60s/120s`, `Last Error`, `Confidence`, `Quality`, `Validated Samples` and `Data Age` to judge readiness.

Shadow Assist exposes the recommendation that a future predictive controller would make. The recommendation is limited to ±2 percentage points and is gated by Predictor quality. In the current operating mode it never writes physical PWM: `control_output_enabled=false`. The existing Adaptive PWM slew limiter, Sign Guard, AI Cooling and emergency safety behavior remain unchanged.

**PL.** Thermal Predictor jest warstwą prognozującą pracującą w trybie obserwacyjnym i korzysta z istniejącego okna AI runtime; nie dodaje osobnej szybkiej pętli odpytywania. Publikuje prognozy +30, +60 i +120 sekund. Wersja 2 wykorzystuje zmierzony trend temperatury, zależne od horyzontu dociąganie prognozy do celu termicznego oraz ograniczoną znakowaną korektę błędu uczoną online osobno dla każdego horyzontu. Gotowość ocenia się przez `Average MAE`, `MAE 30s/60s/120s`, `Last Error`, `Confidence`, `Quality`, `Validated Samples` i `Data Age`.

Shadow Assist pokazuje rekomendację, którą w przyszłości mógłby wykonać regulator predykcyjny. Rekomendacja jest ograniczona do ±2 punktów procentowych i przechodzi bramkę jakości Predictora. W obecnym trybie nigdy nie zapisuje fizycznego PWM: `control_output_enabled=false`. Istniejące zabezpieczenia Adaptive PWM, slew limiter, Sign Guard, AI Cooling i tryb awaryjny pozostają bez zmian.


## Bucket-aware qualified learning / Uczenie jakościowe zależne od bucketa

**EN.** A workload-bucket transition starts a fresh short-term qualification window while learned PWM estimates, counters and confidence history remain persistent. `idle/low` retain strict steady-state gates. `medium/high` permit wider thermal/PWM ripple but still reject fast temperature ramps, wide ranges and unstable workload. Adaptive PWM remains curve-anchored; normal upward slew is +3 pp/cycle, target+5°C permits up to +8 pp/cycle, and target+7°C permits up to +12 pp/cycle. Emergency 100% cooling and kernel handoff remain authoritative; downward slew remains conservative.

**PL.** Zmiana bucketa rozpoczyna świeże krótkie okno kwalifikacji, ale wyuczone estymaty PWM, liczniki i historia confidence pozostają trwałe. `idle/low` zachowują ścisłe kryteria stanu ustalonego. `medium/high` dopuszczają większe tętnienia temperatury/PWM, lecz nadal odrzucają szybkie trendy temperatury, zbyt szeroki zakres i niestabilne obciążenie. Adaptive PWM pozostaje zakotwiczony w krzywej; normalny wzrost to +3 pp/cykl, od target+5°C maks. +8 pp/cykl, a od target+7°C maks. +12 pp/cykl. Awaryjne 100% i przekazanie sterowania kernelowi pozostają nadrzędne; zmniejszanie PWM pozostaje zachowawcze.
