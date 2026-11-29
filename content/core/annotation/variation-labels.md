---
title: "Variation labels"
order: 2
---

The variation markers of the enriched transcription (`#word`, `#*word`, `$word`, `#_`, and a unit-initial `# `) are
exported in a single feature-list column of the [`.vert.tsv`](../format/tsv.md) file, `code_variation`, and to NoSketch
Engine as the attributes `variety`, `nonce`, and `contains_code_variation`.

## The `code_variation` column {#_the_code_variation_column}

`code_variation` holds every variation feature of a token as pipe-separated `Key=Value` pairs (CoNLL-U style). None of them is in `transcription_feats`.

| Feature | Meaning |
|----|----|
| `ContainsVariation=Yes` | Unit level, repeated on every token row of a unit in which any token has a `Code`. Written only when `Yes`: an ordinary token has `_`. A `$` form alone does not make it `Yes`. |
| `Code=Other` | `#word`, or any token covered by a `#_` marker: from the marker to the end of the unit (the whole unit when the marker is unit-initial). |
| `Code=Unsure` | `#*word`: the code of the token can be assigned to more than one language (e.g. Italian and Spanish). |
| `Code=Underspecified` | A token of a unit that starts with `# `: at least one word of the unit belongs to another language, but the transcriber did not say which. An explicit `#word` / `#*word` in such a unit keeps its own label. |
| `Language=<ISO code>` | On tokens marked `Other` or `Unsure`; `NO_ISO_CODE` when the language was not identified. Not set on `Underspecified` tokens (the language is unknown). |
| `Nonce=Yes` | `$word`: a nonce or non-standard form. It is a property of the form, not a code change, and is independent of `Code`. |

Examples:

    _
    ContainsVariation=Yes
    ContainsVariation=Yes|Code=Other|Language=NO_ISO_CODE
    ContainsVariation=Yes|Code=Underspecified
    Nonce=Yes

Pauses, non-verbal behaviour, anonymized names and `xxx` never carry a code.

## Everything is recoverable from `span` {#_everything_is_recoverable_from_span}

The unit-initial marker is part of the `span` of the unit’s first token (`# hola`, `#_ hola`), and a mid-unit `#_` is
part of the span of the first token it covers (`#_ l-ʕars`). The enriched text, the EAF rebuilt by `vert2eaf` and the
linear files are therefore rebuilt from `span` alone and match the transcription exactly; the unit-level
`ContainsVariation` flag is not needed for that.

In the NoSketch vertical format, module corpora expose `variety` (`altro`, `incerto`, `non specificato`), `nonce`
(`sì`), and unit-level `contains_code_variation` (`sì`/`no`) while keeping `#`, `#*`, and `$` on `word`; the aggregated
`KIParla` corpus omits those labels and strips the prefixes on `word`. Across all corpora, the `span` positional
attribute preserves the exact notation from the source transcription (`#`, `#*`, `$`, `#_ `, and unit-initial `# `).
