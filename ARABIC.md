# Arabic edition: what changed, what was tested, what is weaker

Original: https://github.com/Jakeschincariol/instagram-agent-skill (MIT, Jake Schincariol).
Everything not listed here is his, unchanged.

## What was changed

| file | change |
|---|---|
| `skills/_ar/ar.py` (new) | Arabic helpers: Arabic-Indic digits to 0-9, harakat/tatweel removal, alef/yaa/taa-marbuta folding for matching, clitic stripping (و ف ب ل ك ال), Arabic word lexicons |
| `ig-reel/hookscore.py` | Arabic mode, switched on automatically when most letters are Arabic. Same 5 checks, weights and verdicts. Own vocabulary, length window 4-10 words (English 5-12), 2.2 words/s (English 2.75) |
| `ig-reel/beats.py` | Arabic word counting, `؟` as sentence end, Arabic stopwords for the loop check, default 130 wpm for Arabic (English stays 165) |
| `ig-reel/hooks.json` | each of the 26 formulas gets `template_ar`, `example_ar`, `on_screen_ar`, `match_ar` |
| `ig-caption/caption.py` | Arabic hashtags, Arabic digits, Arabic call-to-action detection, keyword match ignoring alef/taa variants and `_` in hashtags |
| `ig-human/detect.py`, `humanize.py`, `slop.json` | Arabic sentence ends, Arabic stock-phrase list (family `ar-stock`) and structure patterns, colloquial-marker voice check; RLM/LRM/ALM and ZWNJ/ZWJ no longer stripped (they are normal in Arabic) |
| `ig-viral/swipe.py` | classifies Arabic hooks with `match_ar`; fixed a crash when `--out` is a bare file name |
| 13 x `SKILL.md` | an "Arabic edition" section appended at the end. The original text is untouched |
| `templates/voice_ar.md` | Arabic version of the voice template |

English input gives byte-identical output to the original (checked on hookscore, beats, caption, detect, humanize, swipe).

## What was tested, on what

All numbers below were produced on 2026-12-06 with `tests/run_ar_tests.sh` and the sample files in `tests/`.

1. **Does the tool read Arabic at all?** The original hookscore rated Arabic hooks near the floor: the 26 hooks.json examples translated into Arabic (the author's own examples, not new ones) averaged **25.6** under the original tool and **53.4** under the Arabic edition. The English originals average 58.3 under the original tool. So the Arabic edition is close to parity but a bit stricter: 2 of 26 translated examples reach STRONG, 7 of 26 English ones do.
2. **Good vs deliberately bad hooks** (the same style of test the original author ran): the 26 translated examples against 10 bad Arabic hooks I wrote (greetings, preambles, vague lines). AUC 0.99 with the Arabic edition, 0.81 with the original tool. Caveat: I wrote the bad hooks, n=10, so it is a sanity check, not proof.
3. **Real data: do scores predict which hooks travel?** 90 real Arabic and English YouTube Shorts from 3 channels, top third vs bottom third by views against each channel's own median. Arabic-script titles (n=21 per group): AUC **0.53** with the Arabic edition (0.41 with the original). That is a coin flip. The original's author reports 0.56 for the same hit-vs-miss question in English, so this is consistent: the score catches bad hooks, it does not pick winners. Caveat: these are titles, not the spoken first 3 seconds.
4. **swipe.py hook naming on real Arabic** (sample of 90 public YouTube Shorts titles, not included in the repo): 2 of 90 titles matched a formula. Titles are not spoken hooks and the patterns are hand-written, so expect most rows to be "unclassified" and read them yourself.
5. **detect.py / humanize.py:** a constructed Arabic text full of stock phrases scored 15.6 FLAGGED, a colloquial human-style text 59.8 REVIEW. Humanize removed 8 stock phrases and flagged the "ليس فقط X بل Y" pattern. This is only a smoke test on two texts I wrote.

## What is weaker or unverified

- Speaking rate of 130 wpm for Arabic is an estimate. Time yourself and pass `--wpm`.
- The Arabic lexicons (stakes words, stock phrases, dialect markers, regexes) are hand-written and small. Thresholds were copied from the English version, not recalibrated on a human-labelled Arabic corpus. Treat scores as a checklist, not a verdict.
- Colloquial second-person verbs ("بتحتاج", "بتعمل") are not detected as addressing the viewer, so such hooks can score lower on ADDRESS than they deserve.
- The voice check assumes spoken colloquial Arabic. For deliberate formal Arabic, ignore VOICE.
- Terminal output of Arabic can show in the wrong direction; the text itself is correct.
- Burstiness/specificity thresholds on very short Arabic texts (under about 25 words) are "too short to judge", same as the original.
- No tool here posts, logs in or sends anything, same as the original.
