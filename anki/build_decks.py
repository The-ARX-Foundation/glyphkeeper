"""Build Glyphkeeper Anki decks from anki/data.json.

    uv run --with genanki python anki/build_decks.py anki/data.json anki/decks

Writes decks/Glyphkeeper.apkg (every script, as subdecks), one .apkg per script, and a .csv per script.

Progress is kept across updates. Every note's GUID is derived from (deck key, glyph), and the model and
deck IDs are fixed constants. Re-importing a newer Glyphkeeper.apkg updates card text in place and never
resets anyone's review history. Never change MODEL_IDS, a deck key, or the GUID recipe, or everyone's
progress on that deck starts over.
"""
import csv, html, json, os, sys
import genanki

DECKS = {  # key: (subdeck path, kind)  kind: "glyph" = two-way glyph cards, "qa" = one-way question cards
    "bamum": ("Syllabaries::Bamum", "glyph"), "cherokee": ("Syllabaries::Cherokee", "glyph"),
    "cree": ("Syllabaries::Cree (Canadian Aboriginal)", "glyph"), "kana": ("Syllabaries::Japanese Kana", "glyph"),
    "linearb": ("Syllabaries::Linear B", "glyph"), "mende": ("Syllabaries::Mende Kikakui", "glyph"),
    "vai": ("Syllabaries::Vai", "glyph"), "yi": ("Syllabaries::Yi", "glyph"),
    "mandarin": ("Logographic::Mandarin (top characters)", "glyph"), "kanji": ("Logographic::Japanese Kanji N5", "glyph"),
    "egyptian": ("Logographic::Egyptian Hieroglyphs", "glyph"), "futhark": ("Runic::Elder Futhark", "glyph"),
    "asl": ("Signed::ASL Fingerspelling", "qa"), "circular": ("Circular::Nomai & Gallifreyan", "qa"),
    "zh_arx": ("Specialist::Mandarin · ARX vocabulary", "glyph"), "zh_haptic": ("Specialist::Mandarin · SCRIM haptics", "glyph"),
    "zh_opto": ("Specialist::Mandarin · SCRIM optoelectronics", "glyph"),
}
MODEL_IDS = {"glyph": 1765432101, "qa": 1765432102}   # fixed forever
def deck_id(key): return 1765400000 + sum(ord(c) * (i + 1) for i, c in enumerate(key)) % 99991  # stable per key

CSS = """
.card { font-family: "Noto Sans", "Noto Sans Symbols 2", "Noto Sans Bamum", "Noto Sans Cherokee", "Noto Sans Canadian Aboriginal",
  "Noto Sans Linear B", "Noto Sans Mende Kikakui", "Noto Sans Vai", "Noto Sans Yi", "Noto Sans Runic", "Noto Sans Egyptian Hieroglyphs",
  "Noto Sans CJK SC", "Noto Sans JP", system-ui, sans-serif; font-size: 20px; text-align: center; color: #1E1610; background: #F5EFE4; }
.nightMode.card, .night_mode .card { color: #EDE5D4; background: #1E1610; }
.glyph { font-size: 96px; line-height: 1.2; margin: 18px 0; }
.q { font-size: 22px; margin: 18px 0; }
.answer { font-size: 30px; color: #7A3A1A; margin: 10px 0; }
.nightMode .answer, .night_mode .answer { color: #E0A070; }
.extra { font-size: 15px; color: #7A6A55; max-width: 34em; margin: 8px auto; line-height: 1.45; }
.script { font: 11px/1 monospace; letter-spacing: .14em; text-transform: uppercase; color: #7A6A55; margin-top: 18px; }
"""
FIELDS = [{"name": "Glyph"}, {"name": "Answer"}, {"name": "Extra"}, {"name": "Script"}]
GLYPH_MODEL = genanki.Model(MODEL_IDS["glyph"], "Glyphkeeper · Glyph", fields=FIELDS, css=CSS, templates=[
    {"name": "Recognize (glyph → sound)", "qfmt": '<div class="glyph">{{Glyph}}</div><div class="script">{{Script}}</div>',
     "afmt": '{{FrontSide}}<hr id="answer"><div class="answer">{{Answer}}</div><div class="extra">{{Extra}}</div>'},
    {"name": "Recall (sound → glyph)", "qfmt": '<div class="answer">{{Answer}}</div><div class="script">{{Script}} · write or picture the glyph</div>',
     "afmt": '{{FrontSide}}<hr id="answer"><div class="glyph">{{Glyph}}</div><div class="extra">{{Extra}}</div>'}])
QA_MODEL = genanki.Model(MODEL_IDS["qa"], "Glyphkeeper · Q&A", fields=FIELDS, css=CSS, templates=[
    {"name": "Card", "qfmt": '<div class="q">{{Glyph}}</div><div class="script">{{Script}}</div>',
     "afmt": '{{FrontSide}}<hr id="answer"><div class="answer" style="font-size:22px">{{Answer}}</div><div class="extra">{{Extra}}</div>'}])

def main():
    data, out = json.load(open(sys.argv[1], encoding="utf-8")), sys.argv[2]
    os.makedirs(out, exist_ok=True)
    every = []
    for key, (sub, kind) in DECKS.items():
        cards = data.get(key) or []
        deck = genanki.Deck(deck_id(key), "Glyphkeeper::" + sub)
        label = sub.split("::")[-1]
        for c in cards:
            deck.add_note(genanki.Note(model=GLYPH_MODEL if kind == "glyph" else QA_MODEL,
                fields=[html.escape(c["g"]), html.escape(c["a"]), html.escape(c.get("x", "")), html.escape(label)],
                guid=genanki.guid_for("glyphkeeper", key, c["g"]), tags=["glyphkeeper", key]))
        every.append(deck)
        genanki.Package(deck).write_to_file(f"{out}/{key}.apkg")
        with open(f"{out}/{key}.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f); w.writerow(["glyph", "answer", "extra"]); [w.writerow([c["g"], c["a"], c.get("x", "")]) for c in cards]
        print(f"{key:10} {len(cards):4} notes  {'Glyphkeeper::' + sub}")
    genanki.Package(every).write_to_file(f"{out}/Glyphkeeper.apkg")
    print("all ->", f"{out}/Glyphkeeper.apkg", sum(len(d.notes) for d in every), "notes")

if __name__ == "__main__":
    main()
