---
title: "Collection Automation"
order: 4
---

`KIParla-collection`, `KIParla-NoSketch-Data`, and the organization profile README (`KIParla/.github/profile/README.md`) are rebuilt **locally**, in one pass, with `tools/regenerate_local.py` after one or more modules publish a release, and then pushed. This page describes what the rebuild does and how to run it.

## Overview {#_overview}

The rebuild used to be a GitHub workflow fired by every module release. When several modules were released together, the runs pushed to the same branch at the same time and most were rejected, so the rebuild now runs on the maintainer’s machine, in one pass, and nothing is pushed before it has been inspected.

## Running it {#_running_it}

``` highlight
python tools/regenerate_local.py                  # commits locally, prints what to push
python tools/regenerate_local.py --push           # also pushes and creates the collection release
python tools/regenerate_local.py --skip-nosketch  # update collection and .github only
```

`KIParla-collection`, `KIParla-NoSketch-Data` (unless `--skip-nosketch` is passed), and `.github` (when cloned alongside) must be clones on a clean `main`, next to `tools/` and `moduli/<Module>` (or pass `--root`). See `tools/docs/scripts.md` (`regenerate_local.py`) for the options.

## What the build does {#_what_the_build_does}

1.  Reads each module at its latest release tag (`git archive`: the working trees of the modules are not touched).

2.  Copies all `.tsv` files into `tsv/` and all `.eaf` files into `eaf/`, then strips module-specific language variation and translations with `tools/collection_filter.py`.

3.  Regenerates `linear-enriched/` and `linear-orthographic/` by running `tsv2formats.py` on every TSV file.

4.  Merges `participants.tsv` and `conversations.tsv` from all modules using `tools/merge_metadata.py`, and regenerates `csv-metadata.json`.

5.  Bumps the patch version in `CITATION.cff`, commits and tags `KIParla-collection`.

6.  Regenerates the NoSketch data (`KIParla-NoSketch-Data`): the corpus of each module and the aggregate `KIParla` corpus, updates `INFO`/`INFOHREF` in the registries, and runs `build-sources.sh`.

7.  Updates the two summary tables in `KIParla/.github/profile/README.md` (`Released versions` from every module's `vX.Y.Z` tags, and `Size of the corpus` with conversations, hours, and linguistic tokens computed from each exported module and `KIParla-collection`) and commits to `.github`.

The build is idempotent: if a repository has no changed files, no commit (and no new version) is made.

## Documentation and known issues {#_documentation_and_known_issues}

After pushing the module releases (and `KIParla-collection`):

- **`kiparla-docs` site**: the GitHub Pages workflow (`pages.yml`) runs nightly (04:30 UTC) and on manual dispatch (`gh workflow run pages.yml -R KIParla/kiparla-docs`), running `sync_modules.py --clone` and `sync_examples.py --clone` to pick up the new release tags, `CHANGELOG.md` entries, metadata snapshots, and examples.
- **Known issues (`data/known-issues.json`)**: `scripts/sync_known_issues.py` reads the untracked local pipeline logs (`moduli/<Module>/tmp/process/json/summary.json` and `tmp/process/csv/*.csv`), which are produced by `tools/cli.py process` or `tools/sync.py --from-eaf` (not by `apply_patch.py`). Whenever transcription corrections were applied via `apply_patch.py`, refresh `tmp/process/` from the module's current `eaf/*.eaf` files, run `python scripts/sync_known_issues.py` inside `kiparla-docs`, and commit/push `data/known-issues.json` and `data/known-issues/*.json`.

## Transcription files {#_transcription_files}

`tools/collection_filter.py` reduces the copied `tsv/` and `eaf/` files to the annotation that every module offers, as in the aggregated NoSketch corpus: language variation and translations are removed before the linear files are generated. See [What is kept in the aggregated resources](../core/format/aggregated.md).

## Metadata merging {#_metadata_merging}

Metadata is merged by [`tools/merge_metadata.py`](https://github.com/KIParla/tools).

The collection holds only the core metadata, with core values, and the derived fields (see [Metadata in KIParla-collection](../core/metadata/index.md#collection)). Module-specific columns are not merged.

The merged `participants.tsv` keeps these columns: `code`, `occupation`, `gender`, `conversations`, `age-range`, `study-level`.

The merged `conversations.tsv` keeps these columns: `code`, `type`, `duration`, `participants-number`, `participants`, `year`, `unknown-participant`. The subtype of `type` is removed (`free-conversation:meal` becomes `free-conversation`).

Rows with duplicate `code` values are deduplicated, keeping the first occurrence (module order: KIP → KIPasti → ParlaBO → ParlaTO).

## Adding a new module {#_adding_a_new_module}

To include a new module in the collection build:

1.  Add the module to `MODULES` in `tools/regenerate_local.py`.

2.  If the new module has non-standard column names in its metadata, add a rename mapping to the `COLUMN_RENAMES` dict in `tools/merge_metadata.py`.

## Troubleshooting {#_troubleshooting}

**Build failed during metadata merge**  
Check that all module repos have a `metadata/participants.tsv` and `metadata/conversations.tsv` with a `code` column. If a module added or renamed a column, update `COLUMN_RENAMES` or the target column lists in `merge_metadata.py`.

**Build triggered but no changes committed**  
All files were already up to date. This is expected behaviour.

**The script stops with "checkout `main` first"**  
`KIParla-collection`, `KIParla-NoSketch-Data`, or `.github` is on another branch or has uncommitted changes to tracked files.
