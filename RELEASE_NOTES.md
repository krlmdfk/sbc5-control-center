# SBC5 Control Center · Release notes / Informacje o wydaniach

[App](https://github.com/krlmdfk/sbc5-control-center/releases) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases) · [Documentation / Dokumentacja](https://github.com/krlmdfk/sbc5-control-center/blob/main/DOCUMENTATION.md)

Choose the same version for the App and HACS. **Field-test** builds are prereleases. Back up your configuration and SBC5 data off the device before testing.

Wybierz tę samą wersję aplikacji i integracji HACS. **Field-test** oznacza wydanie testowe. Przed testami zapisz kopię konfiguracji i danych SBC5 poza urządzeniem.

## 3.3.16

**Candidate** · 2026-12-26 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.3.16) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.3.16)

### English

- SBC5 batches PMIC calculations and reduces AI disk writes. Sensors can start without waiting for GitHub. Local update ZIPs now include the integration’s download counter module.
- Restart Home Assistant after installation/update.

### Polski

- SBC5 oblicza moc linii zasilania PMIC w jednej operacji i ogranicza zapisy AI na dysku. Czujniki uruchamiają się bez czekania na GitHub. Lokalny ZIP zawiera teraz moduł liczników pobrań integracji.
- Po instalacji/aktualizacji uruchom ponownie Home Assistant.

## 3.3.15

**Field-test** · 2026-12-26 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.3.15) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.3.15)

### English

- Balanced mode smooths fan speed drops and can add 1 PWM percentage point after sustained trim saturation. AI can learn from 30 seconds of stable medium CPU load.
- Back up SBC5 off the device and update both the App and HACS integration to 3.3.15. Restart Home Assistant after installation/update.

### Polski

- Profil Zbalansowany łagodzi spadki obrotów i może dodać 1 p.p. PWM po dłuższej pracy na limicie korekty. AI może uczyć się po 30 sekundach stabilnego średniego obciążenia CPU.
- Zapisz kopię SBC5 poza urządzeniem i zaktualizuj aplikację oraz integrację HACS do 3.3.15. Po instalacji/aktualizacji uruchom ponownie Home Assistant.

## 3.3.14

**Field-test** · 2026-12-25 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.3.14) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.3.14)

### English

- Balanced cooling now uses the AI grid, smooths brief fan speed changes and learns from short bursts of CPU activity.
- Restart Home Assistant after installation/update.

### Polski

- Profil Zbalansowany koryguje PWM także z siatką AI i ogranicza krótkie wahania obrotów. AI uczy się z krótkich zmian obciążenia CPU.
- Po instalacji/aktualizacji uruchom ponownie Home Assistant.

## 3.3.13

**Stable** · 2026-12-23 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.3.13) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.3.13)

### English

- SBC5 checks the active boot slot after HAOS updates and verifies fan profile repairs before requesting a host restart. The profile sensor shows who controls the fan and whether PWM levels are writable. Store updates follow your Auto update setting. Update HACS separately.
- Restart Home Assistant after installation/update.

### Polski

- Po aktualizacji HAOS aplikacja sprawdza aktywny slot i weryfikuje naprawę profilu przed zgłoszeniem restartu hosta. Czujnik profilu wskazuje, kto steruje wentylatorem i czy można zapisać poziom PWM. Aktualizacje ze sklepu zależą od ustawienia automatycznych aktualizacji. Integrację HACS zaktualizuj osobno.
- Po instalacji/aktualizacji uruchom ponownie Home Assistant.

## 3.3.12

**Field-test** · 2026-12-22 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.3.12) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.3.12)

### English

- Automatic Balanced raises PWM by up to 2 percentage points above target. AI can learn once temperatures settle at medium load.
- Restart Home Assistant after installation/update.

### Polski

- W trybie automatycznym profil Zbalansowany zwiększa PWM o maks. 2 p.p. powyżej celu. AI może uczyć się po ustabilizowaniu temperatury przy średnim obciążeniu.
- Po instalacji/aktualizacji uruchom ponownie Home Assistant.

## 3.3.11

**Field-test** · 2026-12-20 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.3.11) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.3.11)

### English

- Fan RPM, PWM and power are logged together. Each 30-minute report shows time at the trim limit.
- AI Cooling identifies whether the current temperature, the window average or both blocked learning. Fan settings stay unchanged.
- Update the App and HACS integration, then restart Home Assistant.

### Polski

- Logi łączą obroty wentylatora, PWM i moc. Raport co 30 minut pokazuje czas na limicie korekty.
- AI Cooling wskazuje, czy uczenie zablokowała temperatura chwilowa, średnia czy obie. Ustawienia wentylatora pozostają bez zmian.
- Zaktualizuj aplikację i integrację HACS, a następnie uruchom ponownie Home Assistant.

## 3.3.10

**Field-test** · 2026-12-19 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.3.10) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.3.10)

### English

- Improved thermal prediction, Steady Bias diagnostics and AI Cooling learning.
- Restart Home Assistant after installation/update.

### Polski

- Usprawniono predykcję temperatury, diagnostykę Steady Bias i mechanizmy uczenia AI Cooling.
- Po instalacji/aktualizacji uruchom ponownie Home Assistant.

## 3.3.9

**Field-test** · 2026-12-11 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.3.9) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.3.9)

### English

- Improved thermal control, faster forecast response, optimized AI logging and enhanced Steady Bias diagnostics.
- Restart Home Assistant after installation/update.

### Polski

- Usprawniono regulację temperatury, przyspieszono reakcję predyktora, zoptymalizowano logowanie AI i rozszerzono diagnostykę Steady Bias.
- Po instalacji/aktualizacji uruchom ponownie Home Assistant.

## 3.3.8

**Stable** · 2026-12-04 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.3.8) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.3.8)

### English

- Fixed dashboard readability, card contrast and chart colors in light and dark Home Assistant themes.
- Restart Home Assistant after installation/update.

### Polski

- Poprawiono czytelność dashboardu, kontrast kafelków oraz kolorystykę wykresów w jasnym i ciemnym motywie Home Assistant.
- Po instalacji/aktualizacji uruchom ponownie Home Assistant.

## 3.3.7

**Field-test** · 2026-12-01 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.3.7) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.3.7)

### English

- Improved HA restart recovery and YAML dashboard synchronization, added Adaptive Curve Observe and enhanced AI Medium/High diagnostics. Existing cooling safety limits remain unchanged.
- Restart Home Assistant after installation/update.

### Polski

- Usprawniono obsługę restartów HA i synchronizację karty YAML, dodano Adaptive Curve Observe oraz rozszerzono diagnostykę AI Medium/High. Zachowano dotychczasowe zabezpieczenia chłodzenia.
- Po instalacji/aktualizacji uruchom ponownie Home Assistant.

## 3.3.6

**Field-test** · 2026-11-30 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.3.6) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.3.6)

### English

- Usprawniona kwalifikacja stanu ustalonego i diagnostyka nasycenia Adaptive Trim.
- Restart Home Assistant after installation/update.

### Polski

- Usprawniona kwalifikacja stanu ustalonego i diagnostyka nasycenia Adaptive Trim.
- Po instalacji/aktualizacji uruchom ponownie Home Assistant.

## 3.3.5

**Field-test** · 2026-11-28 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.3.5) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.3.5)

### English

- Improved thermal diagnostics and smoother PWM recovery after critical cooling.
- Restart Home Assistant after installation/update.

### Polski

- Rozszerzona diagnostyka termiczna i płynniejsza redukcja PWM po stanie krytycznym.
- Po instalacji/aktualizacji uruchom ponownie Home Assistant.

## 3.3.4

**Field-test** · 2026-11-26 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.3.4) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.3.4)

### English

- Improved thermal prediction, steady-state temperature compensation and PWM stability.
- Restart Home Assistant after installation/update.

### Polski

- Usprawniona predykcja termiczna, kompensacja błędu ustalonego i stabilizacja PWM.
- Po instalacji/aktualizacji uruchom ponownie Home Assistant.

## 3.3.3

**Field-test** · 2026-11-25 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.3.3) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.3.3)

### English

- Improved thermal prediction, PWM stability and critical cooling response. Field-test release.
- Restart Home Assistant after installation/update.

### Polski

- Usprawniona predykcja termiczna, stabilizacja PWM i reakcja na wzrost temperatury. Wersja testowa.
- Po instalacji/aktualizacji uruchom ponownie Home Assistant.

## 3.3.2

**Field-test** · 2026-11-22 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.3.2) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.3.2)

### English

- Fix AI Cooling and Thermal Predictor assist boundary.
- Restart Home Assistant after installation/update.

### Polski

- Poprawa współpracy AI Cooling i Thermal Predictor.
- Po instalacji/aktualizacji uruchom ponownie Home Assistant.

## 3.3.1

**Field-test** · 2026-11-20 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.3.1) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.3.1)

### English

- Modern Diagnostics dashboard with metric cards, sensor search, clear status indicators and compact/full views.
- Restart Home Assistant after installation/update.

### Polski

- Nowoczesna Diagnostyka z kafelkami parametrów, wyszukiwarką sensorów, czytelnymi statusami i dwoma trybami widoku.
- Po instalacji/aktualizacji uruchom ponownie Home Assistant.

## 3.3.0

**Field-test** · 2026-11-19 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.3.0) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.3.0)

### English

- Grouped Diagnostics tab for SBC5 sensors, improved monitoring and security checks.
- Restart Home Assistant after installation/update.

### Polski

- Nowa zakładka Diagnostyka z grupowaniem sensorów SBC5, lepszym monitoringiem i kontrolą bezpieczeństwa.
- Po instalacji/aktualizacji uruchom ponownie Home Assistant.

## 3.2.9

**Field-test** · 2026-11-18 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.2.9) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.2.9)

### English

- Improved AI Cooling with validated dynamic learning for medium/high workloads, enhanced diagnostics and preserved thermal safety.
- Restart Home Assistant after installation/update.

### Polski

- Ulepszone AI Cooling z weryfikacją dynamicznych próbek obciążenia medium/high, rozszerzoną diagnostyką i zachowaniem zabezpieczeń termicznych.
- Po instalacji/aktualizacji uruchom ponownie Home Assistant.

## 3.2.8

**Field-test** · 2026-11-17 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.2.8) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.2.8)

### English

- Quieter backup-time cooling with improved CPU temperature spike handling, monitored PWM headroom and preserved thermal safety.
- Restart Home Assistant after installation/update.

### Polski

- Cichsze chłodzenie podczas kopii zapasowej dzięki ulepszonemu filtrowaniu skoków temperatury CPU, nadzorowaniu PWM i zachowaniu zabezpieczeń termicznych.
- Po instalacji/aktualizacji uruchom ponownie Home Assistant.

## 3.2.7

**Field-test** · 2026-11-16 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.2.7) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.2.7)

### English

- Smarter thermal-aware PWM control with reduced fan noise, monitored temperature headroom and preserved hardware safety.
- Restart Home Assistant after installation/update.

### Polski

- Inteligentne sterowanie PWM z ograniczeniem hałasu, nadzorowanym zapasem temperaturowym i zachowaniem pełnych zabezpieczeń sprzętowych.
- Po instalacji/aktualizacji uruchom ponownie Home Assistant.

## 3.2.6

**Field-test** · 2026-11-16 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.2.6) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.2.6)

### English

- Improved acoustic PWM control during backup workloads, with faster fan recovery and preserved thermal safety.
- Restart Home Assistant after installation/update.

### Polski

- Usprawnione ograniczanie hałasu wentylatora podczas kopii zapasowych, szybsze zmniejszanie obrotów i zachowane zabezpieczenia termiczne.
- Po instalacji/aktualizacji uruchom ponownie Home Assistant.

## 3.2.5

**Field-test** · 2026-11-16 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.2.5) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.2.5)

### English

- Acoustic PWM guard to reduce fan noise during backup workloads while preserving thermal safety.
- Restart Home Assistant after installation/update.

### Polski

- Ograniczenie hałasu wentylatora podczas kopii zapasowej z zachowaniem zabezpieczeń termicznych.
- Po instalacji/aktualizacji uruchom ponownie Home Assistant.

## 3.2.4

**Stable** · 2026-11-15 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.2.4) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.2.4)

### English

- SBC5 Control Center 3.2.4 — download counters, improved release validation and synchronized HACS integration.
- Restart Home Assistant after installation/update.

### Polski

- SBC5 Control Center 3.2.4 — liczniki pobrań, usprawniona walidacja wydań i synchronizacja integracji HACS.
- Po instalacji/aktualizacji uruchom ponownie Home Assistant.

## 3.2.3

**Field-test** · 2026-11-15 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.2.3) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.2.3)

### English

- Minimal GitHub Release ZIP download counters for App and HACS
- Restart Home Assistant after installation/update.

### Polski

- Liczniki pobrań ZIP aplikacji i integracji HACS
- Po instalacji/aktualizacji uruchom ponownie Home Assistant.

## 3.2.2

**Field-test** · 2026-11-14 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.2.2) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.2.2)

### English

- Thermal Predictor raw forecast and stabilization lag diagnostics with unchanged cooling safety limits.
- Restart Home Assistant after installation/update.

### Polski

- Rozszerzona diagnostyka Thermal Predictora: surowa prognoza i opóźnienie filtracji, bez zmian zabezpieczeń chłodzenia.
- Po instalacji/aktualizacji uruchom ponownie Home Assistant.

## 3.2.1

**Field-test** · 2026-11-09 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.2.1) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.2.1)

### English

- AI model preservation and cooling stability improvements
- Restart Home Assistant after installation/update.

### Polski

- Ochrona modelu AI i poprawa stabilności chłodzenia
- Po instalacji/aktualizacji uruchom ponownie Home Assistant.

## 3.2.0

**Stable** · 2026-11-08 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.2.0) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.2.0)

### English

- Global Community Edition for Raspberry Pi 5: international installation guide, explicit host-access security disclosure and platform-specific installation.
- Document global installation, security review and mandatory real-device release gates in English and Polish.
- Target raspberrypi5-64 explicitly to avoid offering the App on unsupported aarch64 boards.
- Disclose full_access, host_pid, AppArmor disablement and elevated Supervisor/kernel privileges; do not reduce privileges without hardware validation.
- No restart is required.
- Repository validation, runtime, Rust Core, HACS and Hassfest checks passed on release candidates; final publication workflows verify their respective commits.
- Release manifest hashes are verified in strict mode and the local-update ZIP is rebuilt and SHA-256 checked before upload.
- A clean installation on a second physical Raspberry Pi 5 **was not tested**.
- The first in-place 3.1.37 → 3.2.0 upgrade on the existing Raspberry Pi 5 **has not been tested prior to publication**; it will be verified after release through the Home Assistant Apps channel.
- User confirmed a backup and working cooling/telemetry baseline, but this is not a substitute for a successful 3.2.0 upgrade.
- The App requests broad host privileges (full_access, host_pid, SYS_ADMIN, SYS_PTRACE, Supervisor manager, AppArmor disabled). It is a community App, **not accepted into the official Home Assistant Apps catalog**.

**HACS**

- Public companion HACS integration aligned with SBC5 Control Center App/runtime 3.2.0 on Raspberry Pi 5 and Home Assistant OS.
- Worldwide community distribution through the public App repository; this is **not** acceptance into the official Home Assistant Apps catalog.
- Security: the separate App/runtime needs elevated host permissions and Protection Mode disabled. Review the [privilege audit](https://github.com/krlmdfk/sbc5-control-center/blob/main/docs/SECURITY_PRIVILEGE_AUDIT_3_2_0.md) before installation.
- No changes to HACS entity schemas, polling intervals, Repairs, or physical fan/PWM control.
- **Testing limitation:** CI and regression checks passed, but a fresh installation on a second Raspberry Pi 5 was not tested. The 3.1.37 → 3.2.0 upgrade on the existing device is to be verified after public release. Back up Home Assistant first.
- HACS and App are released separately. Install/update the App first, then update the integration, and restart Home Assistant if prompted.

### Polski

- Wydanie społecznościowe Global Edition dla Raspberry Pi 5: globalna instalacja, jawny audyt uprawnień i ograniczenie platformy docelowej.
- Dodano dwujęzyczną instrukcję instalacji globalnej, audyt bezpieczeństwa oraz wymagane testy na urządzeniu.
- Ograniczono dostępność aplikacji do raspberrypi5-64 zamiast wszystkich urządzeń aarch64.
- Jawnie opisano full_access, host_pid, wyłączenie AppArmor oraz uprawnienia Supervisor i systemu; bez zmiany uprawnień przed testami sprzętowymi.
- Restart nie jest wymagany.
- Testy kodu, runtime, Rust Core, HACS i Hassfest zakończyły się sukcesem dla kandydatów; procesy publikacji sprawdzają finalne commity.
- Sumy kontrolne manifestu są weryfikowane w trybie ścisłym; paczka ZIP jest ponownie budowana i sprawdzana SHA-256.
- **Nie wykonano czystej instalacji na drugim fizycznym Raspberry Pi 5.**
- **Nie przetestowano jeszcze na sprzęcie aktualizacji 3.1.37 → 3.2.0 przed publikacją** — weryfikacja nastąpi po udostępnieniu nowej wersji w kanale Apps.
- Wykonano kopię zapasową i zapisano stan chłodzenia, ale nie zastępuje to testu aktualizacji 3.2.0.
- Aplikacja wymaga szerokich uprawnień hosta (full_access, host_pid, SYS_ADMIN, SYS_PTRACE, rola Supervisor manager, wyłączony AppArmor). Jest to aplikacja **społecznościowa**, nie przyjęta do oficjalnego katalogu Home Assistant Apps.

**HACS**

- Publiczna integracja HACS zgodna z aplikacją/runtime SBC5 Control Center 3.2.0 dla Raspberry Pi 5 i Home Assistant OS.
- Globalna dystrybucja przez publiczne repozytorium społecznościowe Apps; **nie** oznacza przyjęcia aplikacji do oficjalnego katalogu Home Assistant.
- Bezpieczeństwo: osobna aplikacja wymaga szerokich uprawnień hosta i wyłączonego Protection Mode. Przed instalacją przeczytaj [audyt uprawnień](https://github.com/krlmdfk/sbc5-control-center/blob/main/docs/SECURITY_PRIVILEGE_AUDIT_3_2_0.md).
- Bez zmian encji HACS, częstotliwości odpytywania, Repairs ani sterowania fizycznym PWM.
- **Ograniczenie testów:** walidacje CI i testy regresyjne przeszły poprawnie, ale nie wykonano czystej instalacji na drugim Raspberry Pi 5. Aktualizacja 3.1.37 → 3.2.0 na obecnym urządzeniu będzie weryfikowana po publikacji. Przed instalacją wykonaj kopię zapasową.
- Aplikacja i HACS są wydawane oddzielnie. Najpierw zaktualizuj aplikację, następnie integrację, a Home Assistant uruchom ponownie, jeżeli pojawi się taka prośba.

## 3.1.37

**Stable** · 2026-11-08 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.1.37) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.1.37)

### English

- Reset stale Thermal Predictor guidance when the operating context changes, preserving learned calibration and fan safety policy.
- Expose guidance context reset reason and reset count; preserve Adaptive PWM authority and all predictor quality gates.
- Reset short-term forecast smoothing and direction confirmations after setpoint, workload-regime, or mode changes and telemetry gaps.
- No restart is required.

**HACS**

- Companion HACS release aligned with SBC5 Control Center App/runtime 3.1.37.
- The App resets short-term Thermal Predictor smoothing and hot/cool confirmations after setpoint changes, workload-regime changes, mode changes or gaps in telemetry.
- Existing HACS entity schemas, polling cadence, registry-migration protections and Repairs behavior remain unchanged.
- Restart Home Assistant when requested by HACS after updating this integration; no Raspberry Pi host restart is required by the integration alone.

