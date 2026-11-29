---
title: "Transcription units and tokens"
order: 2
topic: units
---

The speech stream in KIParla is segmented into transcription units. A transcription unit begins and ends exactly when the speaker begins and ends the utterance. Silence at the start or end of a unit means that the boundary is in the wrong place: the boundary is moved, and the unit is not padded with a pause.
Pauses are the main (but not the only) criterion adopted to segment the speech stream into units.

Consecutive units are not run together. Except in rare cases, units are kept apart using the (even very short) pauses that separate them.

`(.)` marks short pauses **inside** a unit — see [Pauses](pauses.md).

## Tokens {#tokens}

Each transcription unit is then divided into **tokens**. A token is a stretch of the unit's text delimited
by one of the following boundaries, applied after [normalization](../format/normalization.md):

* a **space**;
* a [**prosodic link**](linking.md) `=`: the two linked items are two tokens, and `=` itself is not a token;
* an **elision apostrophe**, that is, an apostrophe with letters on both sides: `l'albero` is split into
  `l'` and `albero`. An apostrophe at the edge of a word does not split it (`po'`, `anda'`).

Nothing else separates tokens. In particular:

* the symbols of the notation do not create tokens: intonation marks, colons, and the brackets and signs
  of [overlap](overlap.md), [uncertain speech](uncertain.md), [volume](volume.md) and [pace](pace.md)
  belong to the token they are written on;
* the marker [`#_`](language-variation.md) is not a token, nor is the `# ` that can open a unit;
* a fused form such as an articulated preposition (`della`) or a verb with clitics is **one** token.
  Its division into syntactic words belongs to a further layer of annotation, described under
  [syntactic rows](#syntactic).

Tokens are not only words: pauses, non-verbal behaviour and unintelligible speech are tokens too.

## Token types {#token-types}

Every token has one type, recorded in the `type` column of the [vertical files](../format/tsv.md).

| Type | What it is | Examples |
|---|---|---|
| `linguistic` | A word of the speaker, including [interrupted](interrupted.md) words, interjections, filled pauses, words [in another language](language-variation.md) and [pseudonymised items](#pseudonymised) | `casa`, `l'`, `eh`, `cros~`, `#los`, `@nomeluogo` |
| `shortpause` | A [short pause](pauses.md) inside a unit | `(.)` |
| `nonverbalbehavior` | A [non-verbal behaviour, noise or comment](non-verbal.md), written between double round brackets. In modules that mark it, also an inhalation ([ParlaBZ](../../modules/ParlaBZ/transcription/inhalation.md)) | `((ride))`, `((sospira))`, `.h` |
| `unknown` | [Unintelligible speech](uncertain.md): a sequence of `x` only. The number of `x` is recorded as the number of syllables | `x`, `xxx` |

Two more types mark problems in a transcription: see [irregular tokens](#irregular).

For a token to be `linguistic`, its text, apart from the notation, is made of letters: it may contain
hyphens, begin or end with an apostrophe, `~` or `-`, carry colons and end with an intonation mark.
In the [vertical files](../format/tsv.md#columns), the `span` field keeps the transcribed text of the token and `form` its plain form,
in lowercase.

Features that do not change the type, such as intonation, interruption or reduction, are recorded
in separate columns (see [vertical files](../format/tsv.md#columns)).

### Pseudonymised items {#pseudonymised}

An item replaced for [pseudonymisation](principles.md#pseudonymisation) stands for a word of the
speaker, so it is a `linguistic` token and is counted as one. It begins with `@` and is marked
`Anonymized=Yes` in the `jefferson_feats` column.

> **Work in progress.** The `@` mark is still being added in some modules. In their current releases
> a replaced item may have neither `@` nor `Anonymized=Yes`: a search for these marks can miss
> replaced items, and their counts in the [table below](#token-counts) can be incomplete.

> **Current releases.** The `tsv/` files still give these tokens a type of their own, `anonymized`.
> On this site they are counted as `linguistic`. To select them in a way that does not depend on the
> type, use `Anonymized=Yes`.

### Irregular tokens {#irregular}

These types are not categories of speech: they flag text that could not be analysed.

| Type | What it is |
|---|---|
| `error` | An item that does not follow the notation, and could not be assigned another type. It is not analysed further and is to be corrected in the transcription |
| `warning` | Like `error`, but on a token marked as variation or nonce (`#`, `#*`, `$`), whose form is not necessarily expected to look like an Italian word |

### Syntactic rows {#syntactic}

When a conversation undergoes lemmatization, a fused form can be followed by one row for each of its syntactic words (`della`:
`di` and `la`), with type `syntactic`. These rows are **not** tokens of the transcription: they are
left out when the transcription is rebuilt, and they must be skipped when counting tokens. The table
below shows whether the current releases contain them.

## Tokens in the releases {#token-counts}

Number of tokens of each type in the latest release of each module. The token counts given elsewhere
on this site, for example on the module pages, are the counts of `linguistic` tokens, pseudonymised
items included.

{{ token_types }}

## Examples from the corpus {#examples}

### Units

{{ example KIPasti KPS016 4-5 }}

### Tokens of different types

In the first unit below: non-verbal behaviour, a short pause, an elision, a word in another language
and an anonymized name. The second also contains unintelligible speech.

{{ example Stra-ParlaTO STCR002 261 }}

{{ example Stra-ParlaBO SBCU001 876 }}
