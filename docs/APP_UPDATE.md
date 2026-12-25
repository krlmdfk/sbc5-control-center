# Aktualizacje SBC5 Control Center

## Aktualizacja ze sklepu

W aplikacji zainstalowanej z repozytorium SBC5 otwórz kartę **Informacje** i włącz **Automatyczne aktualizacje**. Supervisor sam sprawdza dostępność wersji po odświeżeniu repozytorium. Instalacja HAOS nie uruchamia aktualizacji aplikacji. Jeśli automatyka jest wyłączona, zainstaluj dostępne wydanie z panelu aktualizacji. Dla instalacji lokalnej skorzystaj z [pakietu ZIP](LOCAL_ZIP_UPDATE.md). Integrację HACS zaktualizuj osobno i uruchom ponownie Home Assistant.

## Wydania testowe
Wydania field-test od wersji 3.3.14 trafiają na osobne gałęzie `field-test/<wersja>` oraz do sekcji Releases w obu repozytoriach. W sklepie na gałęzi `main` pozostaje wersja stabilna. Pakiet ZIP z wydania testowego służy do aktualizacji instalacji lokalnej. Przy instalacji sklepowej Supervisor wymaga, aby tę samą wersję oferowało źródło aplikacji w sklepie. Użyj integracji HACS o numerze odpowiadającym aplikacji. Zachowaj sprawdzoną kopię konfiguracji i danych SBC5 poza Raspberry Pi. Po aktualizacji obu składników uruchom ponownie Home Assistant.

## Profil custom1 po zmianie systemu

W Narzędziach deweloperskich sprawdź stan `sensor.sbc5_fan_profile_activation`. Atrybuty pokazują stan z chwili `last_update`. Sprawdź również temperaturę CPU i obroty wentylatora.

- `one_percent_grid` informuje, czy sterownik udostępnia co najmniej 100 poziomów.
- `cur_state_writable` informuje, czy aplikacja ma prawo zapisu poziomu chłodzenia.
- `control_owner` pokazuje zapisany tryb sterowania. `adaptive` oznacza SBC5, `kernel` sterowanie systemowe, `calibration` kalibrację, a `unknown` brak wiarygodnego odczytu.
- Po potwierdzonej odbudowie profilu i komunikacie `overlay_repaired_pending_reboot` zrestartuj Raspberry Pi. Sam restart Home Assistant nie przeładuje pliku DTBO. Przy `overlay_not_loaded_after_reboot`, `boot_check_failed` lub `repair_failed` sprawdź log aplikacji i dostęp do partycji rozruchowej przed kolejną próbą.

## Unified release versioning — od 2.8.13
Jedno wydanie ma jeden numer wersji dla runtime aplikacji, package/integracji i Card UI.
Manifest pełnego buildu musi spełniać `version == package_version == card_ui_version`.

Osobno wersjonowane paczki `dashboard_only` / `ui_only` nie są publikowane ani instalowane, ponieważ powodowały rozjazd wersji App/Card UI. Każda poprawka kart jest od tej wersji dostarczana jako kolejny pełny build.

Pełny build może wymagać restartu Home Assistant zgodnie z `restart_required`; restart Raspberry Pi jest wymagany tylko dla `restart_required: host`.

## Cooling-aware Phase B — od 2.8.15
Phase B nie sprawdza już wyłącznie relay/bridge/encje. Jeżeli użytkownik ma zapisany `custom1`, finalizacja aktualizacji wymaga także aktywnej siatki 1% (`max_state>=100`). Przy rozjeździe profilowym ZIP i backup pozostają zachowane, a Fan Profile Reconciliation naprawia brakujące artefakty boot bez pętli ponownych zapisów.
