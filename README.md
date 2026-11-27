# Glyphkeeper

Study pages, flashcards and spaced repetition for the world's writing systems. A project of [The ARX Foundation](https://www.thearxfoundation.org/).

**Use it:** <https://www.thearxfoundation.org/glyphkeeper/>

Each script gets an interactive study page with its history, a character chart and practice drills. One SM-2 spaced-repetition engine (the Anki algorithm) tracks what you know across every script. Everything runs in your browser and progress is saved on your device. There are no accounts and no server.

## Status

12 of 24 core scripts are complete, plus 7 extras (circular and fictional scripts, ciphers, ASL fingerspelling and specialist Mandarin vocabulary). [`scripts.json`](scripts.json) is the single record of what's done. Mandarin, Kanji and Egyptian are partial: 20, 10 and 10 characters so far (#13). The 12 scripts still to build are open [issues](../../issues), each with a done-when checklist.

| Completed | Page |
|---|---|
| Bamum, Cherokee, Japanese Kana, Yi, Vai, Cree syllabics, Mende Kikakui, Linear B | `learn/` |
| Chinese Hanzi, Japanese Kanji, Egyptian Hieroglyphs | `study/review.html` |
| Elder Futhark | `elder-futhark.html` |
| Nomai, Circular Gallifreyan, Trithemian ciphers, ASL fingerspelling | top level |

## Anki decks

Every script is also an [Anki](https://apps.ankiweb.net/) deck, so you can study on your phone and keep your progress: **[download Glyphkeeper.apkg](https://github.com/The-ARX-Foundation/glyphkeeper/releases/latest/download/Glyphkeeper.apkg)** (836 notes, 1,621 cards). Single-script decks and CSVs are in [`anki/decks/`](anki/decks/); see [`anki/README.md`](anki/README.md).

## Layout

```
index.html        master index (start here)
catalog.html      all 24 core scripts
tracker.html      mission control: progress by script
learn/            one standalone learner per script
study/            review session, SR dashboard, flashcards
vocab/            Mandarin word lists
scripts.json      status registry
anki/             Anki deck builder and decks
docs/TODO.md      what's done and what's next
docs/TRANSFER.md  the original Phase 1 handoff spec
```

Every page is a single self-contained HTML file. To run it locally, serve the folder (for example `python3 -m http.server`) and open `index.html`.

## Contributing

Pick an open issue, build the learner as one HTML file in `learn/` following an existing one (`learn/cherokee.html` is a good model), add it to `scripts.json` and the index, and open a pull request. Questions go in [Discussions](https://github.com/The-ARX-Foundation/www.thearxfoundation.org/discussions).
