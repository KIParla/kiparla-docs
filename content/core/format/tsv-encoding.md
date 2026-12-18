---
title: "From transcription to TSV"
order: 2
---

How each convention of the [transcription](../transcription/index.md) is kept in the
[vertical files](tsv.md). In general, `span` keeps the transcribed text of a token with its symbols,
`form` keeps the plain word, and the information carried by the symbols is recorded in other columns.

Each card shows a real token: the `span`, the `form` and the value recorded, with matching colours.
Positions in a value refer to the characters of `form` and count from 0; in a range `start-end` the
end is **excluded**, and the number in brackets (on `guesses` and `overlaps`) identifies the stretch.

## Intonation {#intonation}

The mark stays in `span`, is removed from `form`, and is recorded as `Intonation`.
Guideline: [intonation](../transcription/intonation.md).

{{ tsv_encoding intonation }}

## Sound prolongation {#prolongation}

The colons are removed from `form` and recorded in the `prolongations` column, as
`<position>x<number of colons>`: the position is that of the prolonged character. A token with
several prolongations lists them separated by commas.
Guideline: [sound prolongation](../transcription/prolongation.md).

{{ tsv_encoding prolongation }}

## Prosodic linking {#linking}

The two sides of `=` are two tokens. `=` is not part of either `span`: the link is recorded on the
first token. Guideline: [prosodic linking](../transcription/linking.md).

{{ tsv_encoding linking }}

## Pauses {#pauses}

A pause has a row of its own, and the token before it is marked `PauseAfter=Yes`. A pause at the
beginning or end of a unit is removed during processing.
Guideline: [pauses](../transcription/pauses.md).

{{ tsv_encoding pauses }}

## Volume {#volume}

`form` is in lowercase: higher volume is kept in `Volume=High`, lower volume in `Volume=Low`.
Guideline: [volume](../transcription/volume.md).

{{ tsv_encoding volume }}

## Pace {#pace}

Each token of the stretch records the characters involved, as `Fast=…` or `Slow=…`.
Guideline: [pace](../transcription/pace.md).

{{ tsv_encoding pace }}

## Interrupted tokens {#interrupted}

For a standalone cut-off token, the `~` remains in `form`, and the token is marked `Interrupted=Yes` in
`transcription_feats`.

When a speaker resumes the interrupted word — immediately (`alco~ ~ol`), after a short pause, non-verbal
behaviour, or a closed-list interjection (`abi~ (.) ~tuato`, `paradossal~ eh ~mente`), or in the immediately
following transcription unit of the same speaker (`mol~` … `~to`) — the two tokens are linked:

- the **first token** keeps `Interrupted=Yes` and receives the complete joined word in `form` (e.g. `abituato`);
- the **continuation token** (`~tuato`) receives `form = _` and `Continues=<token_id>` in `transcription_feats`,
  pointing to the `token_id` of the first token (without `Interrupted=Yes`).

When a **different** speaker echoes or co-completes the end of another speaker’s word (`rotta[mata]` / `[~mata]`),
both tokens keep the complete word in `form`, and the second speaker’s token carries `CoCompletes=<token_id>`
(without `Interrupted=Yes`), verified manually in the TSV.

Guideline: [interrupted tokens](../transcription/interrupted.md).

{{ tsv_encoding interrupted }}

## Overlapping speech {#overlap}

The `overlaps` column gives the characters involved. Stretches of different speakers with the same
number are simultaneous. Guideline: [overlapping speech](../transcription/overlap.md).

{{ tsv_encoding overlap }}

## Uncertain and unintelligible speech {#uncertain}

Uncertain characters are listed in the `guesses` column. Unintelligible speech is a token of type
`unknown`, and the number of `x` is recorded as `Syllables`.
Guideline: [uncertain and unintelligible speech](../transcription/uncertain.md).

{{ tsv_encoding uncertain }}

## Phonetically reduced forms {#reductions}

A recognised reduction is resolved to its canonical spelling in `form` and marked `Reduced=Yes`.
A bracket at the beginning or end of a word is not read as a reduction, but as uncertain speech.
Guideline: [phonetically reduced forms](../transcription/reductions.md).

{{ tsv_encoding reductions }}

## Non-verbal behaviour, noise and music {#non-verbal}

Each description is a single token of type `nonverbalbehavior`. Turns on the `environment` tier are
stored in the same way, with `environment` as speaker.
Guideline: [non-verbal behaviour](../transcription/non-verbal.md).

{{ tsv_encoding non-verbal }}

## Language variation and code-switching {#language-variation}

All the variation information of a token is in the `code_variation` column, as `Key=Value` pairs.
The markers stay in `span`, so the original notation can be rebuilt: a marker at the start of a
unit, or `#_` later in it, is part of the `span` of the first token after it.
`ContainsVariation=Yes` is repeated on all tokens of a unit in which at least one token has a `Code`;
a `$` form alone does not set it. `Language` is added to tokens with `Code=Other` or `Code=Unsure`;
in the current releases its value is always `NO_ISO_CODE` (language not identified).
Guideline: [language variation](../transcription/language-variation.md).

{{ tsv_encoding language-variation }}

## Interjections and discourse markers {#interjections}

The canonical spelling appears both in `span` and in `form`: variants typed by transcribers are
replaced during processing ([normalization](normalization.md#word-corrections)).
Guideline: [interjections](../transcription/interjections.md).

{{ tsv_encoding interjections }}
