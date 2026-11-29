---
title: "WebAnno TSV 3.3 (INCEpTION)"
order: 10
---

**KIParla-INCEpTION-Data** exports all module transcriptions in the **WebAnno TSV 3.3** format for importing into
[INCEpTION](https://inception-project.github.io/). Files live in one folder per module (`<MODULE>/<CODE>.tsv`) together
with a shared `full-typesystem.xml` layer schema (`TOD2001`–`TOD2016` occur in both `KIP` and `ParlaTO`, so modules are
kept in separate folders).

## Structure {#structure}

* **Sentences and tokens**: one INCEpTION sentence per transcription unit (`tu_id`), and one token per surface TSV row
  (words, short pauses `(.)`, and non-verbal behaviours `((…))`; multiword `syntactic` rows are left out).
* **Annotation layers**: `full-typesystem.xml` defines nine span layers (`Intonation`, `Jefferson`, `Speaker`, `TokenID`,
  `Type`, `code_variation`, `Prolongation`, `Pace`, `Guesses`) and one chain layer (`OverlapsLink`).
* **Partial overlaps**: where a token’s `overlaps` range (`3-7(2)`) covers only part of the word, an extra token
  `<sentence>-<token>.<n>` holds the overlapping character stretch and carries the `*->G-N` overlap chain link.
