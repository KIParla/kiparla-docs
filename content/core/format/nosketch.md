---
title: NoSketch vertical
order: 8
---

The input of the [search interface](../../search/index.md): one file per corpus,
`<corpus>/vertical/source` in [KIParla-NoSketch-Data](https://github.com/KIParla/KIParla-NoSketch-Data),
generated from the vertical TSV files and the metadata. It is meant for the search engine and is not
part of the module releases.

It is a vertical file with XML-like structures:

| Element | Content |
|---|---|
| token line | tab-separated `word`, `token_id`, `lemma`, `upos` (the last two are empty at present) |
| `<conversation>` | one per conversation, with its metadata as attributes |
| `<transcription_unit>` | begin and end in milliseconds, audio link, speaker metadata as `participant_*` attributes |
| `<pause/>`, `<nvb descr="…"/>` | short pauses and non-verbal behaviour: they are not tokens, so they do not interrupt a query |
| `<g/>` | no space between two tokens |

Which attributes a corpus has depends on its [annotation level](../annotation/levels.md); metadata
values are shown in Italian. The complete description is in the
[technical reference](../../search/technical.md). Examples are in the *NoSketch vertical* tab of
[one excerpt in every format](excerpts.md).
