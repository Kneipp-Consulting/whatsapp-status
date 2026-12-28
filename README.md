# WhatsApp-Status Hausenergie Partner

`heute.jpg` ist das aktuelle Status-Bild (1080 × 1920). Der iPhone-Kurzbefehl lädt es Mo, Mi und Fr um 7:30 von
https://raw.githubusercontent.com/Kneipp-Consulting/whatsapp-status/main/heute.jpg

- `archiv/` – alle bisherigen Bilder, benannt nach Postingdatum
- `vorlage/` – HTML-Vorlage im Hausenergie-Partner-Design, Logos, Render-Skript

## Sticker-Stories für Instagram (Di/Do)

`story.jpg` und `story.txt` gehören zum Kurzbefehl „Hausenergie Story“: das Bild ohne Sticker und der Text zum Eintippen.
https://raw.githubusercontent.com/Kneipp-Consulting/whatsapp-status/main/story.jpg

- `stories/plan.json` – Termine, Texte und Antworten
- `stories/bauen.py` – baut die Bilder und legt mit `--live JJJJ-MM-TT` das nächste bereit

## Umschalten ohne Claude

`.github/workflows/umschalten.yml` startet mehrmals pro Nacht `umschalten.py`. Ab 19 Uhr (Berlin) liegt das Bild für den nächsten Tag bereit:

- Mo/Mi/Fr: `archiv/JJJJ-MM-TT.jpg` wird `heute.jpg`. Bilder dürfen dort schon vorab liegen.
- Sticker-Story: Eintrag in `stories/plan.json` wird `story.jpg` und `story.txt`, sonst meldet `story.txt`, dass keine Story dran ist.
- `"gesperrt": "<Grund>"` in `plan.json` hält eine Story zurück, bis das Feld entfernt ist.
- Ein Bild ändern: Datei in `archiv/` oder `stories/` ersetzen und auf `main` pushen, dann wird sofort neu umgeschaltet.
- Prüfen: `python3 umschalten.py --pruefen`
