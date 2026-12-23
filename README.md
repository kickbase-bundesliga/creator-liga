# Kickbase Creator Liga

Webseite der Kickbase Creator Liga (Rückrunde 26/27): https://kickbase-bundesliga.github.io/creator-liga/

- `config/liga.json` – Liga-ID, Spieltage, Regeln, Abgaberegeln (1000+ → Top 3, Hidden Gem in Top 3 → Top 4), Frist
- `config/draft.json` – Draftboard der Rückrunde (3 Runden + Hidden Gem)
- `scripts/liga_sammeln.py` – holt die Daten von Kickbase nach `liga/daten/`
- `scripts/liga_auswerten.py` – Tabelle, Abgabeliste, Bumstabelle, Transfers
- `scripts/liga_webseite.py` + `liga_vorlage.html` – baut `liga/webseite/index.html`
- Workflow „Creator-Liga“ läuft automatisch (täglich nach der Abrechnung, Di nach der Frist, So/Mo vorläufig) oder manuell über Actions → Run workflow.

Ausnahmen/Korrekturen: in `config/liga.json` unter `ausnahmen` ( `{"st": 16, "manager": "<ID>", "grund": "..."}` ) bzw. `hidden_gems` ( `{"<Manager-ID>": "<Spieler-ID>"}` ), falls ein Hidden Gem nicht automatisch erkannt wird.
