---
title: "Pace"
order: 8
topic: pace
---

| Symbol   | Meaning                                                         |
|----------|-----------------------------------------------------------------|
| `>text<` | The enclosed span is spoken faster than the surrounding speech. |
| `<text>` | The enclosed span is spoken slower than the surrounding speech. |

## Examples from the corpus {#examples}

{{ example KIP TOD1005 332 }}

{{ example KIPasti KPN016 337 }}

{{ example ParlaTO PTA001 378 }}

## How it is encoded in the TSV {#tsv}

- Each token of the stretch records the characters involved, as `Fast=<start>-<end>(<span number>)` or `Slow=…​`.
- Positions refer to `form`, count from 0, and the end is excluded.
