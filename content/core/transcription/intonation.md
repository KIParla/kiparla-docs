---
title: "Intonation"
order: 3
topic: intonation
---

Final punctuation on a token marks the intonation contour of that token. It is **not** orthographic punctuation.

| Symbol | Contour       |
|--------|---------------|
| `,`    | Weakly rising |
| `?`    | Rising        |
| `.`    | Falling       |

A token with no final intonation mark carries level or unmarked intonation.

## Examples from the corpus {#examples}

{{ example ParlaBO PBB032 1336 }}

{{ example Stra-ParlaBO SBIB009 688 }}

{{ example ParlaBZ BZA5008 159 }}

## How it is encoded in the TSV {#tsv}

- The mark stays in `span`, is removed from `form`, and is recorded as `Intonation`.