### Polski

- Reset nieaktualnej prognozy Thermal Predictora po zmianie warunków pracy, z zachowaniem wyuczonych danych i zabezpieczeń wentylatora.
- Dodano przyczynę i licznik resetów stanu prognozy; bez zmian uprawnień Adaptive PWM i progów jakości.
- Reset krótkoterminowego wygładzania prognoz oraz potwierdzeń kierunku po zmianie celu, zakresu obciążenia, trybu lub przerwie w telemetrii.
- Restart nie jest wymagany.

**HACS**

- Wydanie integracji HACS zgodne z aplikacją/runtime SBC5 Control Center 3.1.37.
- Aplikacja resetuje krótkoterminowe wygładzanie prognoz Thermal Predictora i potwierdzenia kierunku po zmianie temperatury docelowej, trybu, zakresu obciążenia lub przerwie w danych.
- Bez zmian schematu encji HACS, odpytywania, zabezpieczeń migracji encji oraz przepływu Repairs.
- Po aktualizacji integracji uruchom ponownie Home Assistant, jeśli HACS o to poprosi; restart hosta Raspberry Pi nie jest wymagany przez samą integrację.

## 3.1.36

**Stable** · 2026-11-03 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.1.36) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.1.36)

### English

- Unify App and HACS 3.1.36: safe registry migrations, reviewer fixes, and refreshed user-facing documentation.
- Synchronize the embedded bridge, package, Card UI and update metadata.
- Protect SBC5 entity records on canonical ID collisions with unrelated integrations.
- No restart is required.

**HACS**

- Addresses all HACS reviewer feedback: non-blocking Repairs marker I/O, correct integration documentation/issues links and `template`-scoped AI Thermal Predictor entity migration.
- Fixes an additional collision case in native entity-ID canonicalization so SBC5 records are not deleted when another integration owns the target ID.
- Adds regression tests, consistent `APP_VERSION` and manifest metadata, and clearer bilingual HACS documentation.
- No change to AI Cooling, Adaptive PWM, physical fan control or telemetry polling.

### Polski

- Ujednolicenie aplikacji i HACS 3.1.36: bezpieczna migracja encji, poprawki Frencka i odświeżona dokumentacja.
- Synchronizacja bridge, pakietu, Card UI i metadanych aktualizacji.
- Ochrona encji SBC5 przed kolizjami identyfikatorów z obcymi integracjami.
- Restart nie jest wymagany.

**HACS**

- Łączy poprawki z przeglądu HACS: operacje plikowe Repairs w executorze, właściwe linki dokumentacji i ograniczenie migracji czujników AI Thermal Predictor do platformy `template`.
- Naprawia dodatkową kolizję podczas kanonizacji ID encji, chroniąc natywne wpisy SBC5, gdy docelowy ID zajmuje obca integracja.
- Dodaje testy regresyjne, spójne wersjonowanie i przejrzysty opis HACS w PL/EN.
- Bez zmian AI Cooling, Adaptive PWM, fizycznego sterowania wentylatorem i odpytywania.

## 3.1.35

**Stable** · 2026-11-03 · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.1.35)

### English

- Corrects the internal `APP_VERSION` constant: it now matches the HACS manifest and installable release version.
- Keeps the protected `template`-only AI Thermal Predictor entity migration from 3.1.34 and all previous HACS review fixes.
- Introduces automated companion parity auditing across the App and HACS repositories.
- No change to polling, native sensor capabilities, Adaptive PWM or AI Cooling behavior.

### Polski

- Poprawiono wewnętrzną stałą `APP_VERSION`: odpowiada teraz manifestowi HACS oraz wersji opublikowanego pakietu.
- Zachowano bezpieczną migrację AI Thermal Predictor ograniczoną do platformy `template` oraz wcześniejsze poprawki z przeglądu HACS.
- Dodano automatyczny audyt zgodności kodu aplikacji i integracji HACS.
- Bez zmian w odpytywaniu, czujnikach, Adaptive PWM i AI Cooling.

## 3.1.34

**Stable** · 2026-11-03 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.1.34) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.1.34)

### English

- Synchronize the SBC5 App and bundled integration with reviewed HACS Integration 3.1.34; protect other integrations from AI predictor migration cleanup.
- Align App runtime metadata, package, Card UI, embedded integration, release notes and update-manifest hashes with HACS 3.1.34.
- Restrict AI Thermal Predictor migration to exact unique IDs owned by the legacy template platform; never remove unrelated integrations.
- No restart is required.

**HACS**

- Fixes the HACS review finding: AI Thermal Predictor entity migration removes only legacy `template` sensor registry entries with an exact match in `PREDICTOR_NATIVE_IDS`.
- Protects entities of other platforms/integrations from unintended removal even if their unique IDs collide.
- Keeps native sensors, telemetry polling, AI Cooling and physical fan control unchanged.

### Polski

- Synchronizacja aplikacji SBC5 i dołączonej integracji z HACS 3.1.34; ochrona encji innych integracji podczas migracji AI Predictora.
- Ujednolicono metadane runtime, pakiet, Card UI, zintegrowany kod, notatki wydania i sumy kontrolne z HACS 3.1.34.
- Ograniczono migrację AI Thermal Predictora do identyfikatorów legacy platformy template; bez usuwania encji innych integracji.
- Restart nie jest wymagany.

**HACS**

- Poprawka po przeglądzie HACS: migracja encji AI Thermal Predictor usuwa wyłącznie stare wpisy czujników platformy `template` z dokładnie zgodnym identyfikatorem z `PREDICTOR_NATIVE_IDS`.
- Chroni encje innych platform i integracji przed przypadkowym usunięciem, nawet przy zbieżności `unique_id`.
- Bez zmian w natywnych czujnikach, odpytywaniu telemetrii, AI Cooling i fizycznym sterowaniu wentylatorem.

## 3.1.33

**Stable** · 2026-11-03 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.1.33) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.1.33)

### English

- Synchronize the App, package metadata and bundled integration with HACS integration 3.1.33.
- No Adaptive PWM, AI Cooling, Thermal Predictor or fan-control behavior changes.
- Align App, package and integration version surfaces with 3.1.33.
- Carry the HACS review fixes into the canonical integration copy: marker-file read/delete operations run in the Home Assistant executor while issue deletion stays on the event loop.
- Point integration documentation and issue tracker links to `krlmdfk/sbc5-control-center-integration`.
- No restart is required.
- Existing configuration and durable SBC5 state should be preserved.
- Companion HACS integration: 3.1.33

**HACS**

- Fixes blocking file I/O in the Home Assistant repair flow by moving marker-file reads and deletes to the executor.
- Keeps `issue_registry.async_delete_issue()` on the Home Assistant event loop.
- Corrects the integration `documentation` and `issue_tracker` links to point to the integration repository.
- Maintenance release prepared in response to the HACS review feedback.

### Polski

- Synchronizacja aplikacji, metadanych pakietu i dołączonej integracji z HACS 3.1.33.
- Brak zmian w Adaptive PWM, AI Cooling, Thermal Predictorze i sterowaniu wentylatorem.
- Ujednolicono wersje aplikacji, pakietu i integracji do 3.1.33.
- Przeniesiono do kanonicznej integracji poprawki z przeglądu HACS: odczyt/usuwanie pliku znacznika przez executor, a usuwanie issue pozostaje w event loop.
- Poprawiono linki dokumentacji i zgłoszeń integracji na repo `sbc5-control-center-integration`.
- Restart nie jest wymagany.
- Istniejąca konfiguracja i trwały stan SBC5 powinny zostać zachowane.
- Integracja HACS: 3.1.33

**HACS**

- Naprawia blokujące operacje plikowe w przepływie napraw Home Assistant, przenosząc odczyt i usuwanie pliku znacznika do executora.
- Pozostawia `issue_registry.async_delete_issue()` w pętli zdarzeń Home Assistanta.
- Poprawia linki `documentation` i `issue_tracker`, aby wskazywały repozytorium integracji.
- Wydanie serwisowe przygotowane zgodnie z uwagami z przeglądu HACS.

## 3.1.32

**Stable** · 2026-11-02 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.1.32) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.1.32)

### English

- Improve Adaptive PWM stability around the configured setpoint with graded trim recovery, bounded actuator reversal handling and clearer physical PWM diagnostics while preserving AI Cooling and Thermal Predictor authority.
- Two-cycle actuator reversal guard that limits near-target opposite-direction PWM movement to 1 pp while preserving immediate safety response.
- Explicit physical PWM, pre-actuator request and applied PWM fields in Adaptive PWM runtime logs.
- Regression coverage for graded trim recovery, reversal handling, Bash syntax and unchanged Thermal Predictor authority limits.
- The 2 pp fast positive-trim release is now reserved for errors up to +0.30 C; between +0.30 and +0.80 C a confirmed cooling trend releases at most 1 pp per cycle.
- Opposite-direction PWM changes are damped for two control cycles near target, but a genuine >=2 C thermal error bypasses the guard.
- Thermal Predictor unconfirmed forecast diagnostics now explicitly report confirmation rejection without changing prediction policy.
- No new polling loop or background process is added; the guard reuses the existing 10-second Adaptive PWM controller cycle.
- No restart is required.

**HACS**

- Version parity release for SBC5 Control Center 3.1.32.
- Keeps the Home Assistant integration entity model and polling cadence unchanged.
- Companion release for Adaptive PWM Setpoint Stability: softer near-target trim recovery, bounded actuator reversal handling and clearer physical-PWM / Thermal Predictor diagnostics.
- AI Cooling model weights and Thermal Predictor authority limits remain unchanged.
- Synchronizes the integration manifest and `APP_VERSION` marker to 3.1.32.

### Polski

- Poprawia stabilność Adaptive PWM wokół temperatury docelowej dzięki stopniowanemu wygaszaniu trimu, ograniczeniu szybkich odwróceń aktuatora i czytelniejszej diagnostyce fizycznego PWM, bez zmiany wpływu AI Cooling ani Thermal Predictora.
- Dwucyklowy guard odwrócenia aktuatora ograniczający przy celu ruch PWM w przeciwnym kierunku do 1 pp, z zachowaniem natychmiastowej reakcji bezpieczeństwa.
- Jawne pola fizycznego PWM, żądania przed ograniczeniami aktuatora oraz zastosowanego PWM w logach Adaptive PWM.
- Testy regresyjne stopniowanego wygaszania trimu, odwróceń aktuatora, składni Bash i niezmienionych limitów Thermal Predictora.
- Szybkie wygaszanie dodatniego trimu o 2 pp działa teraz tylko do błędu +0,30 C; pomiędzy +0,30 a +0,80 C potwierdzony trend chłodzenia wygasza maksymalnie 1 pp na cykl.
- Zmiany PWM w przeciwnym kierunku są tłumione przez dwa cykle przy celu, ale rzeczywisty błąd termiczny >=2 C omija guard.
- Diagnostyka niepotwierdzonych prognoz Thermal Predictora jawnie wskazuje odrzucenie przez guard potwierdzenia bez zmiany polityki predykcji.
- Nie dodano nowej pętli odpytywania ani procesu w tle; guard wykorzystuje istniejący 10-sekundowy cykl regulatora Adaptive PWM.
- Restart nie jest wymagany.

**HACS**

- Wydanie zgodności wersji dla SBC5 Control Center 3.1.32.
- Nie zmienia modelu encji integracji Home Assistant ani częstotliwości odpytywania.
- Towarzyszy aktualizacji Adaptive PWM Setpoint Stability: łagodniejsze wygaszanie trimu przy celu, ograniczenie szybkich odwróceń aktuatora oraz czytelniejsza diagnostyka fizycznego PWM i Thermal Predictora.
- Wagi modelu AI Cooling i limity wpływu Thermal Predictora pozostają bez zmian.
- Synchronizuje manifest integracji oraz znacznik `APP_VERSION` do 3.1.32.

## 3.1.31

**Stable** · 2026-11-01 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.1.31) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.1.31)

### English

- Reduce Adaptive PWM positive-trim persistence with fused thermal trends and bounded near-target anti-windup recovery while preserving AI Cooling and Thermal Predictor authority.
- Fused thermal trend for Adaptive PWM using 65% of the robust 30-second trend and 35% of the robust 120-second trend.
- Adaptive Trim Recovery states for blocked trim growth, cooling recovery and fast near-target trim release.
- Regression coverage for Trend Fusion, anti-windup behavior and unchanged AI/Thermal Predictor authority limits.
- Positive trim accumulation is blocked when the fused thermal trend already indicates meaningful cooling.
- Near the target, stale positive trim can decay by up to 2 pp per control cycle when thermal direction is neutral or cooling.
- Adaptive PWM logs now expose trendF alongside trend30 and trend120 for runtime diagnosis.
- No new polling loop or background process is added; Trend Fusion reuses the existing conditioned-temperature history and Adaptive PWM cycle.
- No restart is required.

**HACS**

- Version parity release for SBC5 Control Center 3.1.31.
- Keeps the Home Assistant integration entity model and polling cadence unchanged.
- Companion release for Adaptive Trim Recovery: fused 30/120-second thermal trend, trend-aware anti-windup and faster near-target positive-trim release.
- AI Cooling and Thermal Predictor authority limits remain unchanged.
- Synchronizes the integration manifest and `APP_VERSION` marker to 3.1.31.

### Polski

- Ogranicza bezwładność dodatniego trimu Adaptive PWM przez łączony trend termiczny i ograniczony anti-windup w pobliżu celu, bez zmiany wpływu AI Cooling ani Thermal Predictora.
- Łączony trend termiczny Adaptive PWM wykorzystujący 65% odpornego trendu 30-sekundowego i 35% trendu 120-sekundowego.
- Stany Adaptive Trim Recovery dla blokowania narastania trimu, odzyskiwania podczas chłodzenia i szybkiego wygaszania trimu przy celu.
- Testy regresyjne Trend Fusion, anti-windup oraz niezmienionych limitów wpływu AI/Thermal Predictora.
- Narastanie dodatniego trimu jest blokowane, gdy łączony trend termiczny wskazuje już wyraźne chłodzenie.
- W pobliżu celu nieaktualny dodatni trim może maleć do 2 pp na cykl sterowania, gdy kierunek termiczny jest neutralny lub chłodzący.
- Logi Adaptive PWM pokazują teraz trendF obok trend30 i trend120 dla diagnostyki runtime.
- Nie dodano nowej pętli odpytywania ani procesu w tle; Trend Fusion wykorzystuje istniejącą historię filtrowanej temperatury i cykl Adaptive PWM.
- Restart nie jest wymagany.

**HACS**

- Wydanie zgodności wersji dla SBC5 Control Center 3.1.31.
- Nie zmienia modelu encji integracji Home Assistant ani częstotliwości odpytywania.
- Towarzyszy aktualizacji Adaptive Trim Recovery: łączony trend termiczny 30/120 s, anti-windup zależny od trendu oraz szybsze wygaszanie dodatniego trimu w pobliżu temperatury docelowej.
- Limity wpływu AI Cooling i Thermal Predictora pozostają bez zmian.
- Synchronizuje manifest integracji oraz znacznik `APP_VERSION` do 3.1.31.

## 3.1.30

**Stable** · 2026-11-01 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.1.30) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.1.30)

### English

- Stabilize Thermal Predictor control decisions with conditioned forecasts, confirmation guards and richer diagnostics while preserving the existing AI authority limits.
- Thermal Predictor Stability v2 with median-of-3 weighted-forecast conditioning and EMA smoothing.
- Persistent two-cycle hot/cool forecast confirmation with a bounded high-quality fast path.
- Detailed thermal-state diagnostics including raw, median and stable forecasts plus confirmation state.
- Thermal Predictor now uses the filtered control temperature and the 30-second control trend when available.
- Positive predictor corrections are suppressed during rapid cooling and negative corrections during rapid heating unless a strong confirmed forecast qualifies for override.
- No new polling loop or background process is added; Stability v2 advances inside the existing AI Cooling cycle.
- No restart is required.

**HACS**

- Version parity release for SBC5 Control Center 3.1.30.
- Keeps the Home Assistant integration entity model and polling cadence unchanged.
- Companion release for Thermal Predictor Stability v2: median-of-3 forecast stabilization, EMA smoothing, two-cycle forecast confirmation, trend guards and richer runtime diagnostics.
- Synchronizes the integration manifest and `APP_VERSION` marker to 3.1.30.

### Polski

- Stabilizacja decyzji Thermal Predictora przez kondycjonowanie prognoz, guardy potwierdzeń i bogatszą diagnostykę przy zachowaniu dotychczasowych limitów wpływu AI.
- Thermal Predictor Stability v2 z kondycjonowaniem ważonej prognozy medianą z 3 próbek i wygładzaniem EMA.
- Trwałe dwucyklowe potwierdzanie prognoz hot/cool z ograniczoną szybką ścieżką dla prognoz wysokiej jakości.
- Szczegółowa diagnostyka stanu termicznego obejmująca prognozę surową, medianę, prognozę stabilną i stan potwierdzenia.
- Thermal Predictor korzysta teraz z filtrowanej temperatury sterującej i 30-sekundowego trendu sterującego, gdy są dostępne.
- Dodatnie korekty predyktora są blokowane podczas szybkiego chłodzenia, a ujemne podczas szybkiego grzania, chyba że silna potwierdzona prognoza spełnia warunki wyjątku.
- Nie dodano nowej pętli odpytywania ani procesu w tle; Stability v2 działa w istniejącym cyklu AI Cooling.
- Restart nie jest wymagany.

**HACS**

- Wydanie zgodności wersji dla SBC5 Control Center 3.1.30.
- Nie zmienia modelu encji integracji Home Assistant ani częstotliwości odpytywania.
- Towarzyszy aktualizacji Thermal Predictor Stability v2: stabilizacji prognozy medianą z 3 próbek, wygładzaniu EMA, dwucyklowemu potwierdzaniu prognozy, guardom trendu i rozszerzonej diagnostyce runtime.
- Synchronizuje manifest integracji oraz znacznik `APP_VERSION` do 3.1.30.

## 3.1.29

**Stable** · 2026-10-31 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.1.29) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.1.29)

### English

- Stabilize Adaptive PWM and Thermal Predictor decisions with a raw-versus-control temperature path, spike filtering, asymmetric smoothing, 30/120-second trend confirmation and direction hysteresis.
- Add T_raw/T_control diagnostics, 30/120-second thermal trends, signal quality, spike rejection and confirmed thermal direction to Adaptive PWM runtime state.
- Use median-of-3 plus asymmetric EWMA for normal Adaptive PWM control while preserving raw CPU temperature as the authoritative safety and emergency signal.
- Require Thermal Predictor forecast direction to agree with robust short/long temperature trends before a guided PWM correction is allowed.
- Prevent isolated temperature spikes and short cooling dips from causing rapid PWM direction reversals or unnecessary fan hunting near the target.
- Reuse the existing 10-second Adaptive PWM cycle; no additional background polling loop is introduced.
- No restart is required.

**HACS**

- Version parity release for SBC5 Control Center 3.1.29.
- No integration entity-model or polling-cadence changes are introduced in this companion release.
- Companion release for the application thermal-control stability update: raw-versus-control temperature separation, median-of-3 spike filtering, asymmetric EWMA smoothing, 30/120-second trend confirmation, PWM direction hysteresis and Thermal Predictor forecast confirmation.
- Existing Home Assistant entities remain compatible with the 3.1.29 App runtime and continue to consume the canonical SBC5 relay state.

