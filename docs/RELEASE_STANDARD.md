# SBC5 Control Center · Release notes / Opisy wydań

[Shared history / Wspólna historia](../RELEASE_NOTES.md) · [Release procedure / Procedura](RELEASE_AUTOMATION.md)

## English

The App maintains one `RELEASE_NOTES.md` for both repositories. Each version has a single level-two heading with its exact version number, followed by channel, date and download links. Entries run from newest to oldest. The integration receives a byte-identical copy.

- Write a short English summary and an equivalent Polish summary. Explain visible changes, limitations, required migration and restart. Include each change once.
- Use `### English` followed by `### Polski`. Keep the same scope in both languages. Reserve level-two headings for versions.
- The release workflow extracts the newest entry into its temporary artifact and uses it for both GitHub Releases. The App ZIP includes one copy of the complete history. The integration ZIP contains only the integration.
- Keep the categorized technical changelog for Home Assistant local updates. Keep installation instructions in the user guides.
- For a text correction, edit the shared entry and apply that section to both release pages. Preserve tags, channel and published binaries. Changes to shipped code require a new version.

## Polski

Aplikacja przechowuje jeden plik `RELEASE_NOTES.md` dla obu repozytoriów. Każda wersja ma jeden nagłówek drugiego poziomu z samym numerem. Pod nim znajdują się kanał, data i odnośniki do pobrania. Najnowszy wpis jest na górze. Integracja otrzymuje identyczną kopię.

- Napisz krótki opis angielski i równoważny polski. Wskaż widoczne zmiany, ograniczenia, wymaganą migrację i restart. Każdą zmianę podaj raz.
- Zachowaj kolejność `### English`, a następnie `### Polski`. Nagłówki drugiego poziomu są zarezerwowane dla numerów wersji.
- Proces wydania wyodrębnia najnowszy wpis i używa go na obu stronach GitHub Releases. ZIP aplikacji zawiera jedną kopię historii. ZIP integracji zawiera wyłącznie integrację.
- Zachowaj techniczny changelog dla aktualizacji lokalnych Home Assistant. Instrukcje instalacji umieszczaj w przewodnikach użytkownika.
- Przy korekcie tekstu popraw wspólny wpis i zaktualizuj opis na obu stronach. Zachowaj tagi, kanał i opublikowane paczki. Zmiana kodu wymaga nowej wersji.
