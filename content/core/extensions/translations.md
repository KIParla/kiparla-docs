---
title: Translations
order: 1
---

Modules at [annotation level 2](../annotation/levels.md) (`Stra-ParlaBO`, `Stra-ParlaTO`) translate into Italian the
speech produced in other languages. The translation is
transcribed in ELAN, on a child tier of the speaker, and is **not** tokenized. It is distributed in
`translations/`, in two files per conversation with the same content:
`<code>.translations.tsv` and `<code>.translations.json`.

| Field | Content |
|---|---|
| `tu_id` | id of the translation unit |
| `speaker` | name of the translation tier, e.g. `PST220_trad` |
| `start`, `end` | seconds |
| `parent_tu_id` | `tu_id` of the translated unit in the vertical file |
| `text` | the translation |

To join a translation to the transcription, match `parent_tu_id` with the `tu_id` column of the
[vertical file](../format/tsv.md).

{{ example Stra-ParlaBO SBIA013 1235 }}