### Polski

- Stabilizuje decyzje Adaptive PWM i Thermal Predictora przez rozdzielenie temperatury surowej i sterującej, filtr pików, asymetryczne wygładzanie, potwierdzanie trendu 30/120 s oraz bezwładność zmiany kierunku.
- Dodaje diagnostykę T_raw/T_control, trendy termiczne 30/120 s, jakość sygnału, odrzucanie pików i potwierdzony kierunek termiczny do stanu runtime Adaptive PWM.
- W zwykłym sterowaniu Adaptive PWM używa mediany z 3 próbek i asymetrycznego EWMA, zachowując surową temperaturę CPU jako nadrzędny sygnał bezpieczeństwa i awaryjnego handoffu.
- Wymaga zgodności kierunku prognozy Thermal Predictora z odpornymi trendami krótkim i długim przed dopuszczeniem korekty PWM.
- Ogranicza wpływ pojedynczych pików temperatury i krótkich spadków na szybkie odwracanie kierunku PWM oraz oscylacje wentylatora w pobliżu temperatury docelowej.
- Wykorzystuje istniejący 10-sekundowy cykl Adaptive PWM; nie dodaje nowej pętli odpytywania w tle.
- Restart nie jest wymagany.

**HACS**

- Wydanie zgodności wersji dla SBC5 Control Center 3.1.29.
- To wydanie towarzyszące nie zmienia modelu encji integracji ani częstotliwości odpytywania.
- Towarzyszy aktualizacji stabilności sterowania termicznego aplikacji: rozdzieleniu temperatury surowej i sterującej, filtrowaniu pików medianą z 3 próbek, asymetrycznemu EWMA, potwierdzaniu trendu 30/120 s, bezwładności kierunku PWM oraz potwierdzaniu prognoz Thermal Predictora.
- Istniejące encje Home Assistant pozostają zgodne z runtime aplikacji 3.1.29 i nadal korzystają z kanonicznego stanu relay SBC5.

## 3.1.28

**Stable** · 2026-10-30 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.1.28) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.1.28)

### English

- Restore AI Cooling v5.2 and Thermal Predictor runtime evaluation by packaging the missing thermal_effectiveness dependency in the application image.
- Package thermal_effectiveness.py alongside the v5.2 AI runtime and strengthen Docker runtime validation so project-local imports cannot be omitted from future images.
- No new polling loop and no cooling-policy change; Adaptive PWM and existing AI evaluator cadence remain unchanged.
- No restart is required.

**HACS**

- Version parity release for SBC5 Control Center 3.1.28.
- No entity model, polling cadence or cooling-control policy changes.
- Companion release for the application packaging hotfix that restores the AI Cooling v5.2 / Thermal Predictor evaluator by including its `thermal_effectiveness` runtime dependency in the App image.

### Polski

- Przywraca działanie evaluatora AI Cooling v5.2 i Thermal Predictora przez dołączenie brakującej zależności thermal_effectiveness do obrazu aplikacji.
- Dołącza thermal_effectiveness.py do runtime AI v5.2 i wzmacnia walidację obrazu Docker, aby lokalne moduły importowane przez runtime nie mogły zostać pominięte w kolejnych wydaniach.
- Bez nowej pętli odpytywania i bez zmian polityki chłodzenia; Adaptive PWM oraz dotychczasowy cykl evaluatora AI pozostają bez zmian.
- Restart nie jest wymagany.

**HACS**

- Wydanie zgodności wersji dla SBC5 Control Center 3.1.28.
- Bez zmian modelu encji, częstotliwości odpytywania ani polityki sterowania chłodzeniem.
- Wydanie towarzyszące poprawce pakowania aplikacji, która przywraca evaluator AI Cooling v5.2 / Thermal Predictora przez dołączenie zależności runtime `thermal_effectiveness` do obrazu aplikacji.

## 3.1.27

**Stable** · 2026-10-30 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.1.27) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.1.27)

### English

- Recover the REST-backed AI Runtime relay immediately after Home Assistant Core restarts, preventing temporary unavailable AI and Thermal Predictor sensors.
- Detect a missing sensor.sbc5_control_center_ai_runtime on the existing 30-second relay cadence and republish it without waiting for the 5-minute keepalive.
- No additional background loop; the existence probe reuses the existing AI relay cadence and does not change cooling control.
- No restart is required.

**HACS**

- Version parity release for SBC5 Control Center 3.1.27.
- No entity model, polling cadence or cooling-control policy changes.
- Companion release for the application-side AI Runtime relay recovery fix, which recreates the REST-backed AI runtime state after Home Assistant Core restarts.

### Polski

- Natychmiast odtwarza relay AI Runtime oparty o REST po restarcie Home Assistant Core, eliminując czasową niedostępność sensorów AI i Thermal Predictora.
- Wykrywa brak sensor.sbc5_control_center_ai_runtime w istniejącym 30-sekundowym cyklu relay i publikuje go ponownie bez oczekiwania na 5-minutowy keepalive.
- Bez dodatkowej pętli w tle; sprawdzenie istnienia encji wykorzystuje istniejący cykl AI relay i nie zmienia sterowania chłodzeniem.
- Restart nie jest wymagany.

**HACS**

- Wydanie zgodności wersji dla SBC5 Control Center 3.1.27.
- Bez zmian modelu encji, częstotliwości odpytywania ani polityki sterowania chłodzeniem.
- Wydanie towarzyszące poprawce aplikacji odtwarzającej stan AI Runtime oparty o REST po restarcie Home Assistant Core.

## 3.1.26

**Stable** · 2026-10-30 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.1.26) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.1.26)

### English

- Persist Thermal Predictor effectiveness diagnostics across add-on and process restarts without changing cooling policy.
- Persist Thermal Predictor effectiveness counters, pending observations and 30/60/120-second horizon results in a dedicated atomic checkpoint.
- Migrate the 3.1.25 schema-1 effectiveness state without losing collected diagnostic evidence.
- No additional polling loop or background worker; persistence runs only when effectiveness state changes.
- No restart is required.
- No AI model reset is required; existing learned state is preserved.

**HACS**

- Version parity release for SBC5 Control Center 3.1.26.
- No entity model, polling cadence or control-policy changes.
- Keeps the companion integration aligned with durable Thermal Predictor effectiveness persistence added in the main application.

### Polski

- Zachowano statystyki skuteczności Thermal Predictora między restartami aplikacji i procesu bez zmiany polityki chłodzenia.
- Dodano trwały atomowy checkpoint dla liczników skuteczności Thermal Predictora, oczekujących obserwacji oraz wyników 30/60/120 s.
- Dodano migrację stanu skuteczności schema 1 z wersji 3.1.25 bez utraty zebranych danych diagnostycznych.
- Bez dodatkowej pętli odpytywania i procesu w tle; zapis trwały wykonywany jest tylko po zmianie stanu skuteczności.
- Restart nie jest wymagany.
- Reset modelu AI nie jest wymagany; istniejący wyuczony stan zostaje zachowany.

**HACS**

- Wydanie zgodności wersji dla SBC5 Control Center 3.1.26.
- Bez zmian modelu encji, częstotliwości odpytywania ani polityki sterowania.
- Utrzymuje zgodność integracji z trwałym zapisem statystyk skuteczności Thermal Predictora dodanym w głównej aplikacji.

## 3.1.25

**Stable** · 2026-10-30 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.1.25) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.1.25)

### English

- Measure observed Thermal Predictor post-intervention effectiveness at 30/60/120 seconds without changing cooling policy.
- No restart is required.

**HACS**

- Version parity release for SBC5 Control Center 3.1.25.
- No entity model, polling cadence or control-policy changes.
- Keeps the companion integration aligned with the Thermal Predictor effectiveness diagnostics added in the main application.

### Polski

- Dodano obserwacyjny pomiar skuteczności interwencji Thermal Predictora po 30/60/120 sekundach bez zmiany polityki chłodzenia.
- Restart nie jest wymagany.

**HACS**

- Wydanie zgodności wersji dla SBC5 Control Center 3.1.25.
- Bez zmian modelu encji, częstotliwości odpytywania ani polityki sterowania.
- Utrzymuje zgodność integracji z diagnostyką skuteczności Thermal Predictora dodaną w głównej aplikacji.

## 3.1.24

**Stable** · 2026-10-30 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.1.24) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.1.24)

### English

- Align Thermal Predictor diagnostics and dashboard with the active guided-assist runtime without changing cooling control policy.
- Report Thermal Predictor requested/applied delta separately from the overall AI correction in runtime logs.
- Replace stale observe-only dashboard copy with the real guided-assist gate and control-output state.
- Expose weighted forecast, forecast error, horizon weights, gate reason and decision reason on the dashboard.
- No new polling loop or control calculation was added; the hotfix reuses data already produced by the existing AI cycle.
- No restart is required.

**HACS**

- Version parity release for SBC5 Control Center 3.1.24.
- No entity model or polling changes.
- Keeps the companion integration aligned with the application diagnostics/UI hotfix.

### Polski

- Ujednolicono diagnostykę i kartę Thermal Predictora z aktywnym runtime guided-assist bez zmiany polityki sterowania chłodzeniem.
- Rozdzielono w logach korektę żądaną/zastosowaną przez Thermal Predictor od całkowitej korekty AI.
- Zastąpiono nieaktualny tekst observe-only rzeczywistym stanem gate i wpływu guided-assist.
- Dodano na karcie prognozę ważoną, błąd, wagi horyzontów, powód gate i powód decyzji.
- Nie dodano nowej pętli odpytywania ani obliczeń sterujących; hotfix wykorzystuje dane już generowane w istniejącym cyklu AI.
- Restart nie jest wymagany.

**HACS**

- Wydanie zgodności wersji dla SBC5 Control Center 3.1.24.
- Bez zmian modelu encji ani częstotliwości odpytywania.
- Utrzymuje zgodność integracji z hotfixem diagnostyki/UI aplikacji.

## 3.1.23

**Stable** · 2026-10-30 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.1.23) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.1.23)

### English

- Fix Thermal Predictor guided-assist runtime wiring so forecast guidance is evaluated on every AI control cycle.
- Evaluate Thermal Predictor dynamic forecast, gate and decision on every AI assist cycle instead of only during model-learning candidate updates.
- Keep predictor correction bounded to ±2 pp and inside the existing AI assist-limit, min-safe and maximum envelope.
- Expose real weighted forecast, horizon weights and requested/applied predictor delta instead of zero fallback diagnostics.
- No additional polling loop or background process is added; the predictor reuses the existing AI cycle.
- No restart is required.

**HACS**

- Companion release for SBC5 Control Center App 3.1.23.
- Keeps HACS integration version parity with App 3.1.23.
- App 3.1.23 fixes Thermal Predictor guided-assist runtime wiring so forecast guidance is evaluated on every AI control cycle instead of only during model-learning updates.
- Thermal Predictor influence remains bounded and subordinate to the existing AI/Adaptive PWM safety path.
- No telemetry polling cadence or integration control behavior changes in the HACS component itself.
- Restart Home Assistant Core after updating the HACS integration.

### Polski

- Naprawiono podłączenie Thermal Predictor guided assist w runtime, aby wskazówki prognozy były oceniane w każdym cyklu sterowania AI.
- Thermal Predictor dynamic forecast, gate i decyzja są teraz oceniane w każdym cyklu AI assist, a nie tylko podczas aktualizacji kandydata modelu uczącego.
- Korekta predictora pozostaje ograniczona do ±2 pp oraz do istniejącego zakresu assist-limit, min-safe i maximum.
- Diagnostyka pokazuje rzeczywistą prognozę ważoną, wagi horyzontów i żądaną/zastosowaną korektę zamiast wartości zerowych z fallbacku.
- Nie dodano nowej pętli odpytywania ani procesu w tle; predictor wykorzystuje istniejący cykl AI.
- Restart nie jest wymagany.

**HACS**

- Wydanie towarzyszące dla SBC5 Control Center App 3.1.23.
- Utrzymuje zgodność wersji integracji HACS z aplikacją 3.1.23.
- Aplikacja 3.1.23 naprawia podłączenie Thermal Predictor guided assist w runtime, dzięki czemu wskazówki predykcyjne są obliczane w każdym cyklu sterowania AI, a nie tylko podczas aktualizacji modelu uczącego.
- Wpływ Thermal Predictora pozostaje ograniczony i podporządkowany istniejącej ścieżce bezpieczeństwa AI/Adaptive PWM.
- Sama integracja HACS nie zmienia częstotliwości odpytywania ani sposobu sterowania.
- Po aktualizacji integracji HACS należy zrestartować Home Assistant Core.

## 3.1.22

**Stable** · 2026-10-30 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.1.22) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.1.22)

### English

- Fixed the Dockerfile runtime path for AI Cooling v5.2. Version 3.1.21 copied `ai_cooling_v5_2.py` only to `/ai_cooling.py`, while the later `chmod` step also referenced `/ai_cooling_v5_2.py`, causing Supervisor image builds to fail.
- AI Cooling v5.2 is now packaged both as `/ai_cooling_v5_2.py` and as the public `/ai_cooling.py` entry point.
- Added CI validation for Dockerfile runtime paths so a chmod target cannot silently reference a file that is not present in the image.
- Thermal Predictor guided assist behavior from 3.1.21 is unchanged.
- No Raspberry Pi host reboot is required; the App restarts as part of the update.

**HACS**

- Hotfix companion release for SBC5 Control Center App 3.1.22.
- Keeps HACS integration version parity with App 3.1.22.
- App 3.1.22 fixes the container image build path for AI Cooling v5.2 introduced in 3.1.21.
- No telemetry or polling behavior changes in the integration.
- Restart Home Assistant Core after updating the HACS integration.

### Polski

- Naprawiono ścieżkę runtime w Dockerfile dla AI Cooling v5.2. Wersja 3.1.21 kopiowała `ai_cooling_v5_2.py` tylko jako `/ai_cooling.py`, natomiast późniejszy krok `chmod` odwoływał się również do `/ai_cooling_v5_2.py`, przez co Supervisor przerywał budowanie obrazu.
- AI Cooling v5.2 jest teraz pakowany zarówno jako `/ai_cooling_v5_2.py`, jak i publiczny punkt wejścia `/ai_cooling.py`.
- Dodano test CI ścieżek runtime Dockerfile, aby brakujący plik używany przez `chmod` nie mógł ponownie przejść walidacji.
- Działanie Thermal Predictor guided assist z 3.1.21 pozostaje bez zmian.
- Restart hosta Raspberry Pi nie jest wymagany; aplikacja restartuje się w ramach aktualizacji.

**HACS**

- Wydanie towarzyszące hotfix dla SBC5 Control Center App 3.1.22.
- Utrzymuje zgodność wersji integracji HACS z aplikacją 3.1.22.
- Aplikacja 3.1.22 naprawia ścieżkę budowania obrazu kontenera dla AI Cooling v5.2 wprowadzoną w 3.1.21.
- Integracja nie zmienia sposobu odpytywania ani telemetrii.
- Po aktualizacji integracji HACS należy zrestartować Home Assistant Core.

## 3.1.21

**Stable** · 2026-10-29 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.1.21) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.1.21)

### English

- Thermal Predictor now contributes to the existing guarded AI Cooling assist path instead of remaining purely observational.
- It does **not** create a second independent fan-control path: Adaptive PWM, AI Cooling limits, deadband, sign guards and thermal safety remain authoritative.
- Forecast influence is deliberately small and is applied to the AI candidate model before the existing bounded assist logic.
- The guidance gain automatically shrinks when predictor confidence is low or average MAE is high.
- +30/+60/+120 s forecasts are combined with dynamic weights derived from each horizon's MAE.
- More accurate horizons receive more influence; less accurate horizons are automatically de-emphasized.
- The policy includes active/probation/observe quality gates for continued development and diagnostics.
- Adds a dedicated `Thermal Predictor:` runtime log approximately every 60 seconds.
- The log includes +30/+60/+120 forecasts, confidence, average MAE, weighted forecast, target error, horizon weights, guidance gain, accepted/rejected counts and the guarded AI correction.
- Diagnostics travel through the existing evaluator result; no additional polling loop is introduced.
- Thermal Predictor cannot bypass the existing AI/Adaptive PWM control envelope.
- No Raspberry Pi host reboot is required. The App restarts as part of the update.
- Restart Home Assistant Core after updating the companion HACS integration.

**HACS**

- This companion release keeps HACS integration version parity with SBC5 Control Center 3.1.21.
- Synchronizes the integration metadata with App 3.1.21.
- App 3.1.21 introduces Thermal Predictor guided assist through the existing guarded AI Cooling/Adaptive PWM path.
- No new polling loop is added by the integration.
- Thermal Predictor diagnostics remain available through the existing SBC5 runtime telemetry.
- Restart Home Assistant Core after updating the HACS integration.

### Polski

- Thermal Predictor zaczyna uczestniczyć w istniejącej, zabezpieczonej ścieżce AI Cooling Assist zamiast pozostawać wyłącznie w trybie obserwacyjnym.
- **Nie powstaje drugi niezależny tor sterowania wentylatorem**: nadrzędne pozostają Adaptive PWM, limity AI Cooling, deadband, sign guard oraz zabezpieczenia termiczne.
- Wpływ prognozy jest celowo mały i trafia do modelu kandydata AI przed istniejącą ograniczoną logiką Assist.
- Wzmocnienie automatycznie maleje przy niższej pewności Predictora lub wyższym średnim MAE.
- Prognozy +30/+60/+120 s są łączone dynamicznymi wagami zależnymi od MAE każdego horyzontu.
- Dokładniejszy horyzont otrzymuje większy wpływ, a mniej dokładny jest automatycznie osłabiany.
- Polityka zawiera progi active/probation/observe do dalszego strojenia i diagnostyki.
- Dodano osobny wpis `Thermal Predictor:` w logu runtime mniej więcej co 60 sekund.
- Log pokazuje prognozy +30/+60/+120 s, confidence, średnie MAE, prognozę ważoną, błąd względem celu, wagi horyzontów, gain, accepted/rejected oraz końcową korektę zabezpieczonej ścieżki AI.
- Dane diagnostyczne wykorzystują istniejący wynik evaluatora — bez dodatkowej pętli odpytywania.
- Thermal Predictor nie może ominąć istniejących ograniczeń AI/Adaptive PWM.
- Pełny restart Raspberry Pi nie jest wymagany. Aplikacja restartuje się w ramach aktualizacji.
- Po aktualizacji integracji HACS należy zrestartować Home Assistant Core.

**HACS**

- To wydanie towarzyszące utrzymuje zgodność wersji integracji HACS z SBC5 Control Center 3.1.21.
- Synchronizuje metadane integracji z aplikacją 3.1.21.
- Aplikacja 3.1.21 wprowadza Thermal Predictor guided assist poprzez istniejącą, zabezpieczoną ścieżkę AI Cooling / Adaptive PWM.
- Integracja nie dodaje nowej pętli odpytywania.
- Diagnostyka Thermal Predictora pozostaje dostępna przez istniejącą telemetrię SBC5.

## 3.1.20

**Stable** · 2026-10-29 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.1.20) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.1.20)

### English

- Repairs the application-image AI Cooling chain so v5 uses the v4 compatibility wrapper that injects Thermal Predictor v3.x.
- Packages the Thermal Predictor module explicitly and protects the wiring with a CI regression test.
- Adds a 24-hour Thermal Predictor graph with actual CPU temperature plus +30/+60/+120 s forecasts.
- Keeps the predictor strictly `observe_only`; physical PWM authority is unchanged.
- Avoids forced duplicate Recorder writes to preserve Home Assistant performance.
- No Raspberry Pi host reboot is required. The application restarts as part of the update. Restart Home Assistant Core after updating the HACS integration.

