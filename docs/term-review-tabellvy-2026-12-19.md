# Ordet tabellvy

Granskat 2026-12-19 efter Nextcloud Polls-raden `Table view`, som Hunspell-SV felmarkerade.

- **Bedömning:** `tabellvy` är en korrekt svensk sammansättning av `tabell` och `vy`; efterleden anger vyn som visar information i tabellform.
- **Normstöd:** Språkrådets Frågelåda beskriver att sammansättningar är vanliga och att ordböcker inte kan lista alla produktiva sammansättningar: <https://frageladan.isof.se/faqs/22119>. SAOL/SO beskriver *tabell* som en uppställning av uppgifter i rader och kolumner: <https://svenska.se/?q=tabell>.
- **Användningsbelägg:** svensk UI-lokalisering använder `tabellvy`, bland annat Nextcloud Polls (`Table view` → `Tabellvy`) och 3D Slicer (`Table View Controller` → `Kontrollenhet för tabellvy`).
- **Åtgärd:** Lägg till ordet i båda Hunspell-ordlistorna och i `test-words.txt`, så att ordet accepteras i vanlig gränssnittstext och i regressionstester.
