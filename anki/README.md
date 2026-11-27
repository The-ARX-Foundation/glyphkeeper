# Glyphkeeper Anki decks

Study every Glyphkeeper script with [Anki](https://apps.ankiweb.net/), the free spaced-repetition app. Anki keeps your progress on your own device, and syncs it across devices if you use a free AnkiWeb account.

## Get the decks
- **Everything:** [`decks/Glyphkeeper.apkg`](decks/Glyphkeeper.apkg) has 836 notes and 1,621 cards, in subdecks by script.
- **One script:** each script has its own deck, e.g. [`cherokee.apkg`](https://github.com/The-ARX-Foundation/glyphkeeper/releases/latest/download/cherokee.apkg). Every script's deck is attached to the [latest release](https://github.com/The-ARX-Foundation/glyphkeeper/releases/latest) and is also in [`decks/`](decks/).
- **Spreadsheet:** a `.csv` file sits next to each deck, if you'd rather import it into another flashcard app.

Start with one script and import the full deck later. Cards share IDs, so Anki merges them without duplicates and keeps your progress.

Open the `.apkg` in Anki (File → Import, or double-click it). On phones, use AnkiDroid or AnkiMobile and import from Files.

| Deck | Notes | Cards ask |
|---|---:|---|
| Syllabaries · Bamum | 79 | glyph → sound, and sound → glyph |
| Syllabaries · Cherokee | 85 | same, with IPA |
| Syllabaries · Cree (Canadian Aboriginal) | 60 | same |
| Syllabaries · Japanese Kana | 92 | hiragana and katakana |
| Syllabaries · Linear B | 58 | same |
| Syllabaries · Mende Kikakui | 70 | same |
| Syllabaries · Vai | 74 | same |
| Syllabaries · Yi | 86 | same |
| Logographic · Mandarin (top characters) | 20 | character → pinyin and meaning |
| Logographic · Japanese Kanji N5 | 10 | character → meaning, on/kun readings |
| Logographic · Egyptian Hieroglyphs | 10 | sign → transliteration and meaning |
| Runic · Elder Futhark | 24 | rune → name and sound, with meaning and lore |
| Signed · ASL Fingerspelling | 26 | letter → handshape |
| Circular · Nomai & Gallifreyan | 25 | question → answer |
| Specialist · Mandarin vocab (ARX, SCRIM haptics, SCRIM optoelectronics) | 117 | word → pinyin and English |

## Your progress is safe when decks update
Every card has a permanent ID. When a new version of the decks comes out, import it over the old one. Anki updates the card text and **keeps your review history**. Don't delete the old deck first; just import.

## If a glyph shows as a box
Your device lacks a font for that script. Install the matching free [Noto](https://fonts.google.com/noto) font, for example *Noto Sans Cherokee*, *Noto Sans Bamum*, *Noto Sans Linear B*, *Noto Sans Mende Kikakui*, *Noto Sans Vai*, *Noto Sans Yi*, *Noto Sans Runic* or *Noto Sans Egyptian Hieroglyphs*. The cards already ask for them by name. Desktop Anki picks up installed fonts. On phones, AnkiDroid can load fonts from its `fonts` folder.

## Rebuild the decks (maintainers)
The decks are generated from the site pages, so they stay in step with them:

```sh
node anki/extract.js . anki/data.json                                       # read every script's data from the pages
uv run --with genanki python anki/build_decks.py anki/data.json anki/decks  # write .apkg + .csv
```

When you add a new script, add it to `extract.js` and to `DECKS` in `build_decks.py`. Never rename an existing deck key or change the GUID recipe, or everyone's progress on that deck resets.
