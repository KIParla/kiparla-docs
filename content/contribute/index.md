---
title: Contribute
order: 0
---

## Where things are written {#where}

| To change | Edit |
|---|---|
| a core guideline | `content/core/` |
| what is specific to a module | `content/modules/<module>/` |
| a metadata field or its values | `data/metadata.yml` |
| the short summary of a module | `data/modules.yml` |
| figures, charts, changelogs, data checks | nothing: they come from the module releases |
| an example | the `example` request in the page (see below) |

## Add a module page that extends the core {#extend}

Create `content/modules/<module>/transcription/<name>.md`:

```yaml
---
title: A short name for the rule
extends: transcription/pauses   # path of the core page, without .md
kind: override                  # extension | override | new (no "extends" needed)
---
```

Write only the difference. The core page and the module matrix link to it automatically.

## Add an example {#example}

Do not copy data into a page: write the module, the conversation and the unit (`tu_id`) or range, as in
`{{ example KIPasti KPS017 125-126 }}`, then run `scripts/sync_examples.py`.

## Maintainer guides {#guides}

* [Action and build dependencies](dependencies.md): schema and action matrix showing what must be regenerated across files and repositories
* [Release guide](release.md)
* [Collection automation](collection-automation.md)
* [Lemmatization patching](lemmatization-patching.md) (in Italian): applying transcription fixes and annotations directly from CSV (`apply_patch.py`)
* [Lemmatization pipeline](lemmatization-pipeline.md) (in Italian): full step-by-step workflow from `wip/*.csv` into a module's `dev` branch
* [Treebank pipeline (KIParla Forest)](treebank-pipeline.md): morphological post-processing and UD CoNLL-U release workflow
* [Tools documentation](https://github.com/KIParla/tools/tree/main/docs/modules/ROOT/pages), kept with the code
