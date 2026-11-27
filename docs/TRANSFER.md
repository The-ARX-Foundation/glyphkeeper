# Glyphkeeper — Transfer Document
## ARX Foundation · Project Handoff for Claude Code

**Date:** 2026-03-15  
**Status:** Phase 1 COMPLETE · 8/24 scripts live  
**Author:** Landon Dahle (ARX Foundation) + Claude  

---

## What Is Glyphkeeper?

An open-source suite of interactive learners for 24 of the world's most visually compelling writing systems — syllabaries, logograms, abugidas, pictographic scripts, and ancient/undeciphered systems. Each script gets a standalone HTML file with:

- **History tab** — Cultural context, origin story, inventor biography, suppression/revival narrative
- **Syllabary/Chart tab** — Full character grid organized by consonant families or vowel columns, click-to-detail
- **Practice tab** — Three drill modes: Glyph→Sound flashcards, Sound→Glyph reverse flashcards, 4-option Quiz

The endgame (Phase 5) is **translational models between all character sets** — phonetic bridging via IPA, cross-script mappings, and LLM-native character set support. The **Global Lexicon**: every writing system as a first-class citizen in computation.

---

## File Inventory

### Infrastructure
| File | Purpose |
|------|---------|
| `glyphkeeper.html` | Landing page / hub — 24 script cards with filters, status badges, origin teasers |
| `glyphkeeper-tracker.html` | Mission Control dashboard — live stats, per-script progress rows, roadmap |

### Phase 1: Syllabaries (8/8 COMPLETE ✅)
| File | Script | Characters Mapped | Total | Coverage | Design Theme |
|------|--------|-------------------|-------|----------|--------------|
| `bamum-learner.html` | Bamum (Cameroon) | 80 | 80 | 100% | "Copper Sorts" — warm hammered-metal, mahogany, copper/amber |
| `cherokee-learner.html` | Cherokee (N. America) | 85 | 85 | 100% | "Talking Leaves" — Appalachian forest greens, bark brown, gold-leaf |
| `kana-learner.html` | Japanese Kana | 92 | 92 | 100% | "墨 Sumi" — ink-on-paper minimalism, indigo accents |
| `yi-learner.html` | Yi / Nuosu (China) | 80 | 1,165 | 7% | Deep ultraviolet/purple, mystic mountain energy |
| `vai-learner.html` | Vai (Liberia) | 70 | 300 | 23% | Warm amber/gold, West African earth tones |
| `cree-learner.html` | Canadian Aboriginal | 55 | 160 | 34% | Arctic teal, northern ice |
| `mende-learner.html` | Mende Kikakui (Sierra Leone) | 70 | 195 | 36% | Terracotta/sienna, Sierra Leone earth |
| `linearb-learner.html` | Linear B (Bronze Age Greece) | 59 | 87 | 68% | Sandy clay, burnt umber, Aegean blue |

### Phase 2: Logographic & Pictographic (0/6 — NEXT)
| Script | Target Chars | Key Challenge | Notes |
|--------|-------------|---------------|-------|
| Chinese Hanzi | ~3,500 common | Massive scope | Radicals-first teaching approach, phased rollout |
| Japanese Kanji | ~2,136 jōyō | On/kun dual readings | Can share radical system with Hanzi |
| Egyptian Hieroglyphs | ~1,000 | Mix of logographic/alphabetic/determinative | Gardiner classification, needs hieroglyph font |
| Cuneiform | ~600 | Wedge composition system | Sumerian + Akkadian values |
| Maya Glyphs | ~800 | Partial Unicode, glyph-block composition | Research-heavy, may need image-based approach |
| Naxi Dongba | ~1,400 | NOT IN UNICODE | Only living pictographic script, custom font or SVG needed |

### Phase 3: Abugidas & Unique Systems (0/7)
| Script | Target | Notes |
|--------|--------|-------|
| Ge'ez (Ethiopic) | 231 | 33 consonants × 7 vowel forms, highly systematic |
| Tibetan | 30+ | Stacking consonant clusters, needs conjunct handling |
| Devanagari | 47 | Shirorekha headline system |
| Korean Hangul | 24 | Featural alphabet, syllable block assembly |
| Sundanese | 32 | Brahmi-derived, revitalizing |
| Georgian | 33 | Unique lineage, UNESCO heritage |
| N'Ko | 27 | Right-to-left, growing digital adoption |

### Phase 4: Ancient & Undeciphered (0/3)
| Script | Target | Notes |
|--------|--------|-------|
| Phoenician | 22 | Ancestor of most modern alphabets, small set, quick build |
| Linear A | ~77 | UNDECIPHERED — "mystery mode" learner |
| Elder Futhark | 24 | Rune names + symbolic meanings layer |

### Phase 5: Translational Models & Global Lexicon
- Map every script's syllable/character inventory to IPA
- Build cross-script phonetic bridges
- Train translational mappings for LLM utilization
- Goal: any concept expressible in any script, code-native

### Phase 6: Open Source & Community
- Package as ARX Foundation open-source project
- Progressive web app with offline support
- Invite native speakers for corrections + audio recordings
- Pitch to language revitalization programs

---

## Architecture & Conventions

