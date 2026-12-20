# Przygotowanie i podgląd opisu wydania

[Publikacja w GitHub Actions](RELEASE_AUTOMATION.md) · [Historia EN/PL](../RELEASE_NOTES.md)

W katalogu aplikacji wyświetl opis bieżącej wersji poleceniem

```bash
version=$(python -c 'import json; print(json.load(open("local_apps/sbc5_control_center/release.json"))["version"])')
python scripts/release_notes.py "$version"
```

Aby wyświetlić wcześniejszy wpis, użyj np. `python scripts/release_notes.py 3.3.8 --historical`. Polecenie nie zmienia repozytorium.

Lokalny skrypt `scripts/release_easy.py prepare` przygotowuje zmiany w obu repozytoriach. Wymaga czystych kopii roboczych. Opcja `--push` wysyła zatwierdzone zmiany na GitHub. Do publikacji paczek korzystaj ze skoordynowanego procesu **Publish SBC5 release** na odpowiedniej wersji źródłowej.

Oba repozytoria muszą zawierać identyczny `RELEASE_NOTES.md`. Przy ponowieniu publikacji zachowaj wcześniej utworzone paczki i tagi.
