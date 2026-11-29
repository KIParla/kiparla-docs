---
title: Vertical (TSV) files
order: 2
---

Each conversation is also available as a vertical, pseudo-tokenized file, `tsv/<code>.vert.tsv`.
Tokenization is obtained by validating the enriched transcription with the KIParla
[tools](https://github.com/KIParla/tools) and splitting on token boundaries: whitespaces,
prosodic links (`=`) and apostrophes used for elision. Each token is one row.

Each token has 20 columns (see [an example in every format](excerpts.md)):

1. `token_id`: unique token identifier within the conversation (`<tu_id>-<token_index>`)
2. `speaker`: speaker `code` as it can be found in `metadata/participants.tsv`
3. `tu_id`: progressive identifier assigned to transcription units
4. `id`: token index within the transcription unit (0-based)
5. `span`: portion of the original enriched transcription containing the token, including any variation marker that precedes it (`#`, `#*`, `$`, a unit-initial `# ` or `#_ `, or a `#_ ` later in the unit), so the original text can be rebuilt from this column
6. `form`: orthographic form of the token. This differs from the `span` as special symbols are stripped out and represented as `jefferson_feats`. Moreover, shortpauses (`(.)` in the transcription) are represented as `[PAUSE]` and unintelligible tokens (sequences of `x` in the transcription) are represented as `x`
7. `lemma`: reserved for a future lemmatization step; `_` for now
8. `upos`: reserved for a future POS-tagging step; `_` for now
9. `xpos`: reserved; `_` for now
10. `feats`: reserved; `_` for now
11. `deprel`: reserved for a future dependency-parsing step; `_` for now
12. `type`: one of
    - `linguistic`: everything that is considered to be a content linguistic token
    - `nonverbalbehavior`: used for transcribed non verbal behaviors, such as laughing or sighing
    - `shortpause`: identifies pauses
    - `unknown`: identifies unintelligible spans in transcription
    - `error`: residual class to mark cases where the transcription is not well formed according to enriched format. Therefore, the token is not analyzed and transcription will be corrected in future releases.
13. `meta_label`: reserved; `_` for now
14. `code-variation`: all variation features of the token (having to do with code switching and nonce formations), as pipe-separated `Key=Value` pairs (never empty, as the first one is always present):
    - `ContainsVariation`: unit-level flag, repeated on every token of the unit. `Yes` if any token of the unit has a `Code`, `No` otherwise
    - `Code`: token-level code change (other than standard Italian). Values:
      - `Other`: the token is in another language — a `#word`, or any token after a `#_` marker (which covers the rest of the transcription unit, or the whole unit when it is unit-initial)
      - `Unsure`: the code of the token can be assigned to more than one language (e.g. `#*word`, compatible with Italian and Spanish)
      - `Underspecified`: the token is in a unit that starts with `# `, which means that at least one word of that unit is assignable to a different language
    - `Language=<ISO code>`: present on tokens marked as belonging to a different language (or `NO_ISO_CODE` when the specific variety wasn't identified)
    - `Nonce=Yes`: nonce form that is not assignable to a given language, marked with `$` in the transcription
    Example: `ContainsVariation=Yes|Code=Other|Language=NO_ISO_CODE`
15. `jefferson_feats`: pipe-separated list of word-level features derived from the transcription in enriched format. More specifically:
    - `SpaceAfter=No`: no whitespace between this token and the next (e.g., `l'` in `l'anno`)
    - `ProsodicLink=Yes`: a prosodic link (`=`) to the following token
    - `Intonation` can assume values `Falling`, `Rising` or `WeaklyRising` and translates word final punctuation sign in enriched transcriptions (i.e., `.`, `?` and `,` respectively)
    - `Interrupted=Yes`: words interrupted in speech, transcribed with final `~` or `-`
    - `Truncated=Yes`: truncated forms (e.g., `anda'` for `andare`, common in some Italian varieties)
    - `Volume` can assume values `High` or `Low` and translates uppercase and `°` of the enriched transcription respectively
    - `Syllables=N`: number of syllables for `unknown` tokens (sequences of `x`)
16. `align`: alignment features for the first and last token of each TU, through `Begin=` and `End=` features expressed as seconds
17. `prolongations`: positions of sound prolongations (colons `:`) within the word, encoded as a comma-separated list of `<char_id>x<count>` pairs
    - `char_id` is the zero-based index of the character in the token's orthographic form
    - `count` is the number of consecutive colons immediately following that character in the original span
    - example: for span = `ese::mpio:`, its orthographic form is `esempio` and the prolongations field would assume value `2x2,6x1` (the 3rd letter `e` has 2 colons; the 7th letter `o` has 1 colon)
18. `pace`: marks whether the token participates in a fast or slow paced span within the word
    - Format: `Fast=<char_id_start>-<char_id_end>` or `Slow=<char_id_start>-<char_id_end>`
    - Indices are zero-based, inclusive, and refer to character positions in `form`
19. `guesses`: character span(s) transcribed as uncertain (i.e., in round brackets in the enriched transcription)
    - Format: `<char_id_start>-<char_id_end>(<guess_id>)` (zero-based, inclusive, over `form`)
20. `overlaps`: comma-separated list of character spans participating in simultaneous speech, with an overlap group identifier
    - Format: `<char_id_start>-<char_id_end>(<overlap_id>)`, where indices are zero-based, inclusive indices over `form` and `overlap_id` is the progressive number of the overlapping group within the TU
    - Examples: the span `e[se]mp[i` would be encoded as `1-3(2),5-6(3)` meaning that characters from position one (inclusive) to three (exclusive) participate to span number 2 while the last character (with id 5) participates to the third overlapping span of the transcription unit. When the overlapping id was not decidable, a `?` is used
