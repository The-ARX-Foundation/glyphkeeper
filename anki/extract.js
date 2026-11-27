// Pull every Glyphkeeper script's character data out of the site pages into data.json.
// Usage: node anki/extract.js <site-dir> <out.json>
// Each card: g = glyph (front), a = answer (sound / name / meaning), x = extra (group, IPA, lore), q = true for question-style cards.
const fs = require('fs'), path = require('path');
const [site, outFile] = process.argv.slice(2);

function literals(src) {           // every top-level `const NAME = [...]` / `{...}` literal, evaluated
  const out = {}, re = /(?:const|let|var)\s+([A-Za-z_]\w*)\s*=\s*[\[{]/g; let m;
  while ((m = re.exec(src))) {
    let i = m.index + m[0].length - 1, d = 0, q = null, esc = false;
    for (let j = i; j < src.length; j++) {
      const c = src[j];
      if (q) { if (esc) esc = false; else if (c === '\\') esc = true; else if (c === q) q = null; continue; }
      if (c === '"' || c === "'" || c === '`') { q = c; continue; }
      if (c === '[' || c === '{') d++;
      else if (c === ']' || c === '}') { d--; if (d === 0) { try { out[m[1]] = eval('(' + src.slice(i, j + 1) + ')'); } catch (e) {} break; } }
    }
  }
  return out;
}
const read = f => literals(fs.readFileSync(path.join(site, f), 'utf8'));
const grid = (page) => {           // consonant rows × vowel columns (Cree, Linear B)
  const d = read(page);
  return d.ROWS.flatMap(row => d.VOWELS.filter(v => row[v]).map(v => ({
    g: row[v], a: (row.c === '(vowel)' ? '' : row.c) + v, x: row.c === '(vowel)' ? 'vowel' : row.c + '- series' }))
    .concat(row.final ? [{ g: row.final, a: row.c + ' (final)', x: 'final' }] : []));
};
const out = {};
out.bamum = read('learn/bamum.html').SYLLABARY.map(x => ({ g: x.glyph, a: x.phonetic, x: `${x.group} · U+${x.code}` }));
out.cherokee = read('learn/cherokee.html').ROWS.flatMap(row => row.chars.filter(Boolean).map(c => ({ g: c[0], a: c[1], x: `IPA /${c[2]}/ · ${row.name}` })));
out.cree = grid('learn/cree.html');
out.linearb = grid('learn/linearb.html');
out.kana = read('learn/kana.html').KANA_DATA.flatMap(k => [k.h && { g: k.h, a: k.rom, x: 'hiragana' }, k.k && { g: k.k, a: k.rom, x: 'katakana' }].filter(Boolean));
out.mende = read('learn/mende.html').MK.map(x => ({ g: x.g, a: x.p, x: x.grp }));
out.vai = read('learn/vai.html').VAI.map(x => ({ g: x.g, a: x.p, x: x.grp }));
out.yi = read('learn/yi.html').YI.map(x => ({ g: x.g, a: x.p, x: x.grp }));
out.futhark = read('elder-futhark.html').RUNES.map(x => ({ g: x.g, a: `${x.name} · ${x.sound}`, x: `${x.meaning} ("${x.keyword}"). ${x.lore}` }));
out.asl = read('asl.html').LETTERS.map(x => ({ g: x.letter, a: x.desc, x: x.tips }));
out.circular = read('study/flashcards.html').CARDS.map(x => ({ g: x.front, a: x.back, x: x.system, q: true }));
const rv = read('study/review.html').SCRIPT_DATA;
out.mandarin = rv.mandarin.chars.map(x => ({ g: x.g, a: `${x.py} · ${x.m}`, x: '' }));
out.kanji = rv.japanese.chars.map(x => ({ g: x.g, a: x.m, x: `on: ${x.on} · kun: ${x.kun}` }));
out.egyptian = rv.egyptian.chars.map(x => ({ g: x.g, a: `${x.trans} · ${x.m}`, x: '' }));
// specialist Mandarin vocab lists: lines like `触觉    (chù jué)      Haptic            [频率: 8×]`
for (const [key, file] of [['zh_arx', 'vocab/arx-vocabulary-zh.txt'], ['zh_haptic', 'vocab/scrim-haptic-zh.txt'], ['zh_opto', 'vocab/scrim-optoelectric-zh.txt']]) {
  const lines = fs.readFileSync(path.join(site, file), 'utf8').split('\n'); out[key] = [];
  lines.forEach((l, i) => {
    const m = l.match(/^(\S+)\s+\(([^)]+)\)\s+(.+?)(?:\s+\[.*)?$/);
    if (m && /^[㐀-鿿]{1,6}$/.test(m[1]) && /^[a-zāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜü' ]+$/i.test(m[2].trim())) {
      const ctx = (lines.slice(i + 1, i + 4).find(s => /Context:/.test(s)) || '').replace(/.*Context:\s*/, '');
      out[key].push({ g: m[1], a: `${m[2]} · ${m[3].trim()}`, x: ctx });
    }
  });
}
for (const k of Object.keys(out)) {   // de-duplicate by glyph within a deck
  const seen = new Set(); out[k] = out[k].filter(c => c.g && !seen.has(c.g) && seen.add(c.g));
}
fs.writeFileSync(outFile, JSON.stringify(out, null, 1));
for (const [k, v] of Object.entries(out)) console.log(k.padEnd(10), String(v.length).padStart(4), JSON.stringify(v[0] || {}).slice(0, 100));
