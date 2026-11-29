---
title: "Transcription units and silence"
order: 2
topic: units
---

A transcription unit begins and ends exactly when the speaker begins and ends the utterance. If there is silence at the start or end of a unit, the boundary is in the wrong place — move it, do not pad the unit with a pause.

Do not run consecutive units together. Except in rare cases, units are kept apart using the (even very short) pauses that separate them.

`(.)` is only for short pauses **inside** a unit — see [Pauses](pauses.md).

## Examples from the corpus {#examples}

{{ example KIPasti KPS016 4-5 }}

## How it is encoded in the TSV {#tsv}

- There is one row per token. `tu_id` identifies the unit, `id` the position of the token in it, and `token_id` combines the two when the token is created.
- The start and end of the unit (in seconds) are recorded in `align`, on its first and last token.
