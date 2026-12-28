#!/usr/bin/env python3
"""Instagram-Stories mit Sticker (Di/Do).

  python3 stories/bauen.py JJJJ-MM-TT ...   baut stories/<Datum>.jpg aus plan.json (ohne Datum: alle)
  python3 stories/bauen.py --live JJJJ-MM-TT  legt Bild und Sticker-Text als story.jpg und story.txt bereit
  python3 stories/bauen.py --pause            story.txt meldet: heute keine Story

heute.jpg (WhatsApp-Status) wird nie angefasst.
"""
import html, json, pathlib, shutil, subprocess, sys

HIER = pathlib.Path(__file__).resolve().parent
REPO = HIER.parent
VORLAGE = REPO / "vorlage"
PAUSE = "Heute keine Sticker-Story. Einfach abbrechen.\n"


def seite(s):
    e = {k: html.escape(v) for k, v in s.items() if isinstance(v, str)}
    groesse = 116 if len(s["headline"]) < 32 else 92
    klein = f'<p class="klein">{e["klein"]}</p>' if s["klein"] else ""
    quelle = f'<p class="quelle">{e["quelle"]}</p>' if s["quelle"] else ""
    return (VORLAGE / "story-sticker.html").read_text().format(
        groesse=groesse, klein=klein, quelle=quelle,
        pill=e["pill"], headline=e["headline"], orange=e["orange"])


def hinweis(s):
    zeilen = [f"Sticker: {s['sticker']}", f"Text: {s['sticker_text']}"]
    if s["antworten"]:
        zeilen.append("Antworten: " + " / ".join(s["antworten"]))
    if s["richtig"]:
        zeilen.append(f"Richtig: {s['richtig']}")
    if s.get("zusatz"):
        zeilen.append(s["zusatz"])
    return "\n".join(zeilen) + "\n"


def main(args):
    if args == ["--pause"]:
        (REPO / "story.txt").write_text(PAUSE)
        return
    plan = {s["datum"]: s for s in json.loads((HIER / "plan.json").read_text())}
    if args[:1] == ["--live"]:
        s = plan[args[1]]
        shutil.copyfile(HIER / f"{s['datum']}.jpg", REPO / "story.jpg")
        (REPO / "story.txt").write_text(hinweis(s))
        return
    for datum in args or plan:
        tmp = VORLAGE / "_story.html"  # neben dem Logo, damit der Bildpfad stimmt
        tmp.write_text(seite(plan[datum]))
        try:
            subprocess.run([str(VORLAGE / "render.sh"), str(tmp), str(HIER / f"{datum}.jpg")], check=True)
        finally:
            tmp.unlink()


if __name__ == "__main__":
    main(sys.argv[1:])
