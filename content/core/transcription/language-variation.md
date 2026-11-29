---
title: "Language variation and code-switching"
order: 14
topic: language-variation
---

These markers record speech in a code other than standard Italian, and forms that do not belong to any established code.

| Written | Applies to | Meaning | In `code_variation` |
|----|----|----|----|
| `#word` | one token | The token is certainly not Italian. | `Code=Other` |
| `#*word` | one token | The code of the token cannot be decided: it can be assigned to more than one language (for example Italian and Spanish). | `Code=Unsure` |
| `$word` | one token | Nonce: an emerging or non-standard form that cannot be assigned to a given language. It is a property of the form, **not** a code change. | `Nonce=Yes` |
| `#` at the start of a unit | the unit | At least one word of the unit belongs to another code, but the transcription does not say which. | `Code=Underspecified` |
| `#_` | from the marker to the end of the unit | All the speech after the marker is in a code other than Italian. At the start of a unit it covers the whole unit. | `Code=Other` |

When the specific language or variety of a `#word`, `#*word` or `#_` stretch is identified (for example during lemmatization), it is recorded in `code_variation` with `Language=<ISO code>` in place of `NO_ISO_CODE`.

## Single tokens: `#`, `#*` and `$` {#_single_tokens_and}

**`#word`**\
The test is the dictionary (e.g. [dizionario.internazionale.it](https://dizionario.internazionale.it/)); because geographic synonyms (*geosinonimi*) are in the dictionary, they count as Italian and are **not** marked. In case of doubt, for instance about a form close to an Italian word, the token is **not** marked with `#`.

**`#*word`**\
This marker is used when the token could belong to Italian or to another language, and there is no basis for choosing.

**`$word`**\
This marker is used for nonce formations and non-standard forms that cannot be assigned to a given language. A nonce is independent of code-switching: on its own it does not make the unit count as containing another code.

## Unit markers: `#` and `#_` {#_unit_markers_and}

**`#` (followed by a space)**\
It is written at the very start of the unit. It does not say which words are in another code: all its tokens are labelled as underspecified, except those that carry a marker of their own (for example `#word`), which keep their own label.

**`#_` (followed by a space)**\
It is a separate item. At the start of the unit it marks the whole unit; later in the unit it marks everything from that point to the end. The words it covers are not marked individually. When an overlap bracket opens at the same point, the order is `#_ [`, not `[#_`.

Pauses, non-verbal behaviour, anonymized names and `xxx` never carry a code.

## Use in the modules {#_use_in_the_modules}

{{ marker_matrix }}

> **Important.**
>
> These markers are not available in KIParla-collection and in the aggregated `KIParla` corpus of the search interface: see [What is kept in the aggregated resources](../format/aggregated.md).

## Examples from the corpus {#examples}

### `#word`

{{ example Stra-ParlaTO STCS003 535 }}

{{ example KIPasti KPN022 353 }}

### `#*word`

{{ example Stra-ParlaTO STIS004 608 }}

{{ example Stra-ParlaTO STIA016 48 }}

### `$word`

{{ example Stra-ParlaBO SBCC009 413 }}

{{ example Stra-ParlaTO STCS010 1136 }}

### `#` at the start of a unit

{{ example KIPasti KPS021 256 }}

{{ example ParlaBO PBB020 508 }}

{{ example ParlaTO PTB026 423 }}

### `#_` at the start of a unit

{{ example Stra-ParlaBO SBCC008 653 }}

{{ example Stra-ParlaTO STIS001 1446 }}

### `#_` later in a unit

{{ example Stra-ParlaTO STIA020 1490 }}

{{ example Stra-ParlaBO SBIA013 1235 }}

{{ tsv_link language-variation }}
