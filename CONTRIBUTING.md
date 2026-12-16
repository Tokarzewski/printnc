# Jak wprowadzać zmiany w printnc

Jak zmiany trafiają do tego repozytorium. Opis projektu, struktura katalogów, pipeline BOM i
skrypty są w [README.md](README.md); tego tu nie powtarzamy.

## Język

README, notatki i opisy w repozytorium są po polsku; nowe dokumenty też piszemy po polsku.
Komunikaty commitów mogą być po polsku albo po angielsku, ale opisowe (nie `update`, `push`,
`dd`).

## Gałęzie i commity

- Pracuj na gałęzi `<typ>/<opis>`, np. `docs/contributing-close-out` albo `fix/bom-loader`, i
  otwieraj pull request. Nie wypychaj zmian prosto na `main`.
- Temat commita: krótkie zdanie w trybie rozkazującym, które mówi, co się zmieniło, np.
  `BOM: remove merged cells from BOM.xlsx`. Jeśli zmiana dotyczy zgłoszenia, podaj jego numer
  (`Issues #1-#10: ...`, `Closes #N` w opisie pull requestu).
- Zadania śledzimy jako [GitHub Issues](https://github.com/Tokarzewski/printnc/issues); notatki
  z zadaniami zamieniamy na zgłoszenia, zamiast trzymać je w plikach.

## Pliki i skrypty

- Źródłem prawdy do zakupów jest kolumna `Ilość` w `BOM/BOM.xlsx`, nie liczba brył w Fusion
  (zgłoszenie #2).
- Pliki w `BOM/generated/` są generowane skryptami z `skrypty/`. Po zmianie `BOM.xlsx` albo
  skryptu wygeneruj je ponownie zamiast poprawiać ręcznie.
- Skrypty uruchamiaj z katalogu głównego repo zwykłym CPythonem (`py -3.14`), nie wersją
  free-threaded `3.14t`.
- Nie commituj plików tymczasowych Office (`~$*.xlsx`, `~$*.docx`) ani dużych plików
  wynikowych, których da się odtworzyć skryptem.

## Zamykanie sesji

Zanim zakończysz sesję, która zmieniła to repozytorium, niezależnie od tego, czy jesteś
człowiekiem, czy agentem:

1. Wypisz każdą zasadę, decyzję lub konwencję, którą właściciel podał w trakcie sesji, a która
   nie jest jeszcze zapisana w tym pliku ani w instrukcjach dla agentów w repozytorium.
   Przykłady: nazewnictwo, ścieżki, kroki wydania, narzędzia, których należy unikać.
2. Zapisz każdą z nich w tej samej zmianie albo otwórz zgłoszenie, jeśli wymaga dyskusji.
   Zasada, która istnieje tylko w czacie, ginie przy następnym limicie kontekstu.
3. Jeśli praca zostaje w połowie, dodaj w opisie pull requestu krótką, datowaną notatkę
   przekazania: co trafiło do repozytorium, co zostało uruchomione, a co nie, co jest jeszcze
   otwarte i JEDNO następne działanie.
4. W końcowym raporcie napisz, które zasady zapisałeś i gdzie, a których nie.
