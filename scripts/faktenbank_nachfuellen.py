"""Faktastisch: Faktensammlung taeglich kostenlos auffuellen (laeuft auf GitHub).

Ziel: mindestens ZIEL frische Fakten (Titel noch nie gepostet). Neue Fakten
landen in src/faktenbank_neu.py; local_content.py nimmt sie in die Auswahl.
Jeder Fakt muss zwei Wikipedia-Artikel nennen; das Skript laedt sie und ein
zweiter Aufruf - moeglichst bei einem anderen Anbieter - prueft jeden Satz
gegen diesen Text (ki_kern.py: Groq, Mistral, Gemini im Gratis-Kontingent).
Pro Lauf hoechstens PRO_LAUF neue Fakten, damit die Tageslimits reichen.
Exitcode 0, auch wenn das Ziel nicht erreicht wird - dann meldet der Lauf
nur, wie viele fehlen.

    python scripts/faktenbank_nachfuellen.py            # auffuellen
    python scripts/faktenbank_nachfuellen.py --anzahl 3 # kleiner Test
"""
import argparse
import os
import random
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(WURZEL / "src"))
sys.path.insert(0, str(WURZEL / "scripts"))

import ki_kern as g  # noqa: E402
import history  # noqa: E402
import local_content  # noqa: E402
from generate_content import CATEGORY_WEIGHTS  # noqa: E402

NEU_DATEI = WURZEL / "src" / "faktenbank_neu.py"
ZIEL = int(os.environ.get("FAKTEN_ZIEL", "45"))
PRO_LAUF = int(os.environ.get("PRO_LAUF", "10"))
PRO_AUFRUF = 2
MAX_RUNDEN = 12

AUFTRAG = """Du schreibst Fakten fuer den deutschen YouTube-Shorts-Kanal "Faktastisch".
Schreibe NUR Fakten, die gut belegt sind und genau so in einem
Wikipedia-Artikel stehen. Jeder Fakt wird automatisch gegen diesen Artikel
geprueft - steht etwas nicht drin, fliegt er raus. Lieber weniger Fakten als
ein unsicherer. Keine Zahl, die du nicht sicher weisst.

Schreibe {anzahl} neue Fakten aus der Kategorie "{kategorie}".

Diese Themen liefen schon - nimm keines davon, auch nicht mit neuem Titel:
{schon}

Format je Fakt:
- title: hoechstens 55 Zeichen, deutsch, macht neugierig, stimmt aber genau.
  Gut liefen z. B.: "Australien verlor einen Krieg gegen Emus",
  "Saturn wuerde in Wasser schwimmen". Keine Clickbait-Luegen.
- hook: ein Satz, hoechstens 60 Zeichen.
- body: 60 bis 95 Woerter, gesprochenes Deutsch, kurze Saetze, Zahlen und
  Namen genau. Keine Uebertreibung.
- cta: eine Frage an die Zuschauer.
- tags: 5 deutsche Schlagwoerter.
- sources: 1-2 echte Quellen als "Herausgeber: Titel" (z. B. NASA, Britannica).
- wikipedia: 1-2 exakte Artikeltitel mit Sprachkuerzel, in denen alle Angaben
  stehen, z. B. ["de:Emu-Krieg", "en:Emu War"].
- image_prompts: genau 4 englische Bildbeschreibungen, jede endet mit ", no text".

Antworte NUR mit einem JSON-Array dieser Objekte in einem ```json Block.
Jedes Objekt hat zusaetzlich "category": "{kategorie}"."""


def frische(alle):
    gepostet = {t.lower() for t in history.all_titles()}
    return [f for f in alle if f["title"].lower() not in gepostet]


def gleicher_kern(titel, bekannt):
    import re
    def kern(t):
        return set(re.findall(r"[a-zäöüß]{3,}", t.lower())) - set(
            "der die das ein eine auf für mit von aus dem den sich sind als ihr sein ist und wie "
            "bei zum zur kann auch als hat war länger weniger mehr kürzer".split())
    neu = kern(titel)
    if len(neu) < 3:
        return False
    for alt in bekannt:
        andere = kern(alt)
        if len(neu & andere) >= 3 and len(neu & andere) / len(neu | andere) >= .7:
            return True
    return False


