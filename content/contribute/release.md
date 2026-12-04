---
title: "Releasing a New Version of a KIParla Module"
order: 3
---

This guide describes the steps to release a new version of any KIParla module (KIP, KIPasti, ParlaTO, ParlaBO) from the `dev` branch to `main`.

KIParla follows [Semantic Versioning](https://semver.org):

- **Patch** (x.y.**z**) — data corrections, typo fixes, metadata updates

- **Minor** (x.**y**.0) — new features, new files, backwards-compatible changes

- **Major** (**x**.0.0) — breaking changes to format or structure

## Step 1: Make your changes on `dev` {#_step_1_make_your_changes_on_dev}

All work happens on the `dev` branch. Make your edits, then commit:

``` highlight
git checkout dev
# ... make changes ...
git add <changed files>
git commit -m "fix: <short description of what was corrected>"
git push origin dev
```

## Step 2: Bump the version in `CITATION.cff` {#_step_2_bump_the_version_in_citation_cff}

Edit `CITATION.cff` and update the `version` field to the new version number:

``` highlight
version: x.y.z
```

Commit the change:

``` highlight
git add CITATION.cff
git commit -m "chore: bump version to x.y.z"
git push origin dev
```

## Step 3: Open a Pull Request from `dev` to `main` {#_step_3_open_a_pull_request_from_dev_to_main}

On GitHub, open a PR from `dev` → `main` with:

- A descriptive title (e.g. *"Release v1.1.1 – normalize Intonation feature values"*)

- A summary of what was changed and why

Review the diff, then merge.

## Step 4: Run the release workflow {#_step_4_run_the_release_workflow}

After merging your PR to `main`:

1.  Go to **Actions → Release Module → Run workflow** on GitHub.

2.  Click **Run workflow** — no inputs needed.

The workflow will:

1.  Read the version from `CITATION.cff` on `main`.

2.  Verify the tag does not already exist.

3.  Create and push an annotated tag `vx.y.z`.

4.  Open a **draft** GitHub Release pre-filled with auto-generated release notes (commits since the last tag).

## Step 5: Review and publish the draft release {#_step_5_review_and_publish_the_draft_release}

Go to **Releases** on GitHub. You will find a draft named `vx.y.z`.

1.  Review the auto-generated notes.

2.  Edit, reorder, or add context as needed.

3.  Click **Publish release**.

Publishing triggers `update-changelog.yml`, which prepends the release notes to `CHANGELOG.md` on `main`.

## Step 6: Rebuild derived repositories and docs {#collection-rebuild}

Once all module releases for the cycle are published, rebuild the derived repositories locally in one pass (see [Collection Automation](collection-automation.md)):

``` highlight
python tools/regenerate_local.py          # commits locally, prints what to push
python tools/regenerate_local.py --push   # also pushes and creates the collection release
```

This updates:

1.  **`KIParla-collection`** (merges all 7 modules at their latest tags, strips module-specific variation/translations, rebuilds linear files, metadata, and `csv-metadata.json`, bumps `CITATION.cff`, tags and releases).
2.  **`KIParla-NoSketch-Data`** (regenerates per-module and aggregate `KIParla` vertical files, updates `INFO`/`INFOHREF` in registries, rebuilds local `vertical/source`).
3.  **`KIParla/.github/profile/README.md`** (updates the `Released versions` and `Size of the corpus` tables).

Afterwards:

- **`kiparla-docs`**: module versions, changelogs, metadata, and examples refresh automatically via `pages.yml` (nightly at 04:30 UTC or via `gh workflow run pages.yml -R KIParla/kiparla-docs`). If transcription edits were applied via `apply_patch.py` (which does not re-run `process`), refresh `moduli/<Module>/tmp/process/` from `eaf/*.eaf`, run `python scripts/sync_known_issues.py` in `kiparla-docs`, and commit/push `data/known-issues*.json`.
- **`KIParla-artifacts`**: regenerate HTML/PDF pages with `tools/generate_artifacts.py` (use `--only` when only a subset of conversations changed).
- **NoSketch Engine server**: pull `KIParla-NoSketch-Data`, run `./build-sources.sh`, and recompile the corpora (`make compile`).

## Notes {#_notes}

- Repeat steps 1–5 independently for each module that was changed.

- If multiple modules are released together, keep their version numbers in sync.

- The `CITATION.cff` on `dev` may lag behind `main` after a release — always verify and update it at the start of a new release cycle.

> **Warning.**
>
> Make sure the version in `CITATION.cff` on `main` is correct before running the release workflow. It reads the version directly and does not prompt for confirmation.
