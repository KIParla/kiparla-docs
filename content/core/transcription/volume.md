---
title: "Volume"
order: 7
topic: volume
---

| Symbol | Meaning |
|----|----|
| `TEXT` (uppercase) | Louder than the surrounding speech. Applied to whole tokens. This is the **only** use of capital letters — not proper nouns or place names. |
| `°text°` | Quieter than the surrounding speech. The degree signs enclose the affected span, which may be part of a token or several tokens. |

## Examples from the corpus {#examples}

{{ example KIPasti KPN013 730 }}

{{ example KIP TOA1001 187 }}

{{ example ParlaTO PTD016 1762 }}

## How it is encoded in the TSV {#tsv}

- `form` is in lowercase: the higher volume is kept in `Volume=High`, the lower one in `Volume=Low`.