def gueltig(f, bekannt):
    pflicht = ("title", "hook", "body", "cta", "tags", "sources", "image_prompts", "category")
    if any(not f.get(k) for k in pflicht):
        return "Feld fehlt"
    if f["title"].lower() in bekannt or gleicher_kern(f["title"], bekannt):
        return "Titel schon bekannt"
    if len(f["title"]) > 70:
        return "Titel zu lang"
    woerter = len(str(f["body"]).split())
    if not 45 <= woerter <= 120:
        return f"Text {woerter} Woerter"
    if f["category"] not in CATEGORY_WEIGHTS:
        return "unbekannte Kategorie"
    if not isinstance(f["image_prompts"], list) or len(f["image_prompts"]) != 4:
        return "image_prompts"
    if not isinstance(f["sources"], list) or not isinstance(f["tags"], list):
        return "sources/tags"
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--anzahl", type=int, help="hoechstens so viele neue Fakten")
    args = ap.parse_args()

    try:
        from faktenbank_neu import NEU
    except ImportError:
        NEU = []
    NEU = list(NEU)
    fehlend = max(0, ZIEL - len(frische(local_content.FACTS)))
    fehlend = min(fehlend, PRO_LAUF)
    if args.anzahl is not None:
        fehlend = args.anzahl
    frisch_vorher = len(frische(local_content.FACTS))
    print(f"Frische Fakten: {frisch_vorher}, Ziel {ZIEL}, fehlen {fehlend}")
    if not fehlend:
        g.bericht("Faktastisch", frisch_vorher, 0, 0, 12, 6)
        return

    bekannt = {t.lower() for t in history.all_titles()} | {f["title"].lower() for f in local_content.FACTS}
    schon = sorted(bekannt)
    neu, verworfen = [], 0
    for runde in range(MAX_RUNDEN):
        if len(neu) >= fehlend:
            break
        namen = list(CATEGORY_WEIGHTS)
        kategorie = random.choices(namen, weights=[CATEGORY_WEIGHTS[n] for n in namen])[0]
        print(f"Runde {runde + 1}: {kategorie}")
        vorschlaege = g.erzeugen(AUFTRAG.format(
            anzahl=min(PRO_AUFRUF, fehlend - len(neu)), kategorie=kategorie,
            schon="\n".join(f"- {t}" for t in schon[-150:])))
        for f in vorschlaege:
            if len(neu) >= fehlend:
                break
            f["category"] = kategorie
            grund = gueltig(f, bekannt)
            if grund:
                verworfen += 1
                print(f"  verworfen ({grund}): {f.get('title')}")
                continue
            stichworte = f"{f['title']} {f['body']}"
            belege = "\n\n".join(f"[{w}]\n{g.wiki_text(w, stichworte)}"
                                 for w in (f.get("wikipedia") or [])[:2])
            if len(belege) < 400:
                verworfen += 1
                print(f"  verworfen (kein Wikipedia-Artikel gefunden): {f['title']}")
                continue
            ok, warum = g.pruefen(
                {k: f[k] for k in ("title", "hook", "body")},
                "The text is German, the reference may be German or English. "
                "The title must be accurate, not misleading.",
                zusatz=f"REFERENCE TEXT (Wikipedia):\n{belege}\n")
            if not ok:
                verworfen += 1
                print(f"  Pruefung nein: {f['title']} - {warum}")
                continue
            print(f"  + {f['title']}")
            eintrag = {k: f[k] for k in ("category", "title", "hook", "body", "cta", "tags",
                                         "sources", "image_prompts")}
            neu.append(eintrag)
            bekannt.add(f["title"].lower())
            schon.append(f["title"].lower())

    if neu:
        g.schreibe_modul(NEU_DATEI, "NEU", NEU + neu,
                         "Automatisch geschriebene, gegen Wikipedia gepruefte Fakten "
                         "(scripts/faktenbank_nachfuellen.py). Nicht von Hand ordnen.")
    print(f"Ergebnis: {len(neu)} neu, {verworfen} verworfen, "
          f"noch fehlend {max(0, fehlend - len(neu))}")
    g.bericht("Faktastisch", frisch_vorher, len(neu), fehlend, 12, 6)


if __name__ == "__main__":
    main()
