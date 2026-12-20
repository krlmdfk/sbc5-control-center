# SBC5 Control Center · Publikacja na GitHub

[Wspólne informacje o wydaniach](RELEASE_NOTES.md) · [Procedura wydania](docs/RELEASE_AUTOMATION.md) · [Standard opisów](docs/RELEASE_STANDARD.md)

Aplikacja i [integracja HACS](https://github.com/krlmdfk/sbc5-control-center-integration) mają oddzielne paczki i jeden opis każdej wersji. Źródłem jest plik `RELEASE_NOTES.md` w tym repozytorium.

1. Sprawdź wynik **Validate build** na `main`. W **Actions → Publish SBC5 release** wybierz wersję, kanał, sposób restartu i podaj krótki opis EN i PL.
2. Uruchom próbę z `dry_run=true`. Sprawdź opis bieżącej wersji, ZIP i SHA-256 w artefakcie próbnym.
3. Po spełnieniu wymagań kanału uruchom publikację z tymi samymi danymi i `dry_run=false`. GitHub sprawdzi zgodność integracji i opublikuje obie paczki z tym samym opisem.

Przy korekcie tekstu zachowaj tagi, status wydania i opublikowane paczki. Nowy kod wymaga nowej wersji.
