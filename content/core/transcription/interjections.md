---
title: "Interjections, disfluencies and discourse markers"
order: 15
topic: interjections
---

Interjections, backchannels, filled pauses and discourse markers are transcribed with a **fixed canonical spelling** so the same vocalisation is always written the same way. Use the form in the left column; do not use the variants in the right column. The listed variants are corrected automatically during processing (the `WORD_CORRECTIONS` normalization rule; see the module [pipeline configuration](https://github.com/KIParla/tools/blob/main/configs/defaults.yml)).

| Canonical form | Do not write |
|----|----|
| `cioè` (or the reduced form `c(io)è`) | `cè`, `ceh` |
| `mah` | `mha` |
| `ehm` | `emh`, `hem` |
| `eh` | `he` |
| `mh` | `m`, `hm` |
| `mhmh` | `mmh` |
| `hi` | `ih` |
| `vabbè` | `vabbe`, `va beh`, `va be'`, `va be` |

Never lengthen `h` (see [Sound prolongation](prolongation.md)).

Like the reduction whitelist, this list is module-configurable — a module may extend or replace it and documents any change on its own **Transcription conventions** page.

## Examples from the corpus {#examples}

{{ example KIPasti KPN031 395 }}

{{ example ParlaBO PBC002 537 }}

{{ example Stra-ParlaBO SBIU007 594 }}

## How it is encoded in the TSV {#tsv}

- The canonical spelling appears both in `span` and in `form`: variants typed by transcribers are replaced during processing.
