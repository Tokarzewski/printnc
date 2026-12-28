# Praca w printnc

Przeczytaj też: [CONTRIBUTING.md](CONTRIBUTING.md), [README.md](README.md).

## The factory

Tym repozytorium zarządza potok agentów: decyduje, pisze kod i konfigurację i ustawia to, czego wymaga praca. Zasady
są w `factory/`: przeczytaj stronę swojej roli w `factory/roles/` i stronę w `factory/workflows/`, która pasuje do
pracy. Start: `claude --agent lead`.

- Drugi agent, `reviewer`, przegląda każdą zmianę przed scaleniem (a second agent reviews every change).
- Po otwarciu pull requestu napraw nieudane sprawdzenia i odpowiadaj na komentarze aż do scalenia
  (after you open a pull request, fix failed checks and answer comments until it is merged).
- O scaleniu decyduje lead (the lead decides the merge): sprawdzenia zielone, przegląd bez otwartych uwag, GitHub
  pokazuje stan czysty.

## Ask first

Podejście, konfigurację, etykiety i ustawienia repozytorium lead rozstrzyga bez pytania. Właściciela pytaj tylko
przed:

- usunięciem danych, których nie da się odtworzyć, albo czegokolwiek, czego sam nie utworzyłeś;
- wpisaniem, utworzeniem lub zmianą haseł, kluczy i dostępów;
- wydaniem pieniędzy albo wysłaniem czegokolwiek poza organizację;
- zamówieniem części albo zmianą modelu, według którego części już wycięto;
- force-pushem.

Nigdy nie pomijaj hooków (`--no-verify`).

## Product principles

Komplet plików, z którego da się kupić części i zbudować frezarkę PrintNC V4.

## Design principles

Źródłem prawdy do zakupów jest kolumna `Ilość` w `BOM/BOM.xlsx`. Pliki generowane powstają tylko ze skryptów
(wyjątek: `02_bodies_vs_ilosc.md`, raport z Fusion).

## Security principles

Repozytorium jest publiczne: bez kluczy, danych osobowych i adresów.

## Check your work

Z katalogu głównego; po uruchomieniu `git diff` w `BOM/generated/` ma pokazywać tylko zamierzone zmiany:

```sh
py -3.14 skrypty/enrich_bom.py
py -3.14 skrypty/sekcje_montazowe.py
```
