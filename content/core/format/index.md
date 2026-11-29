---
title: Data format
order: 0
---

The same transcription is distributed in several formats, for different uses.
[One excerpt in every format](excerpts.md) shows them side by side on real data.

The [automatic normalization](normalization.md) and [processing warnings and errors](validation.md) pages
describe how the transcription is checked and normalized when the data are processed.

## All formats {#formats}

| Format | Files | Where | What it is for |
|---|---|---|---|
| [ELAN](eaf.md) | `eaf/<code>.eaf` | module repository | editing and listening: time-aligned tiers |
| [Vertical TSV](tsv.md) ([from transcription to TSV](tsv-encoding.md)) | `tsv/<code>.vert.tsv` | module repository | analysis: one token per row, notation decoded into columns |
| [Linear enriched](linear.md#enriched) | `linear-enriched/<code>.txt` | module repository | reading the transcription with its notation |
| [Linear orthographic](linear.md#orthographic) | `linear-orthographic/<code>.txt` | module repository | reading or processing plain words |
| [Metadata tables](metadata-files.md) | `metadata/*.tsv` | module repository | conversations and participants |
| [Table schema (CSVW)](metadata-files.md#csvw) | `csv-metadata.json` | module repository | machine-readable description of the tables |
| [Translations](translations.md) | `translations/<code>.translations.{tsv,json}` | Stra modules | Italian translation of speech in other languages |
| [HTML and PDF](html-pdf.md) | `<module>/html/`, `<module>/pdf/` | KIParla-artifacts | reading conversations in a browser or on paper |
| [NoSketch vertical](nosketch.md) | `<corpus>/vertical/source` | KIParla-NoSketch-Data | input of the search engine |
| [CoNLL-U](conllu.md) | `*.conllu` | UD_Italian-KIParlaForest | syntactic annotation (part of the data) |

The files of the module repositories are the reference. What the aggregated resources keep is
described in [aggregated resources](aggregated.md).

## Repository layout {#layout}

| Folder | Content |
|---|---|
| `metadata/` | see [metadata tables](metadata-files.md) |
| `eaf/` | see [ELAN files](eaf.md) |
| `tsv/` | see [vertical files](tsv.md) |
| `linear-enriched/`, `linear-orthographic/` | see [linear files](linear.md) |
| `translations/` | see [translations](translations.md); only in the modules that have them |

Releases made before the current format may have a `linear-jefferson/` folder instead of `linear-enriched/`.

Audio files (pseudonymized MP3) are distributed under a restricted-access license, because of
GDPR restrictions: to request access, contact the corpus coordinators through [kiparla.it](https://www.kiparla.it).