**HACS**

- This maintenance release keeps HACS integration version parity with SBC5 Control Center 3.1.20.
- No integration polling or control behavior changes.
- Companion application 3.1.20 fixes the AI Cooling runtime layer chain so Thermal Predictor updates are not bypassed.
- Dashboard history improvements are delivered by the application package.
- Restart Home Assistant Core after updating the HACS integration.

### Polski

- Naprawia łańcuch AI Cooling w obrazie aplikacji, tak aby v5 korzystało z wrappera v4 wstrzykującego Thermal Predictor v3.x.
- Jawnie pakuje moduł Thermal Predictora i zabezpiecza ścieżkę testem regresyjnym CI.
- Dodaje 24-godzinny wykres Thermal Predictora: rzeczywista temperatura CPU oraz prognozy +30/+60/+120 s.
- Predictor nadal działa wyłącznie jako `observe_only`; fizyczne sterowanie PWM pozostaje bez zmian.
- Nie wymusza duplikowania identycznych stanów w Recorderze, dzięki czemu nie zwiększa obciążenia Home Assistanta.
- Pełny restart Raspberry Pi nie jest wymagany. Aplikacja restartuje się w ramach aktualizacji. Po aktualizacji integracji HACS należy zrestartować Home Assistant Core.

**HACS**

- To wydanie techniczne utrzymuje zgodność wersji integracji HACS z SBC5 Control Center 3.1.20.
- Bez zmian w sposobie odpytywania i sterowania przez integrację.
- Aplikacja 3.1.20 naprawia łańcuch warstw runtime AI Cooling, aby aktualizacje Thermal Predictora nie były pomijane.
- Ulepszenia wykresów historii są dostarczane przez pakiet aplikacji.
- Po aktualizacji integracji HACS należy zrestartować Home Assistant Core.

## 3.1.19

**Stable** · 2026-10-29 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.1.19) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.1.19)

### English

- Forecasts at +30/+60/+120 seconds are now scored against the temperature at the exact due timestamp using bounded interpolation between telemetry samples.
- The context guard evaluates the entire forecast path, catching transient workload/PWM/target shifts even when the endpoint returns to its original state.
- Thermal trend estimation uses a robust median pairwise slope, reducing sensitivity to isolated sensor spikes.
- Existing compatible v3 calibration is preserved; the pending v3 queue is intentionally reset because validation semantics changed.
- Diagnostics now separate model-quality samples from condition/sampling rejections and expose per-horizon accuracy targets.
- Thermal Predictor v3.1 remains `observe_only` and reports `control_output_enabled=false`. Adaptive PWM, AI Cooling, Sign Guard, slew limits and emergency behavior retain physical fan-control authority.
- No Raspberry Pi host reboot is required. The application is restarted normally by the update process. If the HACS integration is updated separately, restart Home Assistant Core so the new integration version is loaded.

**HACS**

- Synchronizes the HACS integration version with SBC5 Control Center App/runtime 3.1.19.
- Keeps the existing Home Assistant entities, coordinator behavior and polling cadence unchanged.
- Exposes the 3.1.19 runtime telemetry produced by Thermal Predictor v3.1 without adding any new control loop in the integration.
- Thermal Predictor v3.1 is implemented by the SBC5 Control Center App/runtime. It validates +30/+60/+120 s forecasts at their exact due timestamps, adds path-aware context rejection and a robust thermal slope estimator. The predictor remains observe-only and has no physical PWM authority.
- A Home Assistant Core restart is recommended after updating the HACS integration. A Raspberry Pi host reboot is not required for this integration update.

### Polski

- Prognozy +30/+60/+120 s są oceniane względem temperatury dokładnie w czasie zapadalności, wyznaczanej przez ograniczoną interpolację pomiędzy próbkami telemetrii.
- Guard kontekstu analizuje całą ścieżkę prognozy i wykrywa chwilowe zmiany obciążenia/PWM/celu nawet wtedy, gdy końcowy stan wrócił do wartości początkowych.
- Trend termiczny wykorzystuje odporną medianę nachyleń par punktów, dzięki czemu pojedynczy skok czujnika ma znacznie mniejszy wpływ na prognozę.
- Zgodna kalibracja v3 jest zachowywana; oczekująca kolejka v3 jest celowo resetowana, ponieważ zmieniła się semantyka walidacji.
- Diagnostyka oddziela próbki jakości modelu od odrzuceń spowodowanych zmianą warunków lub próbkowaniem oraz pokazuje cele dokładności dla poszczególnych horyzontów.
- Thermal Predictor v3.1 nadal działa jako `observe_only` i raportuje `control_output_enabled=false`. Fizyczne sterowanie wentylatorem pozostaje po stronie Adaptive PWM, AI Cooling, Sign Guard, ograniczeń slew oraz zabezpieczeń awaryjnych.
- Pełny restart hosta Raspberry Pi nie jest wymagany. Aplikacja jest standardowo restartowana przez proces aktualizacji. Po osobnej aktualizacji integracji HACS należy zrestartować Home Assistant Core, aby wczytał nową wersję integracji.

**HACS**

- Zsynchronizowano wersję integracji HACS z aplikacją/runtime SBC5 Control Center 3.1.19.
- Zachowano dotychczasowe encje Home Assistant, działanie koordynatora i częstotliwość odpytywania.
- Integracja udostępnia telemetrię runtime 3.1.19 generowaną przez Thermal Predictor v3.1 bez dodawania nowej pętli sterującej.
- Thermal Predictor v3.1 działa po stronie aplikacji/runtime SBC5 Control Center. Waliduje prognozy +30/+60/+120 s dokładnie dla czasu ich zapadalności, dodaje ścieżkową walidację kontekstu oraz odporny estymator trendu termicznego. Predyktor pozostaje w trybie observe-only i nie steruje fizycznym PWM.
- Po aktualizacji integracji HACS zalecany jest restart Home Assistant Core. Restart hosta Raspberry Pi nie jest wymagany dla tej aktualizacji integracji.

## 3.1.18

**Stable** · 2026-10-29 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.1.18) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.1.18)

### English

- Persist Ethernet EEE choices across host reboots and correct userspace-managed custom1 fan profile status.
- Persist Ethernet EEE settings in a dedicated /data state so Supervisor-restored defaults cannot revert EEE after host reboot.
- Report custom1 + runtime custom + 1% grid + Adaptive PWM as active_runtime_managed instead of a false pending_host_reboot.
- Report actual Ethernet guard startup state and relay guard logs to the main App log while retaining the dedicated guard log.
- Keep Ethernet monitoring file-based and event-light; no additional Home Assistant network polling is introduced.
- No restart is required.

**HACS**

- Aligns the HACS integration version with SBC5 Control Center App 3.1.18.
- Keeps `SBC5 Ethernet Health`, `SBC5 Ethernet Link Flaps` and `SBC5 Ethernet EEE Status` entity compatibility unchanged from 3.1.17.
- Companion App 3.1.18 fixes persistent Ethernet EEE state across host reboots and the false custom1 `pending_host_reboot` status.
- No additional Home Assistant network polling is introduced.

### Polski

- Utrwalono wybór Ethernet EEE po restartach hosta i poprawiono status profilu custom1 zarządzanego przez Adaptive PWM.
- Zapisano ustawienia Ethernet EEE w osobnym trwałym stanie /data, dzięki czemu domyślne opcje odtworzone przez Supervisor nie cofają EEE po restarcie hosta.
- Dla custom1 + runtime custom + siatki 1% + Adaptive PWM raportowany jest active_runtime_managed zamiast fałszywego pending_host_reboot.
- Start Ethernet Guard pokazuje faktyczny żądany stan, a log guardu trafia także do głównego logu aplikacji przy zachowaniu osobnego logu diagnostycznego.
- Diagnostyka Ethernet pozostaje lekka i plikowa; nie dodano dodatkowego odpytywania sieci przez Home Assistant.
- Restart nie jest wymagany.

**HACS**

- Synchronizuje wersję integracji HACS z aplikacją SBC5 Control Center 3.1.18.
- Zachowuje bez zmian zgodność encji `SBC5 Ethernet Health`, `SBC5 Ethernet Link Flaps` oraz `SBC5 Ethernet EEE Status` względem 3.1.17.
- Aplikacja 3.1.18 naprawia trwałość ustawienia Ethernet EEE po restartach hosta oraz fałszywy status custom1 `pending_host_reboot`.
- Nie dodaje dodatkowego odpytywania sieci przez Home Assistant.

## 3.1.17

**Stable** · 2026-10-29 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.1.17) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.1.17)

### English

- Add Raspberry Pi 5 Ethernet EEE stability control and end0 link-flap diagnostics.
- Add opt-in Energy Efficient Ethernet control with auto and off modes; off writes dtparam=eee=off to a dedicated SBC5-managed boot block.
- Add Ethernet Health, Ethernet Link Flaps and Ethernet EEE Status sensors through the native SBC5 integration.
- App Configuration now exposes Ethernet monitoring, flap window and DEGRADED threshold without changing EEE unless the user explicitly selects off.
- Prevent duplicate SBC5 EEE entries, preserve user-managed EEE settings and refuse conflicting external dtparam=eee=on configuration.
- Ethernet health is sampled from host sysfs by the app guard and relayed through a small JSON state file, avoiding additional Home Assistant network polling.
- No restart is required.

**HACS**

- Adds `SBC5 Ethernet Health`, `SBC5 Ethernet Link Flaps` and `SBC5 Ethernet EEE Status` entities.
- Reads the lightweight Ethernet health state produced by SBC5 Control Center without additional network polling from Home Assistant.
- Keeps the integration version aligned with SBC5 Control Center App 3.1.17.

### Polski

- Dodano kontrolę stabilności Ethernet EEE dla Raspberry Pi 5 oraz diagnostykę zrywania linku end0.
- Dodano opcjonalne sterowanie Energy Efficient Ethernet z trybami auto i off; tryb off zapisuje dtparam=eee=off w osobnym bloku zarządzanym przez SBC5.
- Dodano sensory Ethernet Health, Ethernet Link Flaps oraz Ethernet EEE Status w natywnej integracji SBC5.
- Konfiguracja aplikacji udostępnia monitorowanie Ethernet, okno flappingu i próg DEGRADED bez zmiany EEE, dopóki użytkownik jawnie nie wybierze off.
- Zapobiegnięto duplikowaniu wpisów EEE, zachowano ręczne ustawienia użytkownika i dodano odmowę zapisu przy konflikcie z zewnętrznym dtparam=eee=on.
- Stan Ethernet jest próbkowany z hostowego sysfs przez lekki guard aplikacji i przekazywany małym plikiem JSON, bez dodatkowego odpytywania sieci przez Home Assistant.
- Restart nie jest wymagany.

**HACS**

- Dodaje encje `SBC5 Ethernet Health`, `SBC5 Ethernet Link Flaps` oraz `SBC5 Ethernet EEE Status`.
- Odczytuje lekki stan diagnostyczny Ethernet generowany przez SBC5 Control Center bez dodatkowego odpytywania sieci przez Home Assistant.
- Zachowuje zgodność wersji z aplikacją SBC5 Control Center 3.1.17.

## 3.1.16

**Stable** · 2026-10-29 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.1.16) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.1.16)

### English

- Introduce Thermal Predictor v3 with regime-aware dual-slope forecasting and context-safe online calibration.
- Thermal Predictor v3 with separate fast and slow temperature trends that persist across workload bucket changes.
- Per-bucket and per-horizon calibration for LOW, MEDIUM and HIGH operating regimes.
- Forecasts now account for CPU workload context, physical PWM state and recent context deltas instead of relying mainly on one temperature slope.
- Quality scoring weights +30 s and +60 s forecasts more strongly while still tracking +120 s accuracy separately.
- Prevented workload-bucket transitions from erasing the thermal trend history used by the predictor.
- Context-shift guard prevents abrupt CPU/PWM changes from contaminating predictor bias and MAE calibration.
- Thermal Predictor v3 remains observe-only and adds no new polling loop or physical PWM authority.
- No restart is required.

**HACS**

- This release keeps the HACS integration aligned with SBC5 Control Center App/runtime 3.1.16.
- Version metadata is synchronized with App/runtime 3.1.16.
- No sensor, coordinator or polling cadence changes are introduced by this integration release.
- App/runtime 3.1.16 introduces Thermal Predictor v3 with regime-aware dual-slope forecasting, per-bucket/per-horizon calibration and context-shift guards.
- Thermal Predictor v3 remains observe-only and does not take physical PWM control authority from Adaptive PWM.
- The integration continues to expose the existing SBC5 relay/runtime data to Home Assistant without additional polling.
- No Raspberry Pi host restart is required. Restart Home Assistant after the HACS update so Core loads integration 3.1.16.

### Polski

- Wprowadzono Thermal Predictor v3 z predykcją zależną od reżimu pracy, dwoma trendami temperatury i bezpieczną kalibracją kontekstową.
- Thermal Predictor v3 z osobnym szybkim i wolnym trendem temperatury, zachowywanym przy zmianach bucketów obciążenia.
- Kalibrację per bucket i per horyzont dla reżimów LOW, MEDIUM i HIGH.
- Prognozy uwzględniają teraz kontekst obciążenia CPU, fizyczny PWM i ostatnie zmiany kontekstu zamiast opierać się głównie na jednym trendzie temperatury.
- Ocena jakości mocniej uwzględnia prognozy +30 s i +60 s, zachowując osobne monitorowanie dokładności +120 s.
- Zmiana bucketu obciążenia nie zeruje już historii trendu temperatury używanej przez Predictor.
- Context-shift guard zapobiega zanieczyszczaniu kalibracji bias/MAE przez nagłe zmiany obciążenia CPU lub PWM.
- Thermal Predictor v3 pozostaje w trybie observe-only, bez nowej pętli pollingu i bez wpływu na fizyczne sterowanie PWM.
- Restart nie jest wymagany.

**HACS**

- To wydanie synchronizuje integrację HACS z SBC5 Control Center App/runtime 3.1.16.
- Metadane wersji zostały wyrównane z App/runtime 3.1.16.
- To wydanie integracji nie zmienia sensorów, koordynatora ani częstotliwości pollingu.
- App/runtime 3.1.16 wprowadza Thermal Predictor v3 z predykcją zależną od reżimu pracy, dwoma trendami temperatury, kalibracją per bucket/per horyzont i zabezpieczeniem context-shift.
- Thermal Predictor v3 pozostaje observe-only i nie przejmuje fizycznego sterowania PWM od Adaptive PWM.
- Integracja nadal udostępnia istniejące dane relay/runtime SBC5 do Home Assistant bez dodatkowego pollingu.
- Restart hosta Raspberry Pi nie jest wymagany. Po aktualizacji przez HACS uruchom ponownie Home Assistant, aby Core wczytał integrację 3.1.16.

## 3.1.15

**Stable** · 2026-10-28 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.1.15) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.1.15)

### English

- Fix sparse-bucket AI diagnostics in Card UI without changing cooling control or learning.
- Transient learning c/n/s diagnostics are shown on a separate readable line in the AI prediction tile.
- Card UI no longer substitutes effective/general confidence for direct confidence when a bucket has zero qualified samples.
- Direct PWM prediction now renders as an em dash when no direct model prediction exists.
- No restart is required.

**HACS**

- This release keeps the HACS integration aligned with SBC5 Control Center 3.1.15.
- Version metadata is synchronized with App/runtime 3.1.15.
- No sensor, coordinator or polling cadence changes are introduced by this integration release.
- App/runtime 3.1.15 fixes Card UI diagnostics for sparse AI workload buckets: direct confidence is no longer substituted with effective/general confidence, and missing direct PWM prediction is rendered explicitly as unavailable.
- The integration continues to expose the existing SBC5 relay/runtime data to Home Assistant without additional polling.
- No Raspberry Pi host restart is required by this integration release. Restart Home Assistant after the HACS update so Core loads integration 3.1.15.

### Polski

- Naprawiono diagnostykę AI dla rzadkich bucketów w Card UI bez zmian sterowania chłodzeniem ani uczenia.
- Diagnostyka transient learning c/n/s jest wyświetlana w osobnej czytelnej linii kafelka predykcji AI.
- Card UI nie podstawia już pewności effective/ogólnej jako direct, gdy bucket ma zero próbek jakościowych.
- Predykcja PWM direct jest teraz wyświetlana jako myślnik, gdy bezpośredni model nie ma predykcji.
- Restart nie jest wymagany.

**HACS**

- To wydanie synchronizuje integrację HACS z SBC5 Control Center 3.1.15.
- Metadane wersji zostały wyrównane z App/runtime 3.1.15.
- To wydanie integracji nie zmienia sensorów, koordynatora ani częstotliwości pollingu.
- App/runtime 3.1.15 naprawia diagnostykę Card UI dla rzadkich bucketów AI: pewność direct nie jest już zastępowana wartością effective/ogólną, a brak bezpośredniej predykcji PWM jest jednoznacznie prezentowany jako niedostępny.
- Integracja nadal udostępnia istniejące dane relay/runtime SBC5 do Home Assistant bez dodatkowego pollingu.
- Restart hosta Raspberry Pi nie jest wymagany. Po aktualizacji przez HACS uruchom ponownie Home Assistant, aby Core wczytał integrację 3.1.15.

## 3.1.14

**Stable** · 2026-10-28 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.1.14) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.1.14)

### English

- Fix Active Cooler custom overlay reconciliation after HAOS A/B slot switches.
- Validate rpi5-custom1.dtbo in the currently booted HAOS RAUC slot instead of accepting a stale copy from any slot.
- Automatically rebuild the custom fan overlay when the active slot is missing it after an HAOS update.
- No new polling loop; active-slot detection runs only during existing startup reconciliation.
- A full Raspberry Pi 5 host restart is required after installation/update.

**HACS**

- This release keeps the HACS integration version aligned with SBC5 Control Center 3.1.14.
- No sensor, coordinator or polling behavior changes.
- SBC5 Control Center 3.1.14 fixes Active Cooler `custom1` overlay reconciliation after Home Assistant OS A/B RAUC slot switches.
- The App now validates the custom DTBO in the currently booted HAOS slot and repairs a missing active-slot overlay instead of accepting a stale copy from another slot.
- The integration continues to expose the existing relay/runtime data to Home Assistant without additional polling.
- The integration itself does not require a Raspberry Pi host restart; the companion App 3.1.14 requires one full host restart after it repairs the boot overlay so firmware can load it.

### Polski

- Naprawa aktywacji niestandardowego profilu Active Cooler po przełączeniu slotu A/B przez HAOS.
- Walidacja rpi5-custom1.dtbo dotyczy teraz aktualnie uruchomionego slotu RAUC HAOS, a nie dowolnej starej kopii z innego slotu.
- Automatyczna odbudowa nakładki profilu wentylatora, gdy aktywny slot nie ma jej po aktualizacji HAOS.
- Bez nowej pętli odpytywania; wykrywanie aktywnego slotu działa wyłącznie w istniejącej fazie uzgadniania przy starcie.
- Po instalacji/aktualizacji wymagany jest pełny restart hosta Raspberry Pi 5.

**HACS**

