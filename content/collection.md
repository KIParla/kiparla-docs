---
title: "KIParla-collection"
---

The KIParla-collection aggregates all available KIParla corpus modules into a single repository. It is rebuilt, locally and in one pass, after the modules publish a release.

This is a **read-only reference repository** — do not edit files here directly. If you find an inconsistency in the data, correct it in the [originating module](#modules).

> **Warning.**
>
> Due to GDPR restrictions, pseudo-anonymized audio files (MP3) are available under a restricted-access license. To request access, contact the corpus coordinators through the KIParla website.

## Included modules {#modules}

| Module | Repository |
|----|----|
| [KIP](modules/KIP/index.md) | <a href="https://github.com/KIParla/KIP" class="bare">https://github.com/KIParla/KIP</a> |
| [KIPasti](modules/KIPasti/index.md) | <a href="https://github.com/KIParla/KIPasti" class="bare">https://github.com/KIParla/KIPasti</a> |
| [ParlaBO](modules/ParlaBO/index.md) | <a href="https://github.com/KIParla/ParlaBO" class="bare">https://github.com/KIParla/ParlaBO</a> |
| [ParlaTO](modules/ParlaTO/index.md) | <a href="https://github.com/KIParla/ParlaTO" class="bare">https://github.com/KIParla/ParlaTO</a> |

## Repository organization {#_repository_organization}

| Path | Contents |
|----|----|
| `metadata/participants.tsv` | Speaker metadata merged across all modules |
| `metadata/conversations.tsv` | Conversation metadata merged across all modules |
| `eaf/` | Time-aligned enriched transcriptions (open with [ELAN](https://archive.mpi.nl/tla/elan)) |
| `linear-enriched/` | Linearized enriched transcriptions, one TU per line |
| `linear-orthographic/` | Linearized transcriptions retaining orthographic words only |
| `tsv/` | Verticalized, token-level data with enriched features as columns |

The merged metadata contain only the core fields, with core values, and the derived fields: see [Metadata in KIParla-collection](core/metadata/index.md#collection). See [KIP documentation](modules/KIP/index.md) for the TSV format.

The collection only offers the annotation that every module offers: language variation and translations are not included. See [What is kept in the aggregated resources](core/format/aggregated.md) and refer to the module repositories for the complete transcriptions.

All transcriptions follow the [KIParla transcription conventions](core/transcription/index.md).

## How it is built {#_how_it_is_built}

The collection is rebuilt with `tools/regenerate_local.py` after the modules publish a release. The script:

1.  Reads the latest release tag of all seven modules.

2.  Syncs TSV and EAF files.

3.  Regenerates linear formats using `tools/tsv2formats.py`.

4.  Merges metadata using `tools/merge_metadata.py`.

5.  Bumps the collection patch version and publishes a new GitHub Release.

See [Collection automation](contribute/collection-automation.md) for technical details.

## How to cite {#_how_to_cite}

To cite the full KIParla collection:

``` highlight
@article{Caterina_KIParla_corpus_a_2019,
  author  = {Mauri, Caterina and Ballarè, Silvia and Cerruti, Massimo
             and Goria, Eugenio and Suriano, Francesco},
  journal = {Proceedings of the 6th Italian Conference on Computational Linguistics CLiC-it.},
  title   = {{KIParla corpus: a new resource for spoken Italian}},
  year    = {2019}
}
```

## License {#_license}

This work is licensed under a [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International License](https://creativecommons.org/licenses/by-nc-sa/4.0/).
