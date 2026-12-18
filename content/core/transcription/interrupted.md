---
title: "Interrupted tokens"
order: 9
topic: interrupted
---

A trailing `~` marks a token that is cut off (`vole~`), typically a false start or self-repair. The `~` attaches directly to the truncated token with no space.

A token is marked with `~` only when the heard fragment is not an existing word on its own. For example, `de~` is acceptable as an interrupted token, whereas `del~` is not, even if the speaker may have intended *dello*: choosing *dello* over *del* would introduce an interpretation. Only fragments that cannot stand as complete words on their own are marked as interrupted.

When a speaker interrupts a word and then resumes it — immediately (`alco~ ~ol`), after a short pause, non-verbal behaviour, or a filled pause/interjection from the closed list (`abi~ (.) ~tuato`, `fa~ ((ride)) ~re`, `paradossal~ eh ~mente`), or in the immediately following transcription unit of the same speaker (`mol~` … `~to`, with no intervening turn by another speaker) — the continuation carries a leading `~`. In the vertical (`.vert.tsv`) files, the first token keeps `Interrupted=Yes` and receives the complete joined word in `form`, while the continuation token receives `form = _` and `Continues=<token_id>` pointing to the first token.

When a **different** speaker overlaps or echoes the ending of another speaker’s word with a leading `~` (e.g. `rotta[mata]` / `[~mata]`, `e[stesa]` / `[~stesa]`), the two tokens remain distinct words: the echo/co-completion token is annotated manually in the TSV with the complete word in `form` and `CoCompletes=<token_id>` in `transcription_feats` (pointing to the other speaker’s word, without `Interrupted=Yes`). See [From transcription to TSV](../format/tsv-encoding.md#interrupted).

## Examples from the corpus {#examples}

{{ example KIPasti KPS005 448 }}

{{ example Stra-ParlaBO SBIA014 2194 }}

{{ example ParlaTO PTD010 1214 }}

{{ tsv_link interrupted }}