- To wydanie synchronizuje wersję integracji HACS z SBC5 Control Center 3.1.14.
- Brak zmian w sensorach, koordynatorze i częstotliwości pollingu.
- SBC5 Control Center 3.1.14 naprawia uzgadnianie nakładki `custom1` Active Cooler po przełączeniu slotu A/B RAUC przez Home Assistant OS.
- Aplikacja sprawdza teraz DTBO w aktualnie uruchomionym slocie HAOS i naprawia brak nakładki w aktywnym slocie zamiast akceptować starą kopię z innego slotu.
- Integracja nadal udostępnia istniejące dane relay/runtime do Home Assistant bez dodatkowego pollingu.
- Sama integracja nie wymaga restartu hosta Raspberry Pi; aplikacja towarzysząca 3.1.14 wymaga jednego pełnego restartu hosta po naprawie nakładki boot, aby firmware ją wczytał.

## 3.1.13

**Stable** · 2026-10-28 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.1.13) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.1.13)

### English

- AI diagnostics hardening: sparse buckets now report direct confidence strictly from qualified evidence while transient/global/effective learning remains unchanged.
- No restart is required.

**HACS**

- This release keeps the HACS integration version aligned with SBC5 Control Center 3.1.13.
- No sensor, coordinator or polling behavior changes.
- SBC5 Control Center 3.1.13 hardens AI Cooling diagnostics so sparse workload buckets report direct confidence only from qualified direct evidence.
- Global, effective and transient learning remain unchanged in the App/runtime.
- The integration continues to expose the existing relay/runtime data to Home Assistant without additional polling.
- No Raspberry Pi host restart is required by this integration release.

### Polski

- Utwardzenie diagnostyki AI: sparse buckety pokazują direct confidence wyłącznie z próbek jakościowych, bez zmian w uczeniu transient/global/effective i sterowaniu chłodzeniem.
- Restart nie jest wymagany.

**HACS**

- To wydanie synchronizuje wersję integracji HACS z SBC5 Control Center 3.1.13.
- Brak zmian w sensorach, koordynatorze i częstotliwości pollingu.
- SBC5 Control Center 3.1.13 utwardza diagnostykę AI Cooling: rzadkie buckety pokazują direct confidence wyłącznie na podstawie kwalifikowanych danych bezpośrednich.
- Uczenie global, effective i transient w App/runtime pozostaje bez zmian.
- Integracja nadal udostępnia istniejące dane relay/runtime do Home Assistant bez dodatkowego pollingu.
- To wydanie integracji nie wymaga restartu hosta Raspberry Pi.

## 3.1.12

**Stable** · 2026-10-28 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.1.12) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.1.12)

### English

- Expose AI Cooling v5.1 transient-learning evidence through the existing transfer diagnostics path without changing cooling behavior or adding polling.
- Expose transient confidence, sample count and support in the existing transfer_source telemetry token so medium/high burst learning is visible end to end.
- Keep the existing 22-field evaluator ABI intact; no run_legacy parser expansion or new telemetry loop is required.
- No additional polling, Home Assistant REST reads or control-loop work is introduced.
- No restart is required.

**HACS**

- This release keeps the HACS integration version aligned with SBC5 Control Center 3.1.12.
- No sensor, coordinator or polling behavior changes.
- SBC5 Control Center 3.1.12 exposes AI Cooling v5.1 transient confidence, sample count and support through the existing transfer diagnostics path.
- The integration continues to expose the existing relay/runtime data to Home Assistant without additional polling.
- No Raspberry Pi host restart is required by this integration release.

### Polski

- Udostępnia diagnostykę uczenia transient AI Cooling v5.1 przez istniejącą ścieżkę transferu bez zmiany sterowania chłodzeniem i bez dodatkowego pollingu.
- Udostępniono pewność transient, liczbę próbek i support w istniejącym tokenie transfer_source, dzięki czemu uczenie z krótkich obciążeń medium/high jest widoczne end-to-end.
- Zachowano istniejące 22-polowe ABI ewaluatora; nie rozszerzano parsera run_legacy ani nie dodawano nowej pętli telemetrii.
- Nie dodano pollingu, odczytów REST Home Assistant ani dodatkowej pracy w pętli sterowania.
- Restart nie jest wymagany.

**HACS**

- To wydanie synchronizuje wersję integracji HACS z SBC5 Control Center 3.1.12.
- Brak zmian w sensorach, koordynatorze i częstotliwości pollingu.
- SBC5 Control Center 3.1.12 udostępnia pewność transient, liczbę próbek i support AI Cooling v5.1 przez istniejącą ścieżkę diagnostyki transferu.
- Integracja nadal udostępnia istniejące dane relay/runtime do Home Assistant bez dodatkowego pollingu.
- To wydanie integracji nie wymaga restartu hosta Raspberry Pi.

## 3.1.11

**Stable** · 2026-10-28 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.1.11) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.1.11)

### English

- AI Cooling v5.1 learns bounded transient thermal evidence from short medium/high workload bursts without changing steady-state PWM predictions.
- AI Cooling v5.1 transient-response learning for short medium/high workload bursts.
- Dynamic evidence raises transfer confidence only; it does not increment qualified counters or directly alter steady-state PWM prediction.
- Medium/high bursts rejected by the quasi-steady v4 qualifier can now contribute bounded learning evidence instead of being discarded completely.
- No new polling loop; v5.1 runs inside the existing 10-second AI evaluator.
- No restart is required.

**HACS**

- This release keeps the HACS integration version aligned with SBC5 Control Center 3.1.11.
- No sensor, coordinator or polling behavior changes.
- AI Cooling v5.1 transient-response learning runs in the SBC5 application runtime.
- The integration continues to expose the existing relay/runtime data to Home Assistant.
- No Raspberry Pi host restart is required by this integration release.

### Polski

- AI Cooling v5.1 uczy się ograniczonych dowodów dynamicznej odpowiedzi cieplnej z krótkich obciążeń medium/high bez zmiany predykcji steady-state PWM.
- AI Cooling v5.1 z uczeniem odpowiedzi przejściowej dla krótkich obciążeń medium/high.
- Dowody dynamiczne zwiększają wyłącznie pewność transferu; nie zwiększają liczników qualified i nie zmieniają bezpośrednio predykcji steady-state PWM.
- Krótkie obciążenia medium/high odrzucone przez kwalifikator quasi-steady v4 mogą teraz wnosić ograniczony sygnał uczący zamiast być całkowicie pomijane.
- Brak nowej pętli pollingu; v5.1 działa wewnątrz istniejącego ewaluatora AI co 10 s.
- Restart nie jest wymagany.

**HACS**

- To wydanie synchronizuje wersję integracji HACS z SBC5 Control Center 3.1.11.
- Brak zmian w sensorach, koordynatorze i częstotliwości pollingu.
- AI Cooling v5.1 z uczeniem odpowiedzi przejściowej działa w runtime aplikacji SBC5.
- Integracja nadal udostępnia do Home Assistant istniejące dane relay/runtime.
- To wydanie integracji nie wymaga restartu hosta Raspberry Pi.

## 3.1.10

**Stable** · 2026-10-28 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.1.10) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.1.10)

### English

- Expose AI Cooling v5 hierarchical direct/global/effective diagnostics and reduce duplicate Restart Manager cleanup noise without changing cooling control.
- Expose direct, global and effective AI confidence/prediction plus transfer source and effective coverage in runtime logs and dashboard telemetry.
- AI v5 observability reuses the existing evaluator TSV and adds no extra polling or per-cycle JSON parsing.
- Log completed Repairs cleanup only when a native Repair marker actually existed.
- No new polling loop; observability fields travel in the existing 10-second AI evaluator result.
- No restart is required.

**HACS**

- Aligns the HACS integration version with SBC5 Control Center App/runtime 3.1.10.
- App/runtime 3.1.10 exposes AI Cooling v5 direct, global and effective confidence/prediction, transfer source and effective model coverage through the existing AI runtime relay and dashboard.
- Preserves the HACS Restart Manager handoff and duplicate-Repair suppression introduced in 3.1.9.
- Existing integration entities, coordinator behavior and polling cadence are unchanged.
- No new polling loop and no physical PWM ownership changes.
- Update through HACS. Restart Home Assistant only if HACS requests it. No Raspberry Pi host reboot is required by this integration update.

### Polski

- Pełna obserwowalność AI Cooling v5 direct/global/effective oraz ograniczenie powtarzających się logów czyszczenia Restart Managera bez zmian w sterowaniu chłodzeniem.
- Udostępniono bezpośrednią, globalną i efektywną pewność/predykcję AI, źródło transferu i efektywne pokrycie w logach runtime oraz na karcie.
- Diagnostyka AI v5 wykorzystuje istniejący TSV ewaluatora bez dodatkowego pollingu i bez dodatkowego parsowania JSON w każdym cyklu.
- Log czyszczenia zakończonego Repairs pojawia się tylko wtedy, gdy faktycznie istniał marker natywnego Repair.
- Bez nowej pętli pollingu; pola observability są przekazywane w istniejącym wyniku ewaluatora AI co 10 s.
- Restart nie jest wymagany.

**HACS**

- Wyrównuje wersję integracji HACS z aplikacją/runtime SBC5 Control Center 3.1.10.
- App/runtime 3.1.10 udostępnia przez istniejący relay AI i dashboard bezpośrednią, globalną i efektywną pewność/predykcję AI Cooling v5, źródło transferu oraz efektywne pokrycie modelu.
- Zachowuje handoff Restart Managera z HACS i ochronę przed zduplikowanym Repair wprowadzoną w 3.1.9.
- Istniejące encje integracji, zachowanie koordynatora i częstotliwość pollingu pozostają bez zmian.
- Bez nowej pętli pollingu i bez zmian własności fizycznego PWM.
- Aktualizuj przez HACS. Uruchom ponownie Home Assistant tylko wtedy, gdy HACS tego zażąda. Ta aktualizacja integracji nie wymaga restartu hosta Raspberry Pi.

## 3.1.9

**Stable** · 2026-10-28 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.1.9) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.1.9)

### English

- Fix Restart Manager startup race and duplicate HACS restart repairs while keeping AI Cooling v5 unchanged.
- Refresh Adaptive PWM startup diagnostics to show +8 pp thermal-fast, +12 pp thermal-critical and -5 pp fast-down limits.
- Distinguish a package already synchronized on disk from an older package version still loaded by Home Assistant Core.
- Suppress the duplicate SBC5 native Repair when HACS already owns and has installed the matching bridge version.
- No new polling loop; restart ownership checks only reuse existing startup/restart evaluation.
- No restart is required.

**HACS**

- Aligns the HACS integration version with SBC5 Control Center App/runtime 3.1.9.
- Allows the App/runtime Restart Manager to recognize that HACS already owns and has installed the current bridge version.
- Prevents a second duplicate SBC5 restart Repair while Home Assistant Core is still reloading the matching package.
- Existing entities, coordinator behavior, AI Cooling telemetry, Thermal Predictor telemetry and polling cadence are unchanged.
- The integration does not take ownership of physical PWM control and adds no new polling loop.
- Update through HACS. Restart Home Assistant only if HACS requests it. No Raspberry Pi host reboot is required by this integration update.

### Polski

- Naprawa wyścigu Restart Managera przy starcie i podwójnych zgłoszeń restartu HACS bez zmian w AI Cooling v5.
- Zaktualizowano diagnostykę startową Adaptive PWM: +8 pp thermal-fast, +12 pp thermal-critical i -5 pp fast-down.
- Rozróżniono package już zsynchronizowany na dysku od starszej wersji nadal załadowanej w Home Assistant Core.
- Usunięto podwójny Repair SBC5, gdy HACS zarządza integracją i ma już zainstalowaną zgodną wersję bridge.
- Bez nowej pętli pollingu; sprawdzenie własności restartu wykorzystuje istniejącą ścieżkę startową/Restart Managera.
- Restart nie jest wymagany.

**HACS**

- Wyrównuje wersję integracji HACS z aplikacją/runtime SBC5 Control Center 3.1.9.
- Pozwala Restart Managerowi App/runtime rozpoznać, że HACS już zarządza i ma zainstalowaną bieżącą wersję bridge.
- Zapobiega tworzeniu drugiego, zduplikowanego Repair SBC5 w czasie, gdy Home Assistant Core przeładowuje zgodny package.
- Istniejące encje, zachowanie koordynatora, telemetria AI Cooling, telemetria Thermal Predictor i częstotliwość pollingu pozostają bez zmian.
- Integracja nie przejmuje fizycznego sterowania PWM i nie dodaje nowej pętli pollingu.
- Aktualizuj przez HACS. Uruchom ponownie Home Assistant tylko wtedy, gdy HACS tego zażąda. Ta aktualizacja integracji nie wymaga restartu hosta Raspberry Pi.

## 3.1.8

**Stable** · 2026-10-28 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.1.8) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.1.8)

### English

- Introduce AI Cooling v5 hierarchical continuous learning for transferable medium/high workload modeling without requiring long sustained CPU load.
- Added a hierarchical global cooling model above the proven bucket-aware v4 learner, with continuous CPU-load anchors and conservative knowledge transfer between workload ranges.
- Added direct, global and effective confidence surfaces so sparse medium/high buckets no longer appear as having no usable model.
- Short real-world workload bursts can contribute bounded low-weight evidence to the global model; fully qualified v4 samples retain the strongest learning weight.
- Mature direct bucket models remain authoritative; hierarchical assist is used only when direct bucket evidence is sparse and all existing Adaptive PWM sign/safety limits still apply.
- No additional polling loop was introduced; v5 runs inside the existing AI evaluator cadence and preserves the v4 fail-open fallback.
- No restart is required.

**HACS**

- Aligns the HACS integration with SBC5 Control Center App/runtime 3.1.8.
- App/runtime 3.1.8 introduces AI Cooling v5 hierarchical continuous learning: a global continuous-load model supplements the existing bucket-aware learner so sparse `medium` and `high` workload ranges can reuse transferable evidence.
- Existing durable direct bucket learning is preserved; mature direct models remain authoritative.
- Short real-world CPU bursts can contribute bounded low-weight evidence without requiring long synthetic sustained load.
- Existing AI Thermal Predictor, MAE/quality and Shadow Assist telemetry remain available through the current coordinator.
- The integration adds no new polling loop and does not take ownership of physical PWM control.
- Update the integration through HACS. Restart Home Assistant only if HACS requests it. A Raspberry Pi host reboot is not required by this integration update.

### Polski

- Wprowadza AI Cooling v5 z hierarchicznym ciągłym uczeniem, aby modelować medium/high bez wymagania długotrwałego obciążenia CPU.
- Dodano hierarchiczny globalny model chłodzenia nad sprawdzonym learnerem v4, z ciągłymi anchorami obciążenia CPU i konserwatywnym transferem wiedzy między zakresami obciążenia.
- Dodano osobne wskaźniki direct, global i effective confidence, dzięki czemu rzadkie buckety medium/high nie są już traktowane jak całkowity brak modelu.
- Krótkie rzeczywiste skoki obciążenia mogą wnosić ograniczone dane o małej wadze do modelu globalnego; w pełni zakwalifikowane próbki v4 zachowują najwyższą wagę uczenia.
- Dojrzałe bezpośrednie modele bucketów pozostają nadrzędne; hierarchiczny assist jest używany tylko przy małej liczbie danych lokalnych, z zachowaniem istniejących ograniczeń kierunku i bezpieczeństwa Adaptive PWM.
- Nie dodano nowej pętli pollingu; v5 działa w istniejącym cyklu ewaluatora AI i zachowuje fail-open fallback do v4.
- Restart nie jest wymagany.

**HACS**

- Wyrównuje integrację HACS z aplikacją/runtime SBC5 Control Center 3.1.8.
- App/runtime 3.1.8 wprowadza AI Cooling v5 z hierarchicznym ciągłym uczeniem: globalny model ciągłego obciążenia uzupełnia dotychczasowy learner bucket-aware, dzięki czemu rzadkie zakresy `medium` i `high` mogą korzystać z transferu wiedzy.
- Dotychczasowe trwałe uczenie bezpośrednie bucketów jest zachowane; dojrzałe modele lokalne pozostają nadrzędne.
- Krótkie rzeczywiste skoki CPU mogą wnosić dane o ograniczonej wadze bez potrzeby długiego sztucznego obciążania procesora.
- Istniejące dane AI Thermal Predictor, MAE/jakości i Shadow Assist pozostają dostępne przez obecny koordynator.
- Integracja nie dodaje nowej pętli pollingu i nie przejmuje fizycznego sterowania PWM.
- Aktualizuj integrację przez HACS. Uruchom ponownie Home Assistant tylko wtedy, gdy HACS tego zażąda. Ta aktualizacja integracji nie wymaga restartu hosta Raspberry Pi.

## 3.1.7

**Stable** · 2026-10-27 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.1.7) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.1.7)

### English

- Improve AI Cooling learning for medium/high workloads and accelerate safe fan response during large thermal excursions.
- AI Cooling qualification is bucket-aware: bucket transitions reset only short stability windows while learned bins, counters and confidence remain preserved.
- Medium/high use workload-specific temperature, slope and PWM quality limits while idle/low retain the stricter steady-state gates.
- Adaptive PWM adds an upward-only thermal fast path: up to +8 pp per cycle from target+5C and +12 pp per cycle from target+7C; downward slew is unchanged.
- Prevent low-load qualification history from contaminating medium/high windows, which could leave higher workload buckets with observations but zero qualified samples.
- Restart Manager cards now identify whether a pending restart comes from CPU/OC, GPU, cooling/Device Tree, boot configuration, the current update, or an earlier independent request.
- No new polling loop is added; bucket-aware qualification reuses the existing 10-second AI evaluator and preserves the current durable checkpoint cadence.
- No restart is required.

**HACS**

- Aligns the HACS integration with SBC5 Control Center App/runtime 3.1.7.
- App/runtime 3.1.7 uses bucket-aware AI Cooling qualification so medium/high workloads can accumulate qualified learning samples without inheriting stale low-load qualification windows.
- App/runtime 3.1.7 includes the upward-only Adaptive PWM thermal fast path: up to +8 pp/cycle from target +5°C and +12 pp/cycle from target +7°C.
- Existing AI Thermal Predictor forecasts, MAE/quality diagnostics and Shadow Assist telemetry remain available through the same coordinator.
- The integration adds no new polling loop and does not take ownership of physical PWM control.
- Update the integration through HACS. Restart Home Assistant only if HACS requests it. A Raspberry Pi host reboot is not required by this integration update.

### Polski

- Poprawa uczenia AI Cooling dla obciążeń medium/high oraz szybsza, bezpieczna reakcja wentylatora przy dużym odchyleniu temperatury.
- Kwalifikacja AI Cooling jest zależna od bucketa: przejście między bucketami zeruje wyłącznie krótkie okna stabilności, a wyuczone biny, liczniki i confidence pozostają zachowane.
- Medium/high używają limitów jakości temperatury, trendu i PWM dopasowanych do obciążenia, a idle/low zachowują bardziej rygorystyczne kryteria stanu ustalonego.
- Adaptive PWM otrzymuje thermal fast path wyłącznie w górę: do +8 pp/cykl od target+5C i +12 pp/cykl od target+7C; tempo zmniejszania PWM pozostaje bez zmian.
- Usunięto wpływ historii kwalifikacji z niskiego obciążenia na okna medium/high, który mógł pozostawiać wyższe buckety z obserwacjami, ale bez próbek jakościowych.
- Karty Restart Managera wskazują, czy oczekujący restart pochodzi z CPU/OC, GPU, chłodzenia/Device Tree, konfiguracji boot, bieżącej aktualizacji czy wcześniejszego niezależnego żądania.
- Nie dodano nowej pętli pollingowej; kwalifikacja zależna od bucketa wykorzystuje istniejący evaluator AI co 10 s i zachowuje dotychczasową częstotliwość trwałych checkpointów.
- Restart nie jest wymagany.

**HACS**

