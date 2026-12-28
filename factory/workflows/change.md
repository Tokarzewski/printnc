---
name: Change
does: prowadzi cel do scalonej zmiany, którą widziano działającą
starts: cel od właściciela albo pozycja z "Find work"
done: zmiana jest scalona i działa, a drugi agent nie ma otwartych uwag
---
# Change

## 1. Decide
- By: lead

Zapisz oczekiwany wynik, podejście, sposób sprawdzenia i cofnięcia. Otwarte wybory rozstrzygnij sam i zanotuj powód.

## 2. Build
- By: builder
- Uses: check

Kod, konfiguracja, testy i dokumentacja razem. Uruchom sprawdzenie.

## 3. Review
- By: reviewer
- Uses: check
- Next: build, when a finding breaks something
- Next: merge, when nothing is open

Nowa sesja, która tego nie pisała. Po trzech rundach z tym samym rodzajem uwag lead zmienia podejście.

## 4. Merge
- By: lead
- Uses: check
- Asks: the owner, only when it touches something under "Ask first" in `AGENTS.md`
- Next: build, when a check is red
- Next: see-it-work, when it is merged

Otwórz pull request i usuń przyczyny czerwonych sprawdzeń. Scal po zielonych sprawdzeniach. Scal dokładnie ten
commit, który był przeglądany.

## 5. See it work
- By: lead
- Uses: check
- Next: build, when it does not work, after reverting the change if it does harm
- Next: end, when it was seen working

Po scaleniu uruchom sprawdzenie na `main` i użyj zmienionej części tak, jak użytkownik.
