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
described in [Pannitto & Mauri (2026)](https://doi.org/10.5334/johd.527). For what must be regenerated whenever
a vertical file changes, see [Action and build dependencies](../../contribute/dependencies.md).

## Table schema (CSVW) {#csvw}

Every `.vert.tsv` file is formally described in the module’s root `csv-metadata.json` file following
[CSV on the Web (CSVW)](https://www.w3.org/ns/csvw): UTF-8 tab dialect, `token_id` as `primaryKey`, `speaker` linked via
`foreignKeys` to `metadata/participants.tsv` (with `environment` and `??`/`???` placeholders declared as `null` values),
`"_" ` as the missing-value `null` marker, datatypes (`integer` for `tu_id` and `id`), required constraints, and
column descriptions. See [Metadata files and schema (CSVW)](../metadata/files.md#csvw).

## Columns {#columns}

Each token is represented through 22 columns (see [an example in every format](excerpts.md)); future annotation
layers can expand this set if needed.

1. `token_id`: unique token identifier within the conversation. Formed as `<tu_id>-<token_index>` when the token is
   created, and kept stable across later [edits](eaf.md) (so it is not guaranteed to remain sequential after token splits
   or insertions)
2. `speaker`: speaker `code` as it appears in `metadata/participants.tsv` (or `environment` / `??`… placeholders)
3. `tu_id`: progressive identifier assigned to transcription units (0-based)
4. `sent_id`: syntactic sentence identifier(s) for sentence segmentation (`_` when unset)
5. `iu_id`: intonation-unit identifier(s) for prosodic segmentation (`_` when unset)
6. `id`: the token’s true **0-based position** within its transcription unit. Unlike `token_id`, it is recomputed from
   row order whenever the vertical file is regenerated, reconciled, or patched so it always reflects the actual token
   order (`_` on `syntactic` multiword sub-rows, which are not positions of the transcription)
7. `span`: portion of the original enriched transcription containing the token, including any variation marker that
   precedes it (`#`, `#*`, `$`, a unit-initial `# ` or `#_ `, or a `#_ ` later in the unit), so the original text can be
   rebuilt from this column (`_` on `syntactic` rows)
8. `form`: orthographic form of the token. It differs from `span` as the special symbols are removed and recorded as
   features in other columns. Short pauses keep the form `(.)`, and unintelligible tokens keep their sequence of `x`.
   For a same-speaker split word (`word~ … ~word`), the first token holds the complete joined word and the continuation
   token has `form = _`; for a cross-speaker co-completion (`CoCompletes=<token_id>`), both tokens hold the complete word
9. `lemma`: citation form of the token (`_` when not yet lemmatized)
10. `upos`: Universal POS tag (`_` when not yet tagged)
11. `feats`: reserved for UD morphological features (`_` for now)
12. `head`: syntactic head token id within the sentence (`_` when not yet parsed)
13. `deprel`: syntactic dependency relation label (`_` when not yet parsed)
14. `type`: one of `linguistic`, `shortpause`, `nonverbalbehavior`, `unknown`, `error`, `warning`, and, in lemmatized
    data, `syntactic`: see [token types](../transcription/units.md#token-types). [Pseudonymised items](../transcription/units.md#pseudonymised)
    have `type = linguistic` and carry `Anonymized=Yes` in `transcription_feats`
15. `code_variation`: all variation features of the token (code switching and nonce formations), as pipe-separated
    `Key=Value` pairs (ordinary tokens have `_`):
    - `ContainsVariation=Yes`: unit-level flag, repeated on every token row of a unit in which any token has a `Code`
      (absent on units without variation; older files may have `ContainsVariation=No`)
    - `Code`: token-level code change (other than standard Italian). Values:
      - `Other`: `#word`, or any token covered by a `#_` marker (covering the rest of the unit, or the whole unit when
        unit-initial)
      - `Unsure`: `#*word` (assignable to more than one language)
      - `Underspecified`: token in a unit starting with `# ` (at least one word belongs to another language, unspecified
        which)
    - `Language=<ISO code>`: present on `Other` / `Unsure` tokens (`NO_ISO_CODE` when not identified)
    - `Nonce=Yes`: nonce / non-standard form marked with `$` in the transcription
    Example: `ContainsVariation=Yes|Code=Other|Language=NO_ISO_CODE`
16. `transcription_feats`: pipe-separated list of token-level features derived from the enriched transcription and
    normalisation (`_` when none apply):
    - `ProsodicLink=Yes`: a prosodic link (`=`) to the following token
    - `PauseAfter=Yes`: followed immediately by an intra-unit short pause `(.)`
    - `Intonation`: `Falling`, `Rising`, or `WeaklyRising` corresponding to word-final `.`, `?`, or `,`
    - `Interrupted=Yes`: interrupted token marked with `~` or `-` (kept on the head token of a split word)
    - `Continues=<token_id>`: continuation of an interrupted word (`~word` following a same-speaker `word~`, immediately,
      after pauses/non-verbal tokens/closed-list interjections, or in the immediately following TU of the same speaker),
      pointing to the `token_id` of the head token; `form` is `_` and `Interrupted=Yes` is omitted
    - `CoCompletes=<token_id>`: cross-speaker echo or collaborative completion of another speaker’s word (manually
      verified in the TSV, e.g. `rotta[mata]` / `[~mata]`), pointing to the `token_id` of the other speaker’s token;
      `form` carries the complete word and `Interrupted=Yes` is omitted
    - `Truncated=Yes`: truncated form (e.g., `anda'` for `andare`)
    - `Reduced=Yes`: phonetically reduced form resolved from internal round brackets (e.g., `c(io)è`)
    - `Volume`: `High` (uppercase) or `Low` (`°…°`)
    - `Syllables=N`: syllable count (number of `x`s) for `unknown` tokens
    - `Anonymized=Yes`: a [pseudonymised item](../transcription/units.md#pseudonymised)
    - `NormForm=<form>`: normalized orthographic form added during lemmatization (e.g. for spelled-out acronyms)
17. `space_after`: `SpaceAfter=No` when there is no whitespace between this token and the next (e.g., `l'` in `l'anno`),
    `_` otherwise
18. `align`: alignment features for the first and last token of each TU, through `Begin=` and `End=` in seconds
19. `prolongations`: positions of sound prolongations (`:`) within the word, as comma-separated `<char_id>x<count>` pairs
    - `char_id` is the zero-based index of the character in `form`
    - `count` is the number of consecutive colons immediately following that character in `span`
    - example: for `span = ese::mpio:`, `form = esempio`, `prolongations = 2x2,6x1`
20. `pace`: marks whether the token participates in a fast or slow paced span within the word (`Fast=<start>-<end>` or
    `Slow=<start>-<end>`, zero-based inclusive character indices over `form`)
21. `guesses`: character span(s) transcribed as uncertain in round brackets (`<start>-<end>(<guess_id>)`, zero-based
    inclusive over `form`)
22. `overlaps`: comma-separated list of character spans participating in simultaneous speech, with overlap group
    identifiers (`<start>-<end>(<overlap_id>)`, zero-based character indices over `form`; `X(<overlap_id>)` for
    non-verbal/pause tokens; `?` if the overlap group could not be resolved)
    - example: `e[se]mp[i]` encodes as `1-3(2),5-6(3)`
