---
title: "Sound prolongation"
order: 4
topic: prolongation
---

`:` marks a stretched sound and is placed immediately after the prolonged vowel or consonant (`ma:`, `bel:o`). Repeat the colon to show a longer stretch (`ma::`); the number of colons is proportional to the duration.

Put the colon on the vowel, never on a following `h` (`e:::h`, not `eh:::`). An [overlap bracket](overlap.md) may fall in the middle of a prolongation: `[e:]::h`.

## Examples from the corpus {#examples}

{{ example KIPasti KPS023 348 }}

{{ example Stra-ParlaTO STCS001 1104 }}

{{ example ParlaTO PTB020 334 }}

## How it is encoded in the TSV {#tsv}

- `prolongations` is a list of `<position>x<number of colons>`; the position is that of the prolonged character in `form`, counting from 0.
