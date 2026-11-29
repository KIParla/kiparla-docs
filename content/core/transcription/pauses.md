---
title: "Pauses"
order: 6
topic: pauses
---

`(.)` marks a short pause **within** a transcription unit.

- `(.)` never appears at the start or end of a unit: a leading or trailing pause is removed automatically (rule [`TRIM_PAUSES`](../format/normalization.md#trim-pauses)). Silence at a unit edge means that the [boundary](units.md) should be moved.

- `(.)` is transcribed literally as a token. Longer, timed pauses follow the conventions of the module’s alignment layer rather than this notation.

## Examples from the corpus {#examples}

{{ example Stra-ParlaBO SBCA001 3 }}

{{ example KIPasti KPS016 1209 }}

{{ example Stra-ParlaTO STIA022 939 }}

{{ tsv_link pauses }}
