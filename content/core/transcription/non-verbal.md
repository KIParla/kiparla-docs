---
title: "Non-verbal behaviour, noise and music"
order: 13
topic: non-verbal
---

`(( ))` encloses transcriber comments and non-verbal behaviour — laughter, sighs, coughs, gestures relevant to the interaction, and similar (`((ride))`, `((si_schiarisce_la_voce))`). The text inside is a description, not a transcription, and is written in Italian.

**Background noise**  
Transcribe a background noise only when it is relevant to the interaction. Routine ambient noise is left out.

**The `environment` tier**  
Everything that is not a participant’s turn is **not** put in the speech tiers. It goes on one dedicated tier named `environment`:

- background noise and sounds, one entry per event (`((televisione))`);

- music, jingles and inserts, one entry per insert (`((sigla))`, `((canzone))`);

- actions of a whole group (`((guardano_il_video))`);

- speech that comes from an external source — a video, the television, the radio, a recording played during the conversation. It is transcribed like any other speech (including `#_` when it is not in Italian). When it is not in Italian, add its Italian translation on a child tier `environment_trad`, like the `<speaker>_trad` tiers of the speakers.

  `environment` is not a participant: it is not listed in the metadata of the conversation.

**Reading and singing**  
At the end of every unit that is read aloud or sung, add `((leggndo))` or `((cantando))`.

## Examples from the corpus {#examples}

{{ example ParlaTO PTA001 289 }}

{{ example KIPasti KPN023 617 }}

{{ example KIPasti KPS007 237 }}

{{ example Stra-ParlaTO STCR015 167 }}

## How it is encoded in the TSV {#tsv}

- Each description is a single token with `type` = `nonverbalbehavior`.
- Turns on the `environment` tier are stored in the same way, with `environment` as `speaker`.
