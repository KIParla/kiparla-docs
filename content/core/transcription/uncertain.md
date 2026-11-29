---
title: "Uncertain and unintelligible speech"
order: 11
topic: uncertain
---

| Symbol | Meaning |
|----|----|
| `(text)` | The transcriber’s best guess at speech that is hard to make out. The round brackets enclose the uncertain span. |
| `xxx` | Speech that cannot be made out at all. The number of `x`s roughly matches the number of syllables heard. |

## Examples from the corpus {#examples}

{{ example ParlaBO PBC008 950 }}

{{ example KIPasti KPN012 683 }}

{{ example KIP TOD1015 1647 }}

## How it is encoded in the TSV {#tsv}

- The uncertain characters are listed in `guesses` as `<start>-<end>(<number>)`: positions refer to `form`, count from 0, and the end is excluded.
- Unintelligible speech has `type` = `unknown`; the number of `x`s is recorded in `Syllables`.
