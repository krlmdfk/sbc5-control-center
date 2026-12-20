# Publikacja aplikacji i integracji HACS

[Wspólna historia wydań](../RELEASE_NOTES.md) · [Procedura publikacji](RELEASE_AUTOMATION.md) · [Wymagania integracji](https://github.com/krlmdfk/sbc5-control-center-integration/blob/main/PUBLISHING.md)

Aplikację `sbc5_control_center` instalujesz w Home Assistant Apps. Integrację `custom_components/sbc5_control_center` udostępnia osobne repozytorium HACS. Znacznik `.hacs_managed` umożliwia aplikacji rozpoznanie instalacji zarządzanej przez HACS.

## Przepływ wydania

1. Repozytorium aplikacji zawiera kod integracji, szablony README i jeden plik `RELEASE_NOTES.md`.
2. `scripts/release_prepare.py` aktualizuje wersję i dodaje wpis angielski oraz polski. `scripts/sync_hacs_repo.py` kopiuje integrację i historię do repozytorium HACS.
3. Po walidacji obu komponentów GitHub publikuje ten sam opis na dwóch stronach wydania. Aplikacja i HACS zachowują własne paczki instalacyjne.

Przy zmianie szablonu README lub strony informacyjnej zmień również plik w `distribution/hacs/`. Kolejna synchronizacja odtworzy dokumentację na podstawie tych szablonów.

[Licencja](../LICENSE) · [Znaki towarowe](../TRADEMARKS.md) · [Informacje prawne](../LEGAL.md)
