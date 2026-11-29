# KIParla documentation site

**Draft under review:** <https://kiparla.github.io/kiparla-docs/> · reading order for reviewers: [RILETTURA.md](RILETTURA.md)

A small static site modelled on the [Universal Dependencies](https://universaldependencies.org/)
documentation: a **core** shared by all modules, and **module pages** that extend it.
It replaces the Antora build in `docs-site`. The reasons and the migration plan are in
[PROGETTO.md](PROGETTO.md) (in Italian).

## Build

```sh
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python build.py                    # -> _site/, fails on broken links
.venv/bin/python build.py --search --serve   # with search, on http://localhost:8000
```

Search needs a web server; everything else also works opening `_site/index.html`.
`--serve` does not watch for changes: restart it after editing.

## Layout

| Path | Content |
|---|---|
| `content/core/` | the core guidelines: `metadata/`, `transcription/`, `annotation/`, `format/` |
| `content/modules/<M>/` | module overview and the pages that extend the core |
| `content/search/`, `content/contribute/` | search interface, maintainer guides |
| `data/metadata.yml` | metadata schema: fields, scope, closed value lists |
| `data/modules.yml` | list of modules |
| `data/examples/` | **generated** excerpts in every format, committed |
| `scripts/sync_examples.py` | releases -> excerpts requested by the pages |
| `scripts/balance.py` | categories and counting rules of the balance charts |
| `components.py` | module rows and summaries, donuts, examples |
| `data/kiparla.bib` | BibTeX of KIParla publications and modules: shown with a copy button, and downloadable |
| `data/publications.yml` | reference publications, seeds, manual additions and exclusions |
| `data/publications.json` | **generated** list of citing and mentioning works, committed |
| `scripts/sync_publications.py` | OpenAlex -> publication list |
| `data/snapshot/` | **generated** from the module releases, committed |
| `data/known-issues.json` | **generated** per-conversation processing issues summary, committed |
| `data/known-issues/` | **generated** per-module explicit error and normalization lists, committed |
| `scripts/sync_known_issues.py` | module `tmp/process/` logs -> `data/known-issues.json` and `data/known-issues/*.json` |
| `build.py`, `templates/`, `assets/`, `site.yml` | the generator |
| `scripts/sync_modules.py` | releases -> snapshot |

## Writing

Plain Markdown with a YAML front matter (`title`, `order`, `lang`, `nav: false`).
Link other pages with relative `.md` links. `## Title {#anchor}` fixes an anchor.

A module page that modifies the core declares it:

```yaml
extends: transcription/non-verbal   # core page, without .md
kind: extension                     # extension | override | new (no "extends")
```

Shortcodes: `{{ module_list }}`, `{{ corpus_balance }}`, `{{ field_table <conversations|participants> <core|derived|module> }}`,
`{{ marker_matrix }}`, `{{ deviation_matrix }}`, `{{ all_checks }}`, and on module pages
`{{ module_summary }}`, `{{ module_balance }}`, `{{ module_metadata }}`, `{{ module_checks }}`.

## Examples

Never copy data into a page. Ask for it, by module, conversation and unit (`tu_id`) or range:

```
{{ example KIPasti KPS017 125-126 }}
```

then run `scripts/sync_examples.py`. The page shows the units as an ELAN-like timeline, with tabs for
TSV, linear files, EAF XML and, where they exist, translations, NoSketch vertical and CoNLL-U.
A page with `open_examples: true` shows the tabs open. *Listen to excerpt* is built from the
conversation code and the times of the units (`audio_url` in `components.py`); the player needs
credentials, so CI and the build cannot check that it plays.

After a release, run it again and **read the diff of `data/examples/`**: the script fails if a unit
no longer exists, but cannot tell whether its new text still illustrates the same thing. CI does not
check this either. The NoSketch tab comes from the local `../KIParla-NoSketch-Data`; where that is
missing (as in CI) the committed text is kept, so refresh it locally.

## From transcription to TSV

All explanations are on one page, `content/core/format/tsv-encoding.md`: its text is Markdown, and
`{{ tsv_encoding <topic> }}` draws the cards declared in `data/encoding.yml` (the comments there list
the kinds of highlight). Each phenomenon page keeps one line, `{{ tsv_link <topic> }}`, whose text is
the `summary` of the topic. A card must use a token from an example on the topic page; the build
fails if the token is missing or the highlight disagrees with its columns.

## Balance charts

Computed by `sync_modules.py` with the rules in `scripts/balance.py` (categories, age and year bands,
areas). Conversation metadata are weighted by conversations, recorded hours (`duration`) and linguistic
tokens; participant metadata by speakers, speaking time (sum of unit durations, from `align`) and
tokens produced. Tokens on the `environment` tier belong to no speaker and are left out of the latter.
A speaker who appears in two modules is counted in each. A category keeps its colour on every page.

## Module releases

```sh
.venv/bin/python scripts/sync_modules.py
```

For each module this reads the latest `v*` tag of the clone in `../moduli/<M>` with
`git archive` (branch and working tree are not touched); the changelog is read from
`origin/main`, because the entry of a release is committed after its tag. It uses what
the clone already has: `git fetch --tags` first. With `--clone` it uses its own clones
from GitHub, as CI does.

Each chart can be downloaded as SVG or PNG (3×) with its title, scope, unit, values, releases and
licence; the export is built in the browser (`assets/site.js`) from the chart on screen, so it follows
the *Share by* choice. The palette (`components.py`) starts from the brand red.

## Publications

```sh
.venv/bin/python scripts/sync_publications.py
```

It collects from [OpenAlex](https://openalex.org/) the works that cite one of the `seeds`
and those whose indexed text contains `KIParla`, recording in `cites` which reference
publications each work cites. It leaves out datasets, the reference publications
themselves and duplicates (same title and first author). It refuses to write a list more
than 20% shorter than the previous one (`--force` to override). Manual curations in
`data/publications.json` are preserved across syncs: set `"curated": true` on a record to
keep it verbatim, or `"curated": ["field", ...]` to keep only those fields while updating
everything else from OpenAlex. CI deploys from the committed `data/publications.json`
without overwriting it.

In `reference`, one entry is `featured` (the citation for the whole corpus) and the others
have a `topic`.

Curate in `data/publications.yml` (`exclude` for wrong matches, `extra` for missing works)
or directly in `data/publications.json` with `curated`.
When a new reference publication appears, add it to `reference` and map its OpenAlex id to
its `bibtex` key in `seeds`.

## Look

A documentation layout (fixed top bar, section navigation, page outline), deliberately
different from [kiparla.it](https://kiparla.it/), with which it shares the brand red
`#dd3333` and the profile logo. System fonts, so no external font requests; light theme.
`assets/logo.svg` is the profile from `visual-kit/assets/Risorsa 21.svg` without the
wordmark (CC BY-NC-SA 4.0).
