---
title: "Pauses"
order: 6
topic: pauses
---

`(.)` marks a short pause **within** a transcription unit.

- Never place `(.)` at the start or end of a unit — a leading or trailing pause is removed automatically (`TRIM_PAUSES` rule). Silence at a unit edge means the [boundary](units.md) should move.

- `(.)` is transcribed literally as a token. Longer, timed pauses follow the conventions of the module’s alignment layer rather than this notation.

## Examples from the corpus {#examples}

{{ example Stra-ParlaBO SBCA001 3 }}

{{ example KIPasti KPS016 1209 }}

{{ example Stra-ParlaTO STIA022 939 }}

## How it is encoded in the TSV {#tsv}

- A pause has a row of its own (`type` = `shortpause`), and the preceding token is marked `PauseAfter=Yes`.
- A pause at the beginning or end of a unit is removed during processing.
