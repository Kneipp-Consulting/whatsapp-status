#!/usr/bin/env python3
"""Legt heute.jpg, story.jpg und story.txt für den richtigen Tag bereit.

  python3 umschalten.py             umschalten
  python3 umschalten.py --pruefen   nur prüfen, ob der richtige Stand bereitliegt (Exit 1, wenn nicht)
  --jetzt 2026-12-29T21:00          so tun, als wäre es diese Uhrzeit in Berlin (für Tests)

Läuft über .github/workflows/umschalten.yml. Ab 19 Uhr (Berlin) gilt der nächste Tag.
Der Zieltag hängt nur von der Uhrzeit ab, deshalb schaden verspätete oder doppelte Läufe nicht.

WhatsApp-Status (Mo/Mi/Fr): archiv/<Datum>.jpg wird heute.jpg. An anderen Tagen bleibt heute.jpg.
Sticker-Story: Eintrag in stories/plan.json. Ohne Eintrag meldet story.txt „keine Sticker-Story“.
Ein Eintrag mit "gesperrt": "<Grund>" geht nicht live, bis das Feld entfernt ist.
"""
import argparse, datetime, filecmp, json, sys, zoneinfo

sys.dont_write_bytecode = True
from stories import bauen

REPO = bauen.REPO
BERLIN = zoneinfo.ZoneInfo("Europe/Berlin")
WECHSEL = 19
STATUSTAGE = (0, 2, 4)


def zieltag(jetzt):
    return jetzt.date() + datetime.timedelta(days=jetzt.hour >= WECHSEL)


def story_am(tag):
    plan = json.loads((REPO / "stories/plan.json").read_text())
    return next((s for s in plan if s["datum"] == str(tag) and not s.get("gesperrt")), None)


def umschalten(tag):
    bild = REPO / f"archiv/{tag}.jpg"
    if tag.weekday() in STATUSTAGE and bild.exists():
        (REPO / "heute.jpg").write_bytes(bild.read_bytes())
    bauen.main(["--live", str(tag)] if story_am(tag) else ["--pause"])


def fehler(tag):
    liste = []
    if tag.weekday() in STATUSTAGE:
        bild = REPO / f"archiv/{tag}.jpg"
        if not bild.exists():
            liste.append(f"WhatsApp-Status: archiv/{tag}.jpg fehlt, heute.jpg zeigt ein altes Bild")
        elif not filecmp.cmp(bild, REPO / "heute.jpg", shallow=False):
            liste.append(f"WhatsApp-Status: heute.jpg ist nicht das Bild für {tag}")
    text = (REPO / "story.txt").read_text()
    story = story_am(tag)
    if story:
        if text != bauen.hinweis(story):
            liste.append(f"Sticker-Story: story.txt passt nicht zu {tag}")
        if not filecmp.cmp(REPO / f"stories/{tag}.jpg", REPO / "story.jpg", shallow=False):
            liste.append(f"Sticker-Story: story.jpg ist nicht das Bild für {tag}")
    elif text != bauen.PAUSE:
        liste.append(f"Sticker-Story: am {tag} ist keine geplant, story.txt meldet aber eine")
    return liste


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--pruefen", action="store_true")
    p.add_argument("--jetzt", type=datetime.datetime.fromisoformat)
    a = p.parse_args()
    tag = zieltag(a.jetzt or datetime.datetime.now(BERLIN))
    if not a.pruefen:
        umschalten(tag)
    liste = fehler(tag)
    print(f"Zieltag {tag}:", "alles bereit" if not liste else "Fehler")
    for f in liste:
        print(f"::error::{f}")
    return bool(liste) and a.pruefen


if __name__ == "__main__":
    sys.exit(main())