- Wyrównuje integrację HACS z aplikacją/runtime SBC5 Control Center 3.1.7.
- App/runtime 3.1.7 używa kwalifikacji AI Cooling zależnej od bucketa, dzięki czemu obciążenia medium/high mogą zbierać próbki jakościowe bez dziedziczenia starych okien kwalifikacji z low.
- App/runtime 3.1.7 zawiera thermal fast path Adaptive PWM wyłącznie w górę: do +8 pp/cykl od target +5°C i +12 pp/cykl od target +7°C.
- Istniejące prognozy AI Thermal Predictor, diagnostyka MAE/jakości oraz telemetria Shadow Assist pozostają dostępne przez ten sam koordynator.
- Integracja nie dodaje nowej pętli pollingu i nie przejmuje fizycznego sterowania PWM.
- Aktualizuj integrację przez HACS. Uruchom ponownie Home Assistant tylko wtedy, gdy HACS tego zażąda. Ta aktualizacja integracji nie wymaga restartu hosta Raspberry Pi.

## 3.1.6

**Stable** · 2026-10-27 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.1.6) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.1.6)

### English

- Improve AI Thermal Predictor accuracy with closed-loop target anchoring and online per-horizon bias calibration while keeping Shadow Assist observe-only.
- Thermal Predictor v2 uses horizon-specific target anchoring and bounded signed online bias calibration for +30/+60/+120 s forecasts.
- Shadow Assist remains telemetry-only with control_output_enabled=false and the existing ±2 pp recommendation limit.
- Archive Predictor v1 quality statistics when migrating to v2 so historical errors cannot distort the new accuracy gate.
- Reuse the existing AI runtime cadence; no new fast polling loop or physical PWM write path is added.
- No restart is required.

**HACS**

- Aligns the HACS integration with SBC5 Control Center App/runtime 3.1.6.
- The App/runtime now uses Thermal Predictor v2 with horizon-specific target anchoring and bounded signed online bias calibration.
- Existing forecast, MAE/quality and Shadow Assist native entities remain available through the same coordinator.
- No new polling loop and no physical PWM control path is added by the integration.
- Shadow Assist remains telemetry-only (`control_output_enabled=false`).
- Update the integration through HACS. Restart Home Assistant only if HACS requests it. A Raspberry Pi host reboot is not required.

### Polski

- Poprawa dokładności AI Thermal Predictor przez uwzględnienie zamkniętej pętli, dociąganie do celu termicznego i korektę błędu online dla każdego horyzontu przy zachowaniu Shadow Assist bez wpływu na PWM.
- Thermal Predictor v2 wykorzystuje zależne od horyzontu dociąganie do celu i ograniczoną znakowaną korektę błędu online dla prognoz +30/+60/+120 s.
- Shadow Assist pozostaje wyłącznie telemetryczny z control_output_enabled=false i dotychczasowym limitem rekomendacji ±2 pp.
- Archiwizacja statystyk jakości Predictora v1 podczas migracji do v2, aby historyczne błędy nie zafałszowały nowej bramki jakości.
- Wykorzystanie istniejącego cyklu AI runtime bez nowej szybkiej pętli odpytywania i bez nowej ścieżki zapisu fizycznego PWM.
- Restart nie jest wymagany.

**HACS**

- Wyrównuje integrację HACS z App/runtime SBC5 Control Center 3.1.6.
- App/runtime używa teraz Thermal Predictor v2 z zależnym od horyzontu dociąganiem do celu i ograniczoną znakowaną korektą błędu online.
- Istniejące natywne encje prognoz, MAE/jakości i Shadow Assist pozostają dostępne przez ten sam koordynator.
- Integracja nie dodaje nowej pętli pollingu ani fizycznej ścieżki sterowania PWM.
- Shadow Assist pozostaje wyłącznie telemetryczny (`control_output_enabled=false`).
- Aktualizuj integrację przez HACS. Uruchom ponownie Home Assistant tylko wtedy, gdy HACS tego zażąda. Restart hosta Raspberry Pi nie jest wymagany.

## 3.1.5

**Stable** · 2026-10-27 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.1.5) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.1.5)

### English

- Add AI Thermal Predictor Shadow Assist to evaluate bounded predictive PWM corrections before control activation.
- Add Thermal Predictor Shadow Assist with hypothetical PWM correction telemetry, activation gate diagnostics and weighted 30/60/120-second thermal forecast.
- Expose native Home Assistant Shadow Assist sensors for suggested delta, hypothetical PWM, gate state, decision reason and weighted forecast.
- Gate future predictive control on automatic mode, good/excellent Predictor quality, confidence >=80%, average MAE <=1.25 C and at least 8 validated forecasts per horizon.
- Bound every Shadow Assist recommendation to +/-2 percentage points and prevent negative prediction corrections while temperature trend is rising.
- Reuse the existing AI evaluator, thermal windows, relay and Home Assistant coordinator; no new polling loop or control write path is added.
- Shadow Assist remains telemetry-only: control_output_enabled=false; Adaptive PWM and AI Cooling remain authoritative and all physical fan writes are unchanged.
- No restart is required.

**HACS**

- Native AI Thermal Predictor Shadow Assist telemetry for App/runtime 3.1.5.
- Suggested PWM delta and hypothetical PWM are bounded diagnostics only; `control_output_enabled=false`.
- Activation gate reports Predictor quality/confidence/MAE/sample readiness through the existing runtime relay.
- No additional polling. Adaptive PWM and AI Cooling remain authoritative.
- Update through HACS; restart Home Assistant only if HACS requests it. No Raspberry Pi host restart.

### Polski

- Dodano AI Thermal Predictor Shadow Assist do oceny ograniczonych korekt predykcyjnych PWM przed aktywacją sterowania.
- Dodano Thermal Predictor Shadow Assist z telemetrią hipotetycznej korekty PWM, diagnostyką bramki aktywacji i ważoną prognozą temperatury 30/60/120 s.
- Udostępniono natywne sensory Home Assistant Shadow Assist: sugerowana delta, hipotetyczny PWM, stan bramki, powód decyzji i prognoza ważona.
- Przyszłe sterowanie predykcyjne jest blokowane do czasu spełnienia warunków: tryb automatyczny, jakość Predictora good/excellent, confidence >=80%, średnie MAE <=1,25 C i co najmniej 8 zweryfikowanych prognoz na każdy horyzont.
- Każda rekomendacja Shadow Assist jest ograniczona do +/-2 pp, a ujemna korekta predykcyjna jest blokowana przy rosnącym trendzie temperatury.
- Wykorzystano istniejący evaluator AI, okna termiczne, relay i koordynator Home Assistant; nie dodano nowej pętli pollingowej ani ścieżki zapisu sterowania.
- Shadow Assist pozostaje wyłącznie telemetrią: control_output_enabled=false; Adaptive PWM i AI Cooling pozostają nadrzędne, a fizyczne zapisy wentylatora nie zostały zmienione.
- Restart nie jest wymagany.

**HACS**

- Natywna telemetria AI Thermal Predictor Shadow Assist dla App/runtime 3.1.5.
- Sugerowana delta PWM i hipotetyczny PWM są wyłącznie ograniczoną diagnostyką; `control_output_enabled=false`.
- Bramka aktywacji raportuje gotowość jakości/confidence/MAE/liczby próbek Predictora przez istniejący relay runtime.
- Bez dodatkowego pollingu. Adaptive PWM i AI Cooling pozostają nadrzędne.
- Aktualizacja przez HACS; restart Home Assistant tylko jeśli HACS tego zażąda. Bez restartu hosta Raspberry Pi.

## 3.1.4

**Stable** · 2026-10-27 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.1.4) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.1.4)

### English

- Fix runtime version/status consistency, reconcile legacy CPU restart markers, and calibrate AI Thermal Predictor confidence to measured error.
- Expose AI Thermal Predictor quality state as a native Home Assistant sensor and on the expanded AI card.
- Reweight AI Thermal Predictor confidence so prediction accuracy contributes 35 percent of the score; MAE around 2-3 C can no longer report confidence above 90 percent.
- Normalize SBC5 Package Version and current runtime version surfaces structurally during every release so stale literals such as 2.8.34 cannot survive future version bumps.
- Reconcile legacy generic restart=host CPU/OC markers only when the marker reason identifies CPU configuration and Boot Verification proves the persisted requested profile is already active.
- Use persistent host telemetry as a Lovelace fallback for platform compatibility and show the known installed version while transient update-state publication resynchronizes after Home Assistant Core restart.
- No new polling loops and no Adaptive PWM or AI Cooling control changes; all fixes reuse existing telemetry, coordinator and runtime paths.
- No restart is required.

**HACS**

- Adds native AI Thermal Predictor quality state alongside the existing forecast/error diagnostics.
- Aligns HACS metadata and current README information with App/runtime 3.1.4.
- No additional polling; the existing 15-second coordinator and AI runtime relay are reused.
- Update SBC5 Control Center App/runtime to 3.1.4 through the Home Assistant Apps Store / configured SBC5 repository.
- Update this companion integration through HACS.
- Restart Home Assistant only when HACS requests it.
- No Raspberry Pi host restart is required.

### Polski

- Naprawa spójności wersji i statusów runtime, uzgadnianie legacy markerów restartu CPU oraz kalibracja confidence AI Thermal Predictor do rzeczywistego błędu.
- Udostępniono stan jakości AI Thermal Predictor jako natywny sensor Home Assistant i na rozwijanej karcie AI.
- Zmieniono wagę confidence AI Thermal Predictor: dokładność predykcji odpowiada za 35 procent wyniku, więc MAE około 2-3 C nie może już generować confidence powyżej 90 procent.
- Każde wydanie strukturalnie normalizuje wersję pakietu SBC5 i bieżące powierzchnie runtime, dzięki czemu stare wartości takie jak 2.8.34 nie mogą przetrwać kolejnych aktualizacji.
- Legacy marker restart=host o ogólnym scope jest zamykany tylko wtedy, gdy powód jednoznacznie wskazuje CPU/OC, a Boot Verification potwierdza zgodność zapisanego żądanego profilu ze stanem aktywnym.
- Karta Lovelace korzysta z trwałej telemetrii hosta jako fallbacku zgodności platformy i pokazuje znaną wersję zainstalowaną podczas ponownej synchronizacji chwilowego statusu aktualizacji po restarcie Home Assistant Core.
- Bez nowych pętli odpytywania i bez zmian sterowania Adaptive PWM ani AI Cooling; poprawki wykorzystują istniejącą telemetrię, koordynator i ścieżki runtime.
- Restart nie jest wymagany.

**HACS**

- Dodaje natywny stan jakości AI Thermal Predictor obok istniejącej diagnostyki prognoz i błędów.
- Wyrównuje metadane HACS i aktualne informacje README z App/runtime 3.1.4.
- Bez dodatkowego odpytywania; wykorzystywany jest istniejący 15-sekundowy koordynator i relay AI runtime.
- App/runtime SBC5 Control Center zaktualizuj do 3.1.4 przez Sklep Apps Home Assistant / skonfigurowane repozytorium SBC5.
- Integrację towarzyszącą aktualizuj przez HACS.
- Home Assistant uruchom ponownie tylko wtedy, gdy HACS tego zażąda.
- Restart hosta Raspberry Pi nie jest wymagany.

## 3.1.3

**Stable** · 2026-10-27 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.1.3) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.1.3)

### English

- Reconcile stale CPU restart markers and add AI Thermal Predictor quality diagnostics.
- Expose Predictor MAE, per-horizon last error, temperature slope, validated-sample count and data age through native Home Assistant sensors and the expanded AI card.
- Expose verified Raspberry Pi host network MAC and interface diagnostics for Device Registry verification.
- Clear stale same-boot CPU-profile restart=host markers only when Boot Verification proves the requested preset is already saved and active; generic boot/config markers remain protected until a real host reboot.
- No new polling loops; diagnostics reuse the existing AI runtime relay and 15-second native coordinator.
- No restart is required.

**HACS**

- Native AI Thermal Predictor quality diagnostics: average MAE, MAE and last error for +30 s/+60 s/+120 s, temperature slope, validated forecasts and data age.
- Explicit physical Raspberry Pi host MAC and interface diagnostics make Device Registry cleanup verifiable.
- No additional high-frequency polling; all diagnostics reuse the existing 15-second coordinator and AI runtime relay.
- Update SBC5 Control Center App/runtime to 3.1.3 through the Home Assistant Apps Store / configured SBC5 repository.
- Update this companion integration through HACS.
- Restart Home Assistant only when HACS requests it.
- No Raspberry Pi host restart is required by this release.

### Polski

- Uzgodnienie osieroconych markerów restartu CPU i rozszerzona diagnostyka jakości AI Thermal Predictor.
- Udostępniono MAE Predictora, ostatni błąd dla każdego horyzontu, trend temperatury, liczbę zweryfikowanych prognoz i wiek danych jako natywne sensory Home Assistant oraz na rozwijanej karcie AI.
- Udostępniono diagnostykę zweryfikowanego fizycznego MAC i interfejsu sieciowego hosta Raspberry Pi do kontroli Device Registry.
- Osierocony marker restart=host profilu CPU jest czyszczony na bieżącym boot tylko wtedy, gdy Boot Verification potwierdzi zapisany i aktywny profil; ogólne markery boot/config nadal wymagają rzeczywistego restartu hosta.
- Bez nowych pętli odpytywania; diagnostyka wykorzystuje istniejący relay AI runtime i 15-sekundowy natywny koordynator.
- Restart nie jest wymagany.

**HACS**

- Natywna diagnostyka jakości AI Thermal Predictor: średnie MAE, MAE i ostatni błąd dla +30 s/+60 s/+120 s, trend temperatury, liczba zweryfikowanych prognoz i wiek danych.
- Jawne dane fizycznego MAC i interfejsu Raspberry Pi pozwalają zweryfikować porządkowanie Device Registry.
- Bez dodatkowego szybkiego odpytywania; cała diagnostyka wykorzystuje istniejący 15-sekundowy koordynator i relay AI runtime.
- App/runtime SBC5 Control Center zaktualizuj do 3.1.3 przez Sklep Apps Home Assistant / skonfigurowane repozytorium SBC5.
- Integrację towarzyszącą aktualizuj przez HACS.
- Home Assistant uruchom ponownie tylko wtedy, gdy HACS tego zażąda.
- To wydanie nie wymaga restartu hosta Raspberry Pi.

## 3.1.2

**Stable** · 2026-10-27 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.1.2) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.1.2)

### English

- Fix AI Thermal Predictor delivery, Lovelace card version synchronization and Raspberry Pi network identity.
- AI Thermal Predictor recorder entities are now owned by the native SBC5 integration and reuse the existing AI runtime relay without an additional polling loop.
- Fixed browser-session Lovelace synchronization so runtime templates normalize Card UI, Update Card and SBC5CC version markers to the installed release.
- Fixed the stale 2.8.34 Update Card marker that caused verification rollback after a successful 3.1.1 update.
- Raspberry Pi device identity now uses the physical host network interface instead of ephemeral App/container MAC addresses.
- Device Registry migration replaces accumulated stale MAC connections with the single verified host MAC.
- No new high-frequency polling loop was added; Predictor sensors reuse the existing 15-second native coordinator and AI runtime relay.
- No restart is required.

**HACS**

- AI Thermal Predictor is now exposed as native Home Assistant sensors for +30 s, +60 s, +120 s and predictor confidence.
- Existing Predictor entity IDs are migrated from the 3.1.1 package templates, preserving the canonical IDs used by dashboards and Recorder.
- Device Registry network identity is reconciled to one physical Raspberry Pi host MAC, removing accumulated container/virtual MAC connections.
- No extra high-frequency polling is introduced; the integration reuses the existing coordinator and AI runtime relay.
- Update SBC5 Control Center App/runtime to 3.1.2 through the Home Assistant Apps Store / configured SBC5 repository.
- Update this companion integration to 3.1.2 through HACS.
- Restart Home Assistant only when requested by HACS.
- No Raspberry Pi host restart is required by this release.
- Confirm the SBC5 device reports software version 3.1.2.
- Confirm the AI section exposes +30 s, +60 s and +120 s thermal forecasts plus predictor confidence.
- Confirm the SBC5 device network connections are reduced to the verified physical Raspberry Pi host MAC.

### Polski

- Naprawa udostępniania AI Thermal Predictor, synchronizacji wersji kart Lovelace i identyfikacji sieciowej Raspberry Pi.
- Encje Recordera AI Thermal Predictor są teraz obsługiwane przez natywną integrację SBC5 i korzystają z istniejącego przekaźnika AI runtime bez dodatkowej pętli odpytywania.
- Naprawiono synchronizację Lovelace przez sesję przeglądarki: znaczniki wersji Card UI, Update Card i SBC5CC są normalizowane do zainstalowanego wydania.
- Naprawiono stary znacznik Update Card 2.8.34, który powodował rollback weryfikacji po poprawnej aktualizacji 3.1.1.
- Identyfikacja urządzenia Raspberry Pi korzysta teraz z fizycznego interfejsu sieciowego hosta zamiast zmiennych adresów MAC aplikacji/kontenera.
- Migracja Device Registry zastępuje nagromadzone stare połączenia MAC jednym zweryfikowanym adresem MAC hosta.
- Nie dodano nowej pętli szybkiego odpytywania; sensory Predictora wykorzystują istniejący 15-sekundowy koordynator natywny i przekaźnik AI runtime.
- Restart nie jest wymagany.

**HACS**

- AI Thermal Predictor jest teraz udostępniany jako natywne sensory Home Assistant dla +30 s, +60 s, +120 s oraz pewności predyktora.
- Dotychczasowe identyfikatory encji Predictora są migrowane z template package 3.1.1 z zachowaniem kanonicznych ID używanych przez dashboard i Recorder.
- Tożsamość sieciowa Device Registry jest uzgadniana do jednego fizycznego adresu MAC hosta Raspberry Pi, a nagromadzone adresy kontenerowe/wirtualne są usuwane.
- Nie dodano dodatkowego szybkiego odpytywania; integracja wykorzystuje istniejący koordynator i przekaźnik AI runtime.
- App/runtime SBC5 Control Center zaktualizuj do 3.1.2 przez Sklep Apps Home Assistant / skonfigurowane repozytorium SBC5.
- Integrację towarzyszącą zaktualizuj do 3.1.2 przez HACS.
- Home Assistant uruchom ponownie tylko wtedy, gdy HACS tego zażąda.
- To wydanie nie wymaga restartu hosta Raspberry Pi.
- Potwierdź, że urządzenie SBC5 raportuje wersję oprogramowania 3.1.2.
- Potwierdź, że sekcja AI pokazuje prognozy temperatury +30 s, +60 s i +120 s oraz pewność predyktora.
- Potwierdź, że połączenia sieciowe urządzenia SBC5 zostały ograniczone do zweryfikowanego fizycznego adresu MAC hosta Raspberry Pi.

## 3.1.1

**Stable** · 2026-10-27 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.1.1) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.1.1)

### English

- Add AI Thermal Predictor telemetry to the main YAML dashboard card with responsive history-ready tiles.
- Main YAML dashboard card now shows AI Thermal Predictor forecasts for +30 s, +60 s and +120 s plus predictor confidence.
- Thermal Predictor tiles use native More Info history and remain observe-only; Adaptive PWM and AI Cooling control behavior is unchanged.
- Card UI version markers are synchronized with the unified 3.1.1 release instead of the stale 2.8.34 marker.
- No additional polling loop, frontend background renderer or host restart is introduced.
- No restart is required.

**HACS**

