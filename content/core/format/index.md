---
title: Data format
order: 0
---

KIParla data is distributed in several derived formats tailored to different tools and workflows.
[One excerpt in every format](excerpts.md) shows the core formats side by side on real data.

The [automatic normalization](normalization.md) and [processing warnings and errors](validation.md) pages
describe how the transcription is checked and normalized when the data are processed. Metadata tables and CSVW schemas
are described separately under [Metadata files and schema (CSVW)](../metadata/files.md), and module-specific
translations under [Extended modules](../extensions/index.md).

## Repository layout {#layout}

Each module repository is organized as follows. The [KIParla-module](https://github.com/KIParla/KIParla-module) template
repository provides the same layout for new modules:

| Folder | Content |
|---|---|
| `metadata/` | [metadata tables](../metadata/files.md) (`conversations.tsv`, `participants.tsv`) and `csv-metadata.json` at the root |
| `eaf/` | [ELAN files](eaf.md) |
| `tsv/` | [vertical files](tsv.md) |
| `linear-enriched/`, `linear-orthographic/` | [linear files](linear.md) |
| `translations/` | [translations](../extensions/translations.md) (only in modules at [annotation level 2](../annotation/levels.md)) |

Releases made before the current format may have a `linear-jefferson/` folder instead of `linear-enriched/`.

All written data and metadata in module releases are distributed under [CC BY-NC-SA 4.0](../license.md).

Audio files (pseudonymized MP3) are distributed under a restricted-access license because of
GDPR restrictions: to request access, see [Licence and terms of use](../license.md#audio) or contact the corpus
coordinators through [kiparla.it](https://www.kiparla.it) (`corpus` at `kiparla` dot `it`).

## All formats {#formats}

| Format | Files | Where | What it is for |
|---|---|---|---|
| [ELAN](eaf.md) | `eaf/<code>.eaf` | module repository | editing and listening: time-aligned tiers |
| [Vertical TSV](tsv.md) ([from transcription to TSV](tsv-encoding.md)) | `tsv/<code>.vert.tsv` | module repository | pivot analysis format: one token per row, notation decoded into columns (schema in [CSVW](tsv.md#csvw)) |
| [Linear enriched](linear.md#enriched) | `linear-enriched/<code>.txt` | module repository | reading the transcription with its notation |
| [Linear orthographic](linear.md#orthographic) | `linear-orthographic/<code>.txt` | module repository | reading or processing plain words |
| [HTML and PDF](html-pdf.md) | `<module>/html/`, `<module>/pdf/` | KIParla-artifacts | reading conversations in a browser or on paper |
| [NoSketch vertical](nosketch.md) | `<corpus>/vertical/source` | KIParla-NoSketch-Data | input of the search engine |
| [CoNLL-U](conllu.md) | `*.conllu` | UD_Italian-KIParlaForest | syntactic annotation for selected conversations in [KIParla Forest](../annotation/syntax.md) (not the full modules) |
| [WebAnno TSV 3.3](inception.md) | `<module>/<code>.tsv` | KIParla-INCEpTION-Data | derived import format for INCEpTION (custom span and overlap layers) |
| [TEI P5 XML](tei.md) | `*.xml` | `tools/tsv2tei.py` | SpeechTEI / ISO 24624 XML export (**work in progress**, not in module releases) |

The files of the module repositories are the reference. What the aggregated resources keep is
described in [aggregated resources](aggregated.md).
