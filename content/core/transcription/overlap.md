---
title: "Overlapping speech"
order: 10
topic: overlap
---

`[` and `]` enclose the stretch of a token or tokens that overlaps with another speaker. The overlapping speakers' bracketed spans are aligned in the transcription so that the start of each `[` marks the same point in time.

Use square brackets when **two speakers speak at the same time** — this is the important case and must always be marked.

Do **not** use square brackets when:

- one speaker is talking and another only laughs (or produces other non-verbal behaviour);

- speech runs over background music.

Brackets may fall inside a token (`s[cherzavo]`) and may even split a [prolongation](prolongation.md) (`[e:]::h`). They never split a non-verbal behaviour or a short pause: `((ri[de))]` is not valid — an `((...))` span or a `(.)` is either wholly inside or wholly outside an overlap.

## Examples from the corpus {#examples}

{{ example KIPasti KPS017 125-126 }}

{{ example Stra-ParlaTO STCA004 465-466 }}

{{ example KIP BOA3021 649-650 }}

## How it is encoded in the TSV {#tsv}

- `overlaps` gives `<start>-<end>(<overlap number>)`: positions refer to `form`, count from 0, and the end is excluded.
- Spans of different speakers with the same number are simultaneous.
