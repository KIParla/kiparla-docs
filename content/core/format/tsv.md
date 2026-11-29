---
title: Vertical (TSV) files
order: 2
---

Each conversation is also available as a vertical, pseudo-tokenized file, `tsv/<code>.vert.tsv`.
Tokenization is obtained by validating the enriched transcription with the KIParla
[tools](https://github.com/KIParla/tools) and splitting on token boundaries: whitespaces,
prosodic links (`=`) and apostrophes used for elision. Each token is one row.

## The pivot format {#pivot}

The vertical files are the **pivot** of KIParla: the representation on which the corpus is maintained.
Transcription units, spans and tokens, which are implicit in the transcription, are explicit here, and
the information carried by the notation is kept in separate columns.

* The other formats, such as the [ELAN](eaf.md) and [linear](linear.md) files, are derived from it, in a reproducible way.
* It works in both directions: a transcription edited in ELAN is read back into the vertical file,
  keeping unit and token ids and the annotations that only the vertical file holds
  (see [editing and syncing](eaf.md)).
* Being plain tab-separated text, it can be opened, corrected and compared between versions with a
  text editor or a spreadsheet, and new annotation layers can be added to it.

It complements, and does not replace, XML standards meant for archiving and exchange. The design is
described in [Pannitto & Mauri (2026)](https://doi.org/10.5334/johd.527).

## Table schema (CSVW) {#csvw}

Every `.vert.tsv` file (alongside `metadata/*.tsv`) is formally described in the module’s root `csv-metadata.json`
file following [CSV on the Web](https://www.w3.org/ns/csvw): column names, datatypes, delimiters, and field descriptions.
See [Metadata files and schema (CSVW)](../metadata/files.md#csvw).

## Columns {#columns}

Each token has 20 columns (see [an example in every format](excerpts.md)):

1. `token_id`: unique token identifier within the conversation. It is formed as `<tu_id>-<token_index>` when the token is created, and kept after later [edits](eaf.md)
2. `speaker`: speaker `code` as it can be found in `metadata/participants.tsv`
3. `tu_id`: progressive identifier assigned to transcription units
4. `id`: token index within the transcription unit (0-based)
5. `span`: portion of the original enriched transcription containing the token, including any variation marker that precedes it (`#`, `#*`, `$`, a unit-initial `# ` or `#_ `, or a `#_ ` later in the unit), so the original text can be rebuilt from this column
6. `form`: orthographic form of the token. It differs from the `span` as the special symbols are removed and recorded as features in other columns. Short pauses keep the form `(.)`, and unintelligible tokens keep their sequence of `x`
7. `lemma`: reserved for a future lemmatization step; `_` for now
8. `upos`: reserved for a future POS-tagging step; `_` for now
9. `xpos`: reserved; `_` for now
10. `feats`: reserved; `_` for now
11. `deprel`: reserved for a future dependency-parsing step; `_` for now
12. `type`: one of `linguistic`, `shortpause`, `nonverbalbehavior`, `unknown`, `error`, `warning`, and, in lemmatized data, `syntactic`: see [token types](../transcription/units.md#token-types). The current releases also have `anonymized`, for [pseudonymised items](../transcription/units.md#pseudonymised), which count as `linguistic`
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
    - `Anonymized=Yes`: a [pseudonymised item](../transcription/units.md#pseudonymised)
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