### Per-Learner Structure
Each learner is a **single self-contained HTML file** — no build tools, no dependencies beyond Google Fonts (Noto Sans [Script] for glyph rendering). This is intentional: maximum portability, works offline once cached, can be dropped into any static host.

```
[learner].html
├── <style> — Full CSS with CSS variables for theming
├── <body>
│   ├── .header — Script name in native + English, subtitle with char count / inventor / date
│   ├── .nav — Three tabs: History | Syllabary/Chart | Practice
│   ├── #history — Cultural narrative, timeline, how-it-works
│   ├── #chart — Character grid (table or card grid), click-to-detail overlay
│   ├── #practice — Mode selector + flashcard/quiz area + score bar
│   └── .footer — Attribution links
└── <script> — Character data array, navigation, chart builder, practice engine
```

### Design Principles
1. **Every script gets a unique color palette and design theme** — no two learners look alike
2. **Bold aesthetic choices, not generic AI defaults** — each theme is inspired by the script's cultural context
3. **Noto Sans [Script] from Google Fonts** for glyph rendering in all cases where available
4. **Dark backgrounds** throughout — easier on the eyes for study sessions
5. **Data lives in a flat JS array** at the top of each file — easy to expand character sets

### Character Data Format
```javascript
// Varies slightly per script, but generally:
{ glyph: 'ꚠ', phonetic: 'a', code: 'A6A0', group: 'Vowels' }
// or
{ g: '𐀀', rom: 'a', row: '(vowel)' }
```

### Tracker Data Format
The tracker (`glyphkeeper-tracker.html`) has a master `SCRIPTS` array:
```javascript
{
  id: 1,
  name: 'Bamum',
  native: 'ꚠ ꚡ ꚢ ꚣ',
  glyph: 'ꚠ',
  region: 'Cameroon',
  status: 'live',        // 'live' | 'planned' | 'research'
  type: 'Syllabary',
  totalChars: 80,         // Total characters in the full script
  mappedChars: 80,        // Characters we've mapped with phonetic data
  builtChars: 80,         // Characters in the built learner
  file: 'bamum-learner.html',
  category: 'syllabaries', // 'syllabaries' | 'logographic' | 'abugida' | 'ancient'
  notes: 'Full modern syllabary...'
}
```

Stats recompute automatically from this array. To update: edit the array, bump `status`/`mappedChars`/`builtChars`, add `file` path.

---

## Expansion Priorities (for Claude Code)

### Immediate Next Steps (Phase 2)
1. **Phoenician** (22 chars) and **Elder Futhark** (24 chars) — small sets, quick wins, could knock out Phase 4 early
2. **Hangul** (24 letters) and **N'Ko** (27 letters) — small beginner-friendly sets
3. **Ge'ez** (231 syllables) — highly systematic 33×7 grid, beautiful to display
4. **Egyptian Hieroglyphs** — high visual impact, start with Gardiner's uniliterals (26 signs)
5. **Chinese Hanzi** — biggest lift, start with HSK1 (174 characters) as a starter module

### Character Coverage Expansion
Several Phase 1 learners have partial coverage that should be expanded:
- **Yi**: 80/1,165 (7%) — add more consonant families, aim for 200+ starter set
- **Vai**: 70/300 (23%) — add remaining consonant series (gb, kp, mb, nd, ng, ny, etc.)
- **Cree**: 55/160 (34%) — add long vowel forms, w-modified series
- **Mende**: 70/195 (36%) — add remaining consonant series (f, g, gb, h, j, k, kp, etc.)

### Technical Improvements
- **Persistent storage**: Use localStorage or the Anthropic storage API for spaced repetition scoring across sessions
- **Audio**: Add pronunciation audio (Web Speech API as placeholder, real recordings from native speakers later)
- **Drawing practice**: Canvas-based stroke order practice for complex scripts
- **Progress tracking**: Cross-script progress dashboard showing mastery per character
- **IPA layer**: Every character mapped to IPA — the foundation for Phase 5 translational models

---

## Key Research Sources
- **Unicode Charts**: https://www.unicode.org/charts/
- **Omniglot**: https://www.omniglot.com/writing/
- **Endangered Alphabets Project**: https://www.endangeredalphabets.net/
- **ScriptSource (SIL)**: https://scriptsource.org/
- **r12a Orthography Notes**: https://r12a.github.io/scripts/
- **Noto Fonts**: https://fonts.google.com/noto (primary glyph rendering)

---

## Philosophy

> "Every writing system as a first-class citizen in computation."

Glyphkeeper isn't just a language learning app. It's infrastructure for the **Global Lexicon** — the translational layer that bridges every human writing system into a unified computational framework. Phase 5 is where this becomes real: IPA phonetic bridging, cross-script character mappings, and LLM-native support for every script humanity has ever created.

The scripts that colonial powers tried to destroy — Bamum, Mende Kikakui, Cherokee — are alive in Unicode, waiting to be learned. The scripts that time buried — Linear B, Cuneiform — are preserved in digital amber. And the scripts still in daily use — Hanzi, Kana, Hangul, Devanagari, Ge'ez — deserve tools as good as anything built for Latin.

**The Glyphkeeper is alive.**

---

*ARX Foundation · Landon Dahle · 2026*