- Aligned with SBC5 Control Center App/runtime and Card UI **3.1.1**.
- Integration behavior remains unchanged from 3.1.0.
- App/package 3.1.1 adds responsive YAML/Lovelace AI Thermal Predictor tiles for +30 s, +60 s, +120 s and predictor confidence.
- HACS ownership protection remains active through `.hacs_managed`.
- SBC5 Control Center App/runtime 3.1.1 installed and running
- Update the App through the Home Assistant Apps Store / configured SBC5 repository.
- Update this companion integration through HACS.
- Existing integration configuration is preserved during a normal HACS upgrade.
- Restart Home Assistant only when requested by HACS.
- No Raspberry Pi host restart is required by this release.

### Polski

- Dodano telemetrię AI Thermal Predictor do głównej karty YAML w formie responsywnych kafelków z dostępem do historii.
- Główna karta YAML pokazuje prognozy AI Thermal Predictor +30 s, +60 s i +120 s oraz pewność predyktora.
- Kafelki Thermal Predictor korzystają z natywnej historii More Info i pozostają obserwacyjne; sterowanie Adaptive PWM i AI Cooling nie zostało zmienione.
- Znaczniki wersji Card UI są synchronizowane z wydaniem 3.1.1 zamiast starego oznaczenia 2.8.34.
- Nie dodano dodatkowej pętli pollingu, procesu renderującego w tle ani wymogu restartu hosta.
- Restart nie jest wymagany.

**HACS**

- Wyrównanie z aplikacją/runtime i Card UI SBC5 Control Center **3.1.1**.
- Zachowanie integracji pozostaje bez zmian względem 3.1.0.
- App/package 3.1.1 dodaje responsywne kafelki YAML/Lovelace AI Thermal Predictor dla +30 s, +60 s, +120 s i pewności predyktora.
- Ochrona kopii zarządzanej przez HACS pozostaje aktywna dzięki `.hacs_managed`.
- Zainstalowana i uruchomiona aplikacja/runtime SBC5 Control Center 3.1.1
- Aplikację aktualizuj przez Sklep Apps Home Assistant / skonfigurowane repozytorium SBC5.
- Integrację towarzyszącą aktualizuj przez HACS.
- Istniejąca konfiguracja integracji jest zachowywana podczas standardowej aktualizacji HACS.
- Uruchom ponownie Home Assistant tylko wtedy, gdy HACS tego wymaga.
- To wydanie nie wymaga restartu hosta Raspberry Pi.

## 3.1.0

**Stable** · 2026-10-27 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.1.0) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.1.0)

### English

- Introduce AI Thermal Predictor as an observe-only short-horizon temperature forecasting module.
- AI Thermal Predictor forecasts CPU temperature 30, 60 and 120 seconds ahead without controlling PWM.
- Online forecast validation measures prediction MAE and derives predictor confidence from real runtime outcomes.
- Recorder-friendly Home Assistant sensors expose 30/60/120-second forecasts and predictor confidence.
- Adaptive PWM and AI Cooling remain authoritative; Thermal Predictor is observe-only in 3.1.0.
- Thermal Predictor reuses the existing 10-second AI evaluation cycle and temperature window; no extra polling loop or background process is introduced.
- No restart is required.

**HACS**

- Aligned with SBC5 Control Center App/runtime **3.1.0**.
- Integration behavior remains unchanged from 3.0.4.
- App/runtime 3.1.0 introduces the observe-only **AI Thermal Predictor** with 30/60/120-second forecasts and online prediction-error scoring.
- HACS ownership protection remains active through `.hacs_managed`.
- SBC5 Control Center App/runtime 3.1.0 installed and running
- Existing integration configuration is preserved during a normal HACS upgrade.
- Restart Home Assistant after the update only when requested by HACS.
- The integration update does not require a Raspberry Pi host restart.

### Polski

- Wprowadzono AI Thermal Predictor jako obserwacyjny moduł krótkoterminowej prognozy temperatury.
- AI Thermal Predictor prognozuje temperaturę CPU z wyprzedzeniem 30, 60 i 120 sekund bez sterowania PWM.
- Walidacja online mierzy błąd MAE prognoz i wylicza confidence predyktora na podstawie rzeczywistych wyników runtime.
- Dodano sensory Home Assistant przyjazne Recorderowi dla prognoz 30/60/120 s oraz confidence predyktora.
- Adaptive PWM i AI Cooling pozostają nadrzędne; Thermal Predictor w 3.1.0 działa wyłącznie obserwacyjnie.
- Thermal Predictor wykorzystuje istniejący 10-sekundowy cykl AI i okno temperatury; nie dodaje nowej pętli pollingu ani osobnego procesu.
- Restart nie jest wymagany.

**HACS**

- Wyrównanie z aplikacją/runtime SBC5 Control Center **3.1.0**.
- Zachowanie integracji pozostaje bez zmian względem 3.0.4.
- Aplikacja/runtime 3.1.0 wprowadza obserwacyjny **AI Thermal Predictor** z prognozami 30/60/120 s i walidacją błędu prognoz online.
- Ochrona kopii zarządzanej przez HACS pozostaje aktywna dzięki `.hacs_managed`.
- Zainstalowana i uruchomiona aplikacja/runtime SBC5 Control Center 3.1.0
- Istniejąca konfiguracja integracji jest zachowywana podczas standardowej aktualizacji HACS.
- Uruchom ponownie Home Assistant po aktualizacji tylko wtedy, gdy HACS tego wymaga.
- Aktualizacja integracji nie wymaga restartu hosta Raspberry Pi.

## 3.0.4

**Stable** · 2026-10-27 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.0.4) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.0.4)

### English

- Lower steady-state polling overhead without changing cooling control cadence.
- Default Config.txt Manager sync interval is now 30 seconds; existing values below 30 seconds remain accepted for compatibility but are clamped to a 30-second runtime watchdog.
- Raised the effective Config.txt Manager watchdog floor from 5 seconds to 30 seconds while preserving immediate event-driven UI reloads.
- Reduced compact AI relay signature checks from every 15 seconds to every 30 seconds; the AI evaluator remains at 10 seconds.
- No restart is required.

**HACS**

- Aligned with SBC5 Control Center App/runtime **3.0.4**.
- Integration behavior remains unchanged from 3.0.3.
- Restores App/integration version parity after the main runtime polling/I/O optimization.
- HACS ownership protection remains active through `.hacs_managed`.
- SBC5 Control Center App/runtime installed and running
- Existing integration configuration is preserved during a normal HACS upgrade.
- Restart Home Assistant after the update when requested by HACS.
- The integration update itself does not require a Raspberry Pi host restart.

### Polski

- Zmniejszono stałe obciążenie pollingiem bez zmiany częstotliwości sterowania chłodzeniem.
- Domyślny interwał synchronizacji Config.txt Manager wynosi teraz 30 sekund; starsze wartości poniżej 30 sekund pozostają akceptowane dla zgodności, ale runtime stosuje minimum 30 sekund.
- Podniesiono efektywne minimum watchdoga Config.txt Manager z 5 do 30 sekund, zachowując natychmiastowe przeładowanie po zapisie z UI.
- Zmniejszono częstotliwość sprawdzania podpisu kompaktowego relay AI z 15 do 30 sekund; evaluator AI nadal działa co 10 sekund.
- Restart nie jest wymagany.

**HACS**

- Wyrównanie z aplikacją/runtime SBC5 Control Center **3.0.4**.
- Zachowanie integracji pozostaje bez zmian względem 3.0.3.
- Przywrócono zgodność wersji aplikacji i integracji po optymalizacji pollingu/I/O głównego runtime.
- Ochrona kopii zarządzanej przez HACS pozostaje aktywna dzięki `.hacs_managed`.
- Zainstalowana i uruchomiona aplikacja/runtime SBC5 Control Center
- Istniejąca konfiguracja integracji jest zachowywana przy standardowej aktualizacji HACS.
- Po aktualizacji uruchom ponownie Home Assistant, gdy HACS tego wymaga.
- Sama aktualizacja integracji nie wymaga restartu hosta Raspberry Pi.

## 3.0.3

**Stable** · 2026-10-27 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.0.3) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.0.3)

### English

- Reduce steady-state log I/O while preserving Adaptive PWM and AI execution cadence.
- Expose the effective control-log sampling and AI-log keepalive policy in the startup Performance line.
- Sample routine Adaptive PWM write logs while preserving immediate safety/action logs and unchanged 10-second control execution.
- Reduce AI Cooling steady-state logging to state/model changes plus a 5-minute keepalive; evaluator cadence remains unchanged.
- Safety-critical ownership, write-failure, fast-response and sign-guard logs remain immediate.
- No restart is required.

**HACS**

- Aligned with SBC5 Control Center App/runtime **3.0.3**.
- Integration behavior remains unchanged from 3.0.2.
- Restores App/integration version parity after the main runtime log I/O optimization.
- HACS ownership protection remains active through `.hacs_managed`.
- SBC5 Control Center App/runtime installed and running
- Existing integration configuration is preserved during a normal HACS upgrade.
- Restart Home Assistant after the update when requested by HACS.
- The integration update itself does not require a Raspberry Pi host restart.

### Polski

- Ograniczenie I/O logów w stanie ustalonym bez zmiany częstotliwości działania Adaptive PWM i AI.
- Pokazanie efektywnej polityki próbkowania logów regulatora i keepalive AI w linii Performance przy starcie.
- Próbkowanie rutynowych logów zapisów Adaptive PWM przy zachowaniu natychmiastowych logów bezpieczeństwa i niezmienionego cyklu sterowania 10 s.
- Ograniczenie logów AI Cooling w stanie ustalonym do zmian stanu/modelu i 5-minutowego keepalive; częstotliwość ewaluatora pozostaje bez zmian.
- Krytyczne logi ownership, błędów zapisu, szybkiej reakcji i sign-guard pozostają natychmiastowe.
- Restart nie jest wymagany.

**HACS**

- Wyrównanie z aplikacją/runtime SBC5 Control Center **3.0.3**.
- Zachowanie integracji pozostaje bez zmian względem 3.0.2.
- Przywrócono zgodność wersji aplikacji i integracji po optymalizacji I/O logów głównego runtime.
- Ochrona kopii zarządzanej przez HACS pozostaje aktywna dzięki `.hacs_managed`.
- Zainstalowana i uruchomiona aplikacja/runtime SBC5 Control Center
- Istniejąca konfiguracja integracji jest zachowywana przy standardowej aktualizacji HACS.
- Po aktualizacji uruchom ponownie Home Assistant, gdy HACS tego wymaga.
- Sama aktualizacja integracji nie wymaga restartu hosta Raspberry Pi.

## 3.0.2

**Stable** · 2026-10-27 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.0.2) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.0.2)

### English

- Runtime efficiency hotfix: event-style local ZIP detection and correct Supervisor profile signature comparison eliminate redundant steady-state work.
- Canonicalized Supervisor profile signatures so unchanged native profile options no longer trigger false imports every reconciliation cycle.
- Replaced full local ZIP parsing every two minutes with a lightweight filename/size/mtime signature; full ZIP validation now runs only when the local update directory actually changes.
- Adaptive PWM, AI Cooling, fan calibration and the verified 49°C boot curve are unchanged.
- No restart is required.

**HACS**

- Aligned with SBC5 Control Center App/runtime **3.0.2**.
- Integration behavior remains unchanged from 3.0.1.
- Restores App/integration version parity after the main runtime efficiency hotfix.
- HACS ownership protection remains active through `.hacs_managed`.
- SBC5 Control Center App/runtime installed and running
- Existing integration configuration is preserved during a normal HACS upgrade.
- Restart Home Assistant after the update when requested by HACS.
- The integration update itself does not require a Raspberry Pi host restart.

### Polski

- Hotfix wydajności runtime: zdarzeniowe wykrywanie lokalnych ZIP i poprawne porównanie podpisu profili Supervisor eliminują zbędną pracę w stanie ustalonym.
- Ujednolicono podpisy profili Supervisor, dzięki czemu niezmienione opcje natywne nie wywołują już pozornego importu w każdym cyklu uzgadniania.
- Zastąpiono pełne parsowanie lokalnych ZIP co dwie minuty lekkim podpisem nazwa/rozmiar/mtime; pełna walidacja ZIP uruchamia się tylko po rzeczywistej zmianie katalogu aktualizacji.
- Adaptive PWM, AI Cooling, kalibracja wentylatora i zweryfikowana krzywa boot 49°C pozostają bez zmian.
- Restart nie jest wymagany.

**HACS**

- Wyrównanie z aplikacją/runtime SBC5 Control Center **3.0.2**.
- Zachowanie integracji pozostaje bez zmian względem 3.0.1.
- Przywrócono zgodność wersji aplikacji i integracji po hotfixie wydajności głównego runtime.
- Ochrona kopii zarządzanej przez HACS pozostaje aktywna dzięki `.hacs_managed`.
- Zainstalowana i uruchomiona aplikacja/runtime SBC5 Control Center
- Istniejąca konfiguracja integracji jest zachowywana przy standardowej aktualizacji HACS.
- Po aktualizacji uruchom ponownie Home Assistant, gdy HACS tego wymaga.
- Sama aktualizacja integracji nie wymaga restartu hosta Raspberry Pi.

## 3.0.1

**Stable** · 2026-10-27 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.0.1) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.0.1)

### English

- Maintenance release focused on reducing steady-state Home Assistant/Supervisor churn without changing cooling behavior.
- CPU/GPU profile reconciliation: **30 s → 300 s** in steady state.
- Removed duplicate update discovery during Home Assistant availability restoration.
- Staggered local-package scanning away from the normal startup update check.
- Unified Rust Core, App/runtime, integration and Card UI version metadata at **3.0.1**.
- Adaptive PWM, AI Cooling, fan calibration and the verified 49°C custom boot curve are unchanged.
- **No Raspberry Pi host restart is required by this update.**

**HACS**

- Aligned with SBC5 Control Center App/runtime **3.0.1**.
- Keeps the same native Home Assistant device, telemetry, diagnostics, update and Restart Manager behavior as 3.0.0.
- This integration release only restores version parity with the App/runtime maintenance release.
- HACS ownership protection remains active through `.hacs_managed`.
- SBC5 Control Center App/runtime installed and running
- Existing integration configuration is preserved during a normal HACS upgrade.
- Restart Home Assistant after the update when requested by HACS.
- The integration update itself does not require a Raspberry Pi host restart.

### Polski

- Wydanie utrzymaniowe skupione na ograniczeniu cyklicznego obciążenia Home Assistant/Supervisor bez zmiany sposobu chłodzenia.
- Reconciler profili CPU/GPU: **30 s → 300 s** w stanie ustalonym.
- Usunięto podwójne sprawdzanie aktualizacji podczas odzyskiwania dostępności Home Assistant.
- Rozdzielono czasowo start skanera lokalnych paczek i standardowego sprawdzania aktualizacji.
- Ujednolicono wersję Rust Core, App/runtime, integracji i Card UI do **3.0.1**.
- Adaptive PWM, AI Cooling, kalibracja wentylatora i zweryfikowana krzywa boot 49°C pozostają bez zmian.
- **Ta aktualizacja nie wymaga restartu hosta Raspberry Pi.**

**HACS**

- Wyrównanie z aplikacją/runtime SBC5 Control Center **3.0.1**.
- Zachowano bez zmian natywne urządzenie Home Assistant, telemetrię, diagnostykę, aktualizacje i encje Restart Managera względem 3.0.0.
- To wydanie integracji przywraca zgodność wersji z wydaniem utrzymaniowym aplikacji/runtime.
- Ochrona kopii zarządzanej przez HACS pozostaje aktywna dzięki `.hacs_managed`.
- Zainstalowana i uruchomiona aplikacja/runtime SBC5 Control Center
- Istniejąca konfiguracja integracji jest zachowywana przy standardowej aktualizacji HACS.
- Po aktualizacji uruchom ponownie Home Assistant, gdy HACS tego wymaga.
- Sama aktualizacja integracji nie wymaga restartu hosta Raspberry Pi.

## 3.0.0

**Stable** · 2026-10-27 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/3.0.0) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/3.0.0)

### English

- Native Rust core handles lightweight host telemetry and runtime health.
- Proven compatibility/control plane remains authoritative for fan safety, Adaptive PWM and AI Cooling.
- Preserved-state Store migration keeps the 49°C custom curve, AI model/counters, fan calibration and CPU/GPU profiles.
- Adaptive PWM safely recovers orphaned userspace thermal ownership after an App rebuild/update.
- Card UI version synchronization is dynamic and verified after storage-mode Lovelace updates.
- Gate 2 passed on Raspberry Pi 5 with Core 2026.10.4 / HA OS 18.4.rc2.
- App-only update requires no Home Assistant or host restart.

**HACS**

- Aligned with SBC5 Control Center App/runtime 3.0.0 and its hybrid Rust Core generation.
- Preserves the native Home Assistant device, telemetry, diagnostics, update and Restart Manager entities.
- Matches the verified App 3.0.0 preserved-state migration, Adaptive PWM/AI Cooling recovery and CPU/GPU profile reconciliation.
- HACS ownership protection remains active through `.hacs_managed`.
- SBC5 Control Center App/runtime installed and running
- Existing integration configuration is preserved during a normal HACS upgrade.
- Restart Home Assistant after the update when requested by HACS.
- The integration update itself does not require a Raspberry Pi host restart.
- Repository validation
- Version parity with the public SBC5 Control Center 3.0.0 release

### Polski

- Natywny rdzeń Rust obsługuje lekką telemetrię hosta i runtime health.
- Sprawdzona warstwa zgodności/sterowania nadal odpowiada za bezpieczeństwo wentylatora, Adaptive PWM i AI Cooling.
- Migracja Store z zachowaniem stanu utrzymuje krzywą 49°C, model/liczniki AI, kalibrację wentylatora oraz profile CPU/GPU.
- Adaptive PWM bezpiecznie odzyskuje osierocone przejęcie sterowania termicznego po przebudowie/aktualizacji aplikacji.
- Wersja Card UI jest synchronizowana dynamicznie i weryfikowana po zapisie Lovelace w trybie storage.
- Gate 2 przeszedł na Raspberry Pi 5 z Core 2026.10.4 / HA OS 18.4.rc2.
- Aktualizacja samej aplikacji nie wymaga restartu Home Assistant ani hosta.

**HACS**

- Wyrównanie z aplikacją/runtime SBC5 Control Center 3.0.0 i generacją z hybrydowym Rust Core.
- Zachowanie natywnego urządzenia Home Assistant, telemetrii, diagnostyki, aktualizacji i encji Restart Managera.
- Zgodność ze zweryfikowaną migracją stanu aplikacji 3.0.0, odzyskiwaniem Adaptive PWM/AI Cooling oraz uzgadnianiem profili CPU/GPU.
- Ochrona kopii zarządzanej przez HACS pozostaje aktywna dzięki `.hacs_managed`.
- Zainstalowana i uruchomiona aplikacja/runtime SBC5 Control Center
- Istniejąca konfiguracja integracji jest zachowywana przy standardowej aktualizacji HACS.
- Po aktualizacji uruchom ponownie Home Assistant, gdy HACS tego wymaga.
- Sama aktualizacja integracji nie wymaga restartu hosta Raspberry Pi.
- Walidacja repozytorium
- Zgodność wersji z publicznym wydaniem SBC5 Control Center 3.0.0

## 2.8.34

**Stable** · 2026-10-26 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/2.8.34)

### English

- Migration-routing hotfix: a completed legacy handoff no longer blocks exporting preserved stable state to a newer stopped Rust canary.
- Treat an already imported legacy handoff addressed to the current Store identity as historical when a newer stopped canary is available.
- Preserve the legacy backup and audit trail while allowing a fresh schema 2 canary handoff to be created.
- No fan-control, Adaptive PWM, AI Cooling, CPU/GPU profile or boot-control algorithm changes.
- No restart is required.

### Polski

- Hotfix routingu migracji: zakończony starszy handoff nie blokuje już eksportu zachowanego stanu stabilnej aplikacji do nowszej zatrzymanej canary Rust.
- Traktuj już zaimportowany starszy handoff skierowany do bieżącej instancji Store jako historyczny, gdy dostępna jest nowsza zatrzymana canary.
- Zachowaj starszy backup i ślad audytowy, jednocześnie umożliwiając utworzenie świeżego handoffu schema 2 do canary.
- Brak zmian algorytmów sterowania wentylatorem, Adaptive PWM, AI Cooling, profili CPU/GPU i konfiguracji boot.
- Restart nie jest wymagany.

## 2.8.33

**Stable** · 2026-10-26 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/2.8.33)

### English

- Maintenance release adding a verified, fail-closed durable-state handoff for safe Rust 3.0.0 canary migration; cooling and AI control behavior is unchanged.
- Added schema-2 durable-state handoff for stable Store to newer stopped canary instances with exact target, target-version and SHA-256 fingerprint validation.
- Stable 2.8.x Store instances can act as read-only migration sources for an installed newer canary without deprecating or modifying their private /data state.
- Foreign or stale migration handoffs are ignored instead of being treated as destructive import failures; a targeted canary waits fail-closed while the stable source is running or verification is incomplete.
- Canary import is restricted to an allow-list of durable state files and requires exact per-file SHA-256 hashes plus a complete aggregate fingerprint before data is accepted.
- Restart Home Assistant after installation/update.

### Polski

- Wydanie serwisowe dodające zweryfikowany, bezpiecznie blokowany handoff trwałego stanu do testowej migracji Rust 3.0.0; działanie chłodzenia i sterowania AI pozostaje bez zmian.
- Dodano handoff trwałego stanu schema 2 ze stabilnej instancji Store do nowszej zatrzymanej instancji canary, z dokładną walidacją celu, wersji docelowej i fingerprintu SHA-256.
- Stabilna instancja Store 2.8.x może działać jako źródło migracji tylko do odczytu dla zainstalowanej nowszej wersji canary, bez deprecjonowania ani modyfikowania własnego prywatnego /data.
- Obce lub nieaktualne handoffy migracyjne są ignorowane zamiast powodować destrukcyjne błędy importu; docelowa instancja canary oczekuje w trybie fail-closed, gdy stabilne źródło działa lub weryfikacja nie jest kompletna.
- Import canary jest ograniczony do listy dozwolonych plików trwałego stanu i wymaga dokładnych hashy SHA-256 każdego pliku oraz pełnego fingerprintu zbiorczego przed zaakceptowaniem danych.
- Po instalacji/aktualizacji uruchom ponownie Home Assistant.

## 2.8.32

**Stable** · 2026-10-26 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/2.8.32) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/2.8.32)

### English

- Runtime robustness hotfix: guarantees writable runtime scratch storage, hardens AI qualification templates against partial telemetry, throttles repeated boot/config write warnings when Host Access is unavailable, and adds explicit Protection Mode/Host PID diagnostics. No Adaptive PWM, AI Cooling model/qualification, fan calibration, CPU/GPU profile, or boot-control algorithm changes.
- Restart Home Assistant after installation.

**HACS**

- This integration **requires the SBC5 Control Center App/runtime to be installed and running**.
- Home Assistant >= 2026.10.1
- HACS-managed integration
- Complete Lovelace dashboard: Mushroom + card-mod + ApexCharts Card
- Restart Home Assistant after installation/update when requested
- A Raspberry Pi host restart is not required by the integration update itself

### Polski

- Hotfix odporności runtime: gwarantuje zapisywalny katalog roboczy runtime, zabezpiecza szablony kwalifikacji AI na niepełną telemetrię, ogranicza powtarzane komunikaty o niedostępnym config.txt i dodaje jawną diagnostykę Protection Mode/Host PID. Bez zmian Adaptive PWM, modelu/kwalifikacji AI Cooling, kalibracji wentylatora, profili CPU/GPU ani algorytmów sterowania boot.
- Po instalacji uruchom ponownie Home Assistant.

**HACS**

- Integracja **wymaga zainstalowanej i uruchomionej aplikacji/runtime SBC5 Control Center**.
- Home Assistant >= 2026.10.1
- Integracja zarządzana przez HACS
- Kompletny dashboard Lovelace: Mushroom + card-mod + ApexCharts Card
- Po instalacji/aktualizacji uruchom ponownie Home Assistant, gdy zostaniesz o to poproszony
- Sama aktualizacja integracji nie wymaga restartu hosta Raspberry Pi

## 2.8.31

**Stable** · 2026-10-26 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/2.8.31) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/2.8.31)

### English

- Migration finalization hotfix: imported durable CPU/GPU profile state now wins over stale Store/Supervisor defaults until native App options are synchronized; adds a verified manifest-driven local ZIP packer and automatic release asset publishing. No Adaptive PWM, AI Cooling, fan calibration or boot-control algorithm changes.
- Restart Home Assistant after installation.

**HACS**

- This integration **requires the SBC5 Control Center App/runtime to be installed and running**.
- Home Assistant >= 2026.10.1
- HACS-managed integration
- Complete Lovelace dashboard: Mushroom + card-mod + ApexCharts Card
- Restart Home Assistant after installation/update when requested
- A Raspberry Pi host restart is not required by the integration update itself

### Polski

- Hotfix finalizacji migracji: zaimportowany trwały stan profili CPU/GPU ma teraz pierwszeństwo przed starymi domyślnymi wartościami Store/Supervisor do czasu synchronizacji natywnych opcji aplikacji; dodano zweryfikowany generator lokalnych ZIP-ów oparty na manifeście i automatyczną publikację paczki w Release. Bez zmian Adaptive PWM, AI Cooling, kalibracji wentylatora ani algorytmów sterowania boot.
- Po instalacji uruchom ponownie Home Assistant.

**HACS**

- Integracja **wymaga zainstalowanej i uruchomionej aplikacji/runtime SBC5 Control Center**.
- Home Assistant >= 2026.10.1
- Integracja zarządzana przez HACS
- Kompletny dashboard Lovelace: Mushroom + card-mod + ApexCharts Card
- Po instalacji/aktualizacji uruchom ponownie Home Assistant, gdy zostaniesz o to poproszony
- Sama aktualizacja integracji nie wymaga restartu hosta Raspberry Pi

## 2.8.30

**Stable** · 2026-10-26 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/2.8.30) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/2.8.30)

### English

- Migration/Hybrid release: safe local-to-Apps Store handoff preserves AI, fan calibration, CPU/GPU profiles and user options with SHA-256 validation and rollback; hybrid local ZIP updates delegate full Store runtime updates to Supervisor while retaining direct UI-only ZIP support. No cooling or AI control algorithm changes.
- Restart Home Assistant after installation.

**HACS**

- This integration **requires the SBC5 Control Center App/runtime to be installed and running**.
- Home Assistant >= 2026.10.1
- HACS-managed integration
- Complete Lovelace dashboard: Mushroom + card-mod + ApexCharts Card
- Restart Home Assistant after installation/update when requested
- A Raspberry Pi host restart is not required by the integration update itself

### Polski

- Wydanie Migration/Hybrid: bezpieczny handoff Local → Apps Store zachowuje AI, kalibrację wentylatora, profile CPU/GPU i opcje użytkownika z walidacją SHA-256 oraz rollbackiem; hybrydowe lokalne ZIP-y delegują pełną aktualizację runtime wersji sklepowej do Supervisora, zachowując bezpośrednie aktualizacje UI-only. Bez zmian algorytmów chłodzenia ani sterowania AI.
- Po instalacji uruchom ponownie Home Assistant.

**HACS**

- Integracja **wymaga zainstalowanej i uruchomionej aplikacji/runtime SBC5 Control Center**.
- Home Assistant >= 2026.10.1
- Integracja zarządzana przez HACS
- Kompletny dashboard Lovelace: Mushroom + card-mod + ApexCharts Card
- Po instalacji/aktualizacji uruchom ponownie Home Assistant, gdy zostaniesz o to poproszony
- Sama aktualizacja integracji nie wymaga restartu hosta Raspberry Pi

## 2.8.29

**Stable** · 2026-10-26 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/2.8.29) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/2.8.29)

### English

- App Store and automatic update delivery release. Adds the required Home Assistant Apps repository metadata, supports runtime slugs used by custom App repositories, publishes GitHub Releases automatically after green CI for both the main App and HACS integration, and documents automatic update detection. No cooling, AI, CPU/GPU or boot-control algorithm changes.
- Restart Home Assistant after installation.

**HACS**

- App Store and automatic update delivery release. Adds Home Assistant Apps repository support, automatic release delivery and improved first-install documentation. No cooling, AI, CPU/GPU or boot-control algorithm changes.
- This integration **requires the SBC5 Control Center App/runtime to be installed and running**.
- Home Assistant >= 2026.10.1
- HACS-managed integration
- Complete Lovelace dashboard: Mushroom + card-mod + ApexCharts Card
- Restart Home Assistant after installation/update when requested
- A Raspberry Pi host restart is not required by the integration update itself

### Polski

- Wydanie obsługi sklepu Apps i automatycznej dystrybucji aktualizacji. Dodaje wymagane metadane repozytorium Home Assistant Apps, obsługę slugów runtime używanych przez niestandardowe repozytoria Apps, automatyczne publikowanie GitHub Releases po zielonym CI dla głównej aplikacji i integracji HACS oraz opis automatycznego wykrywania aktualizacji. Bez zmian algorytmów chłodzenia, AI, CPU/GPU ani sterowania boot.
- Po instalacji uruchom ponownie Home Assistant.

**HACS**

- Instalacja przez sklep Apps i automatyczna dystrybucja aktualizacji. Dodaje obsługę repozytorium Home Assistant Apps, automatyczne publikowanie wydań i ulepszoną dokumentację pierwszej instalacji. Bez zmian algorytmów chłodzenia, AI, CPU/GPU ani sterowania boot.
- Integracja **wymaga zainstalowanej i uruchomionej aplikacji/runtime SBC5 Control Center**.
- Home Assistant >= 2026.10.1
- Integracja zarządzana przez HACS
- Kompletny dashboard Lovelace: Mushroom + card-mod + ApexCharts Card
- Po instalacji/aktualizacji uruchom ponownie Home Assistant, gdy zostaniesz o to poproszony
- Sama aktualizacja integracji nie wymaga restartu hosta Raspberry Pi

## 2.8.28

**Stable** · 2026-10-26 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/2.8.28) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/2.8.28)

### English

- First-installation documentation release: adds a complete beginner-friendly Home Assistant installation guide covering the App/runtime repository, first start checks, HACS integration, required frontend dependencies, device verification and dashboard setup. It also adds self-maintaining CI and release automation. No cooling, AI, CPU/GPU or boot-configuration logic changes.
- Restart Home Assistant after installation.

**HACS**

- Adds a complete first-installation guide and release automation. No runtime control logic changes.
- This integration **requires the SBC5 Control Center App/runtime to be installed and running**.
- Home Assistant >= 2026.10.1
- HACS-managed integration
- Complete Lovelace dashboard: Mushroom + card-mod + ApexCharts Card
- Restart Home Assistant after installation/update when requested
- A Raspberry Pi host restart is not required by the integration update itself

### Polski

- Wydanie dokumentacyjne pierwszej instalacji: dodaje kompletny przewodnik dla początkujących obejmujący repozytorium App/runtime, kontrolę pierwszego uruchomienia, integrację HACS, wymagane zależności frontendowe, weryfikację urządzenia i konfigurację dashboardu. Dodaje także samoutrzymującą walidację CI i automatyzację wydań. Bez zmian logiki chłodzenia, AI, CPU/GPU ani konfiguracji boot.
- Po instalacji uruchom ponownie Home Assistant.

**HACS**

- Dodaje kompletny przewodnik pierwszej instalacji i automatyzację wydań. Bez zmian logiki sterowania runtime.
- Integracja **wymaga zainstalowanej i uruchomionej aplikacji/runtime SBC5 Control Center**.
- Home Assistant >= 2026.10.1
- Integracja zarządzana przez HACS
- Kompletny dashboard Lovelace: Mushroom + card-mod + ApexCharts Card
- Po instalacji/aktualizacji uruchom ponownie Home Assistant, gdy zostaniesz o to poproszony
- Sama aktualizacja integracji nie wymaga restartu hosta Raspberry Pi

## 2.8.27

**Stable** · 2026-10-26 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/2.8.27) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/2.8.27)

### English

- Dependency documentation release: clearly documents the required SBC5 App/runtime and the Mushroom, card-mod and ApexCharts Card frontend dependencies for the complete Lovelace dashboard. No cooling, AI, CPU/GPU or boot-configuration logic changes.
- SBC5 Control Center App/runtime
- native SBC5 Control Center Home Assistant integration
- complete Lovelace dashboard: **Mushroom**, **card-mod**, **ApexCharts Card**
- Restart Home Assistant after installation. A Raspberry Pi host restart is not required by this documentation/dependency release.

**HACS**

- Home Assistant >= 2026.10.1
- SBC5 Control Center App/runtime installed and running on Raspberry Pi 5
- for the complete Lovelace dashboard: **Mushroom**, **card-mod**, **ApexCharts Card**
- Restart Home Assistant after installation/update when requested. A Raspberry Pi host restart is not required by this integration update itself.

### Polski

- Wydanie dokumentacyjne zależności: czytelnie opisano wymaganą aplikację/runtime SBC5 oraz zależności interfejsu Mushroom, card-mod i ApexCharts Card potrzebne do kompletnego dashboardu Lovelace. Bez zmian logiki chłodzenia, AI, CPU/GPU ani konfiguracji boot.
- SBC5 Control Center App/runtime
- natywna integracja Home Assistant SBC5 Control Center
- kompletny dashboard Lovelace: **Mushroom**, **card-mod**, **ApexCharts Card**
- Po instalacji uruchom ponownie Home Assistant. To wydanie dokumentacyjne/zależności nie wymaga restartu hosta Raspberry Pi.

**HACS**

- Home Assistant >= 2026.10.1
- zainstalowana i uruchomiona aplikacja/runtime SBC5 Control Center na Raspberry Pi 5
- dla kompletnego dashboardu Lovelace: **Mushroom**, **card-mod**, **ApexCharts Card**
- Po instalacji/aktualizacji uruchom ponownie Home Assistant, gdy zostaniesz o to poproszony. Sama aktualizacja integracji nie wymaga restartu hosta Raspberry Pi.

## 2.8.26

**Stable** · 2026-10-25 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/2.8.26) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/2.8.26)

### English

- Documentation and branding release: complete English/Polish documentation, professional SBC5 branding, clickable App/HACS links and persistent release templates.
- Restart Home Assistant after installation.

**HACS**

- This integration **requires the SBC5 Control Center App/runtime to be installed and running**.
- Home Assistant >= 2026.10.1
- HACS-managed integration
- Restart Home Assistant after installation/update when requested
- A Raspberry Pi host restart is not required by the integration update itself

### Polski

- Wydanie dokumentacyjne i brandingowe: pełna dokumentacja polska/angielska, profesjonalny branding SBC5, klikalne linki App/HACS oraz trwałe szablony kolejnych wydań.
- Po instalacji uruchom ponownie Home Assistant.

**HACS**

- Integracja **wymaga zainstalowanej i uruchomionej aplikacji/runtime SBC5 Control Center**.
- Home Assistant >= 2026.10.1
- Integracja zarządzana przez HACS
- Po instalacji/aktualizacji uruchom ponownie Home Assistant, gdy zostaniesz o to poproszony
- Sama aktualizacja integracji nie wymaga restartu hosta Raspberry Pi

## 2.8.25

**Stable** · 2026-10-25 · [App](https://github.com/krlmdfk/sbc5-control-center/releases/tag/2.8.25) · [HACS](https://github.com/krlmdfk/sbc5-control-center-integration/releases/tag/2.8.25)

### English

- Public release of SBC5 Control Center 2.8.25 for Raspberry Pi 5 and Home Assistant OS.
- Active Cooler control with Adaptive PWM and local AI Cooling.
- CPU/OC and GPU/V3D/ISP profiles with boot verification.
- Raspberry Pi 5 system, power, PMIC, storage, network and firmware diagnostics.
- Managed `config.txt` workflow with backup, validation, rollback and restart protection.
- Mobile-first Lovelace cards with collapsible AI, CPU-core and update sections.
- Local package update pipeline with SHA-256 verification and Restart Manager.
- Semantic CPU-profile restart guard preventing false host-restart requests caused only by version comments.

**HACS**

- First public GitHub/HACS-ready release of the native Home Assistant integration for SBC5 Control Center.
- native SBC5 device and entity model for Home Assistant;
- Raspberry Pi device identity and firmware diagnostics;
- CPU, GPU/V3D/ISP, cooling, AI and update telemetry;
- Restart Manager and Repairs integration;
- update entity support;
- Polish and English translations;
- HACS ownership marker preventing the SBC5 App from overwriting an integration managed by HACS;
- HACS, Hassfest, Python and JSON validation workflow.
- Home Assistant 2026.10.1 or newer;
- SBC5 Control Center App/runtime already installed and running on Raspberry Pi 5.
- Main project / required App: https://github.com/krlmdfk/sbc5-control-center
- Installing or updating this integration requires a Home Assistant restart. A Raspberry Pi host restart is not required by the integration update itself.

### Polski

- Publiczne wydanie SBC5 Control Center 2.8.25 dla Raspberry Pi 5 i Home Assistant OS.
- Sterowanie Active Coolerem z Adaptive PWM i lokalnym AI Cooling.
- Profile CPU/OC oraz GPU/V3D/ISP z Boot Verification.
- Diagnostyka systemu Raspberry Pi 5, zasilania, PMIC, storage, sieci i firmware.
- Zarządzany `config.txt` z backupem, walidacją, rollbackiem i ochroną restartów.
- Mobilne karty Lovelace ze zwijanymi sekcjami AI, rdzeni CPU i aktualizacji.
- Lokalny pipeline aktualizacji z weryfikacją SHA-256 i Restart Managerem.
- Semantyczna ochrona restartu profilu CPU eliminująca fałszywe restarty hosta spowodowane wyłącznie zmianą komentarza wersji.

**HACS**

- Pierwsze publiczne wydanie natywnej integracji Home Assistant dla SBC5 Control Center, przygotowane do instalacji przez GitHub/HACS.
- natywny model urządzenia i encji SBC5 dla Home Assistant;
- identyfikacja urządzenia Raspberry Pi i diagnostyka firmware;
- telemetria CPU, GPU/V3D/ISP, chłodzenia, AI i aktualizacji;
- integracja Restart Managera i Repairs;
- obsługa encji aktualizacji;
- tłumaczenia polskie i angielskie;
- znacznik własności HACS zapobiegający nadpisaniu przez aplikację SBC5 integracji zarządzanej przez HACS;
- workflow walidacji HACS, Hassfest, Python i JSON.
- Home Assistant 2026.10.1 lub nowszy;
- aplikacja/runtime SBC5 Control Center zainstalowana i uruchomiona na Raspberry Pi 5.
- Główny projekt / wymagana aplikacja: https://github.com/krlmdfk/sbc5-control-center
- Instalacja lub aktualizacja tej integracji wymaga ponownego uruchomienia Home Assistant. Sama aktualizacja integracji nie wymaga restartu hosta Raspberry Pi.
