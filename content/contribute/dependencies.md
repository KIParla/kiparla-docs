---
title: "Action and build dependencies"
order: 2
---

KIParla splits its data, tooling, search index, and documentation across several repositories. Updating one artifact
often requires regenerating derived files within the same module or propagating a new release tag downstream. This page
maps every dependency so nothing gets out of sync.

## 1. Within a module (`dev` branch) {#module}

The [`.vert.tsv` file](../core/format/tsv.md) is the pivot representation of each conversation. Edits can enter from an
ELAN file, directly in the TSV, or from the [lemmatization pipeline](lemmatization-pipeline.md), and must stay aligned
with derived views and CSVW metadata.

<figure class="schema">
<svg viewBox="0 0 860 360" width="100%" role="img" aria-label="Module-level action dependencies around the pivot vert.tsv file" style="max-width:860px;height:auto;display:block;font-family:system-ui,-apple-system,sans-serif">
  <defs>
    <marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
      <path d="M 0 1.5 L 10 5 L 0 8.5 z" fill="#4b5563"/>
    </marker>
    <marker id="arr-red" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
      <path d="M 0 1.5 L 10 5 L 0 8.5 z" fill="#ab0101"/>
    </marker>
  </defs>

  <!-- EAF input -->
  <rect x="20" y="34" width="190" height="66" rx="8" fill="#f6f7f9" stroke="#cfd5dd" stroke-width="1.5"/>
  <text x="115" y="59" text-anchor="middle" font-size="13" font-weight="700" fill="#16191d">ELAN transcription</text>
  <text x="115" y="79" text-anchor="middle" font-size="11.5" font-family="ui-monospace,Menlo,monospace" fill="#4b5563">eaf/*.eaf</text>

  <!-- Lemmatization input -->
  <rect x="20" y="218" width="190" height="72" rx="8" fill="#f6f7f9" stroke="#cfd5dd" stroke-width="1.5"/>
  <text x="115" y="243" text-anchor="middle" font-size="13" font-weight="700" fill="#16191d">Lemmatization / patches</text>
  <text x="115" y="261" text-anchor="middle" font-size="11" font-family="ui-monospace,Menlo,monospace" fill="#4b5563">wip/*.csv</text>
  <text x="115" y="277" text-anchor="middle" font-size="10.5" fill="#6b747e">make_patch / apply_patch / wip2tsv</text>

  <!-- PIVOT -->
  <rect x="315" y="106" width="225" height="106" rx="10" fill="#fff1f1" stroke="#dd3333" stroke-width="2.2"/>
  <text x="427" y="133" text-anchor="middle" font-size="11" font-weight="700" letter-spacing="0.8" fill="#ab0101">PIVOT</text>
  <text x="427" y="156" text-anchor="middle" font-size="14.5" font-weight="700" font-family="ui-monospace,Menlo,monospace" fill="#16191d">tsv/*.vert.tsv</text>
  <text x="427" y="177" text-anchor="middle" font-size="11.5" fill="#333a42">Tokens, transcription feats,</text>
  <text x="427" y="193" text-anchor="middle" font-size="11.5" fill="#333a42">code variation, lemma / UPOS</text>

  <!-- Derived formats -->
  <rect x="645" y="24" width="195" height="62" rx="8" fill="#f6f7f9" stroke="#cfd5dd" stroke-width="1.5"/>
  <text x="742" y="48" text-anchor="middle" font-size="13" font-weight="700" fill="#16191d">Linear transcripts</text>
  <text x="742" y="67" text-anchor="middle" font-size="11" font-family="ui-monospace,Menlo,monospace" fill="#4b5563">linear-enriched / -orthographic</text>

  <!-- Derived EAF -->
  <rect x="645" y="112" width="195" height="62" rx="8" fill="#f6f7f9" stroke="#cfd5dd" stroke-width="1.5"/>
  <text x="742" y="136" text-anchor="middle" font-size="13" font-weight="700" fill="#16191d">ELAN view (derived)</text>
  <text x="742" y="155" text-anchor="middle" font-size="11" font-family="ui-monospace,Menlo,monospace" fill="#4b5563">eaf/*.eaf (+ translations/)</text>

  <!-- Metadata & CSVW -->
  <rect x="645" y="200" width="195" height="72" rx="8" fill="#f6f7f9" stroke="#cfd5dd" stroke-width="1.5"/>
  <text x="742" y="224" text-anchor="middle" font-size="13" font-weight="700" fill="#16191d">Metadata &amp; CSVW</text>
  <text x="742" y="242" text-anchor="middle" font-size="11" font-family="ui-monospace,Menlo,monospace" fill="#4b5563">metadata/*.tsv</text>
  <text x="742" y="259" text-anchor="middle" font-size="11" font-family="ui-monospace,Menlo,monospace" fill="#4b5563">csv-metadata.json</text>

  <!-- Validation -->
  <rect x="315" y="280" width="225" height="58" rx="8" fill="#f6f7f9" stroke="#cfd5dd" stroke-width="1.5"/>
  <text x="427" y="304" text-anchor="middle" font-size="12.5" font-weight="700" fill="#16191d">Validation &amp; CI checks</text>
  <text x="427" y="322" text-anchor="middle" font-size="11" font-family="ui-monospace,Menlo,monospace" fill="#4b5563">validate-tsv.yml / summary.json</text>

  <!-- Arrows -->
  <path d="M 210 67 L 315 130" fill="none" stroke="#4b5563" stroke-width="1.6" marker-end="url(#arr)"/>
  <text x="255" y="88" text-anchor="middle" font-size="10.5" font-family="ui-monospace,Menlo,monospace" fill="#4b5563">sync.py --from-eaf</text>

  <path d="M 210 245 L 315 186" fill="none" stroke="#4b5563" stroke-width="1.6" marker-end="url(#arr)"/>

  <path d="M 540 132 L 645 60" fill="none" stroke="#ab0101" stroke-width="1.7" marker-end="url(#arr-red)"/>
  <text x="593" y="83" text-anchor="middle" font-size="10.5" font-family="ui-monospace,Menlo,monospace" fill="#ab0101">tsv2formats</text>

  <path d="M 540 154 L 645 144" fill="none" stroke="#ab0101" stroke-width="1.7" marker-end="url(#arr-red)"/>
  <text x="592" y="138" text-anchor="middle" font-size="10.5" font-family="ui-monospace,Menlo,monospace" fill="#ab0101">--from-vert</text>

  <path d="M 540 182 L 645 228" fill="none" stroke="#4b5563" stroke-width="1.6" marker-end="url(#arr)"/>
  <text x="593" y="220" text-anchor="middle" font-size="10.5" font-family="ui-monospace,Menlo,monospace" fill="#4b5563">generate_csvw</text>

  <path d="M 427 212 L 427 280" fill="none" stroke="#4b5563" stroke-width="1.6" marker-end="url(#arr)"/>
  <path d="M 645 256 L 540 305" fill="none" stroke="#4b5563" stroke-width="1.4" stroke-dasharray="4 3" marker-end="url(#arr)"/>
</svg>
</figure>

* **Editing `tsv/*.vert.tsv` directly (or via `apply_patch.py` / `wip2tsv.py`)**: always regenerate `eaf/*.eaf`, `linear-enriched/*.txt`, and `linear-orthographic/*.txt` (`python sync.py --from-vert tsv/<CODE>.vert.tsv`, or batch `tsv2formats.py` + `cli.py vert2eaf-layered`).
* **Editing `eaf/*.eaf` in ELAN**: run `python sync.py --from-eaf eaf/<CODE>.eaf`, which reconciles changes back into `tsv/*.vert.tsv` (preserving `tu_id`, `token_id`, `lemma`, `upos`, `feats`, `head`, `deprel`, `NormForm=`, and `Language=`), updates `linear-*/` and `translations/`, and refreshes validation reports.
* **Adding, removing, or changing columns or rows in `tsv/*.vert.tsv` or `metadata/*.tsv`**: regenerate `csv-metadata.json` with `python csvw/generate_csvw.py <Module>`. On push, `validate-tsv.yml` checks both against CSVW.

## 2. Module release & downstream propagation {#release}

Once changes on `dev` are verified, publishing a new tag on `main` propagates across the collection, search corpus, HTML/PDF artifacts, documentation site, and optional treebank release.

<figure class="schema">
<svg viewBox="0 0 860 410" width="100%" role="img" aria-label="Cross-repository dependency graph triggered by a module release tag" style="max-width:860px;height:auto;display:block;font-family:system-ui,-apple-system,sans-serif">
  <defs>
    <marker id="arr2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
      <path d="M 0 1.5 L 10 5 L 0 8.5 z" fill="#4b5563"/>
    </marker>
    <marker id="arr2-red" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
      <path d="M 0 1.5 L 10 5 L 0 8.5 z" fill="#ab0101"/>
    </marker>
  </defs>

  <!-- Step 1: dev -> main tag -->
  <rect x="20" y="155" width="185" height="92" rx="10" fill="#fff1f1" stroke="#dd3333" stroke-width="2.2"/>
  <text x="112" y="180" text-anchor="middle" font-size="11" font-weight="700" letter-spacing="0.7" fill="#ab0101">MODULE RELEASE</text>
  <text x="112" y="202" text-anchor="middle" font-size="13.5" font-weight="700" fill="#16191d">dev → main + vX.Y.Z</text>
  <text x="112" y="220" text-anchor="middle" font-size="11" font-family="ui-monospace,Menlo,monospace" fill="#333a42">CITATION.cff + antora.yml</text>
  <text x="112" y="236" text-anchor="middle" font-size="10.5" fill="#6b747e">GitHub Release → changelog</text>

  <!-- Branch A: KIParla-artifacts -->
  <rect x="295" y="24" width="235" height="72" rx="8" fill="#f6f7f9" stroke="#cfd5dd" stroke-width="1.5"/>
  <text x="412" y="49" text-anchor="middle" font-size="13" font-weight="700" fill="#16191d">KIParla-artifacts</text>
  <text x="412" y="67" text-anchor="middle" font-size="11" font-family="ui-monospace,Menlo,monospace" fill="#4b5563">&lt;Module&gt;/html/, pdf/, tsv/</text>
  <text x="412" y="83" text-anchor="middle" font-size="10.5" fill="#6b747e">generate_artifacts.py (linear2html)</text>

  <!-- Branch B: KIParla-collection -->
  <rect x="295" y="120" width="235" height="72" rx="8" fill="#f6f7f9" stroke="#cfd5dd" stroke-width="1.5"/>
  <text x="412" y="145" text-anchor="middle" font-size="13" font-weight="700" fill="#16191d">KIParla-collection (+ tag)</text>
  <text x="412" y="163" text-anchor="middle" font-size="11" font-family="ui-monospace,Menlo,monospace" fill="#4b5563">tsv/, eaf/, linear-*/, metadata/</text>
  <text x="412" y="179" text-anchor="middle" font-size="10.5" fill="#6b747e">regenerate_local.py → collection_filter</text>

  <!-- Branch C: KIParla-NoSketch-Data -->
  <rect x="295" y="216" width="235" height="72" rx="8" fill="#f6f7f9" stroke="#cfd5dd" stroke-width="1.5"/>
  <text x="412" y="241" text-anchor="middle" font-size="13" font-weight="700" fill="#16191d">KIParla-NoSketch-Data</text>
  <text x="412" y="259" text-anchor="middle" font-size="11" font-family="ui-monospace,Menlo,monospace" fill="#4b5563">vertical/, registry/, metadata/</text>
  <text x="412" y="275" text-anchor="middle" font-size="10.5" fill="#6b747e">tsv2vert.py + translate_metadata + prune</text>

  <!-- Branch D: kiparla-docs -->
  <rect x="295" y="314" width="235" height="76" rx="8" fill="#f6f7f9" stroke="#cfd5dd" stroke-width="1.5"/>
  <text x="412" y="338" text-anchor="middle" font-size="13" font-weight="700" fill="#16191d">kiparla-docs (this site)</text>
  <text x="412" y="356" text-anchor="middle" font-size="11" font-family="ui-monospace,Menlo,monospace" fill="#4b5563">data/snapshot/, examples/, issues</text>
  <text x="412" y="373" text-anchor="middle" font-size="10.5" fill="#6b747e">sync_modules + sync_examples + build.py</text>

  <!-- Terminal nodes on right -->
  <rect x="615" y="138" width="225" height="70" rx="8" fill="#fff8f8" stroke="#e4b4b4" stroke-width="1.5"/>
  <text x="727" y="162" text-anchor="middle" font-size="13" font-weight="700" fill="#16191d">NoSketch Engine server</text>
  <text x="727" y="180" text-anchor="middle" font-size="11" font-family="ui-monospace,Menlo,monospace" fill="#ab0101">make compile FORCE_RECOMPILE=1</text>
  <text x="727" y="196" text-anchor="middle" font-size="10.5" fill="#6b747e">Manatee binary indices</text>

  <rect x="615" y="24" width="225" height="72" rx="8" fill="#f6f7f9" stroke="#cfd5dd" stroke-width="1.5"/>
  <text x="727" y="49" text-anchor="middle" font-size="13" font-weight="700" fill="#16191d">UD_Italian-KIParlaForest</text>
  <text x="727" y="67" text-anchor="middle" font-size="11" font-family="ui-monospace,Menlo,monospace" fill="#4b5563">output/*.conllu splits</text>
  <text x="727" y="83" text-anchor="middle" font-size="10.5" fill="#6b747e">morphology-pipeline (if annotated)</text>

  <rect x="615" y="314" width="225" height="76" rx="8" fill="#f6f7f9" stroke="#cfd5dd" stroke-width="1.5"/>
  <text x="727" y="339" text-anchor="middle" font-size="13" font-weight="700" fill="#16191d">GitHub Pages deploy</text>
  <text x="727" y="357" text-anchor="middle" font-size="11" font-family="ui-monospace,Menlo,monospace" fill="#4b5563">pages.yml (CI / cron)</text>
  <text x="727" y="374" text-anchor="middle" font-size="10.5" fill="#6b747e">Reads tags, collection &amp; verticals</text>

  <!-- Release -> downstream -->
  <path d="M 205 174 L 295 66" fill="none" stroke="#ab0101" stroke-width="1.7" marker-end="url(#arr2-red)"/>
  <path d="M 205 190 L 295 156" fill="none" stroke="#ab0101" stroke-width="1.7" marker-end="url(#arr2-red)"/>
  <path d="M 205 212 L 295 250" fill="none" stroke="#ab0101" stroke-width="1.7" marker-end="url(#arr2-red)"/>
  <path d="M 205 232 L 295 346" fill="none" stroke="#4b5563" stroke-width="1.6" marker-end="url(#arr2)"/>

  <!-- Collection -> NoSketch Data -->
  <path d="M 412 192 L 412 216" fill="none" stroke="#4b5563" stroke-width="1.5" marker-end="url(#arr2)"/>

  <!-- NoSketch Data -> Server + Docs -->
  <path d="M 530 245 L 615 180" fill="none" stroke="#ab0101" stroke-width="1.7" marker-end="url(#arr2-red)"/>
  <path d="M 530 266 L 615 326" fill="none" stroke="#4b5563" stroke-width="1.4" stroke-dasharray="4 3" marker-end="url(#arr2)"/>

  <!-- Artifacts -> Treebank note / NoSketch -->
  <path d="M 530 352 L 615 352" fill="none" stroke="#4b5563" stroke-width="1.6" marker-end="url(#arr2)"/>
  <path d="M 205 164 C 260 15, 510 5, 615 48" fill="none" stroke="#4b5563" stroke-width="1.4" stroke-dasharray="4 3" marker-end="url(#arr2)"/>
</svg>
</figure>

## 3. Quick action matrix: "If I changed X, what must run next?" {#matrix}

| What changed | Derived outputs to regenerate | How it runs | Guide |
|---|---|---|---|
| **Single `.vert.tsv` pivot** (`tsv/<CODE>.vert.tsv`) | `eaf/<CODE>.eaf`, `linear-enriched/`, `linear-orthographic/`, `summary.json`, validation report | `python sync.py --from-vert tsv/<CODE>.vert.tsv` | [ELAN sync](../core/format/eaf.md#_editing_and_syncing) |
| **Single ELAN file** (`eaf/<CODE>.eaf`) | `tsv/<CODE>.vert.tsv` (reconciled), `linear-*/`, `translations/`, `summary.json` | `python sync.py --from-eaf eaf/<CODE>.eaf` | [ELAN sync](../core/format/eaf.md#_editing_and_syncing) |
| **Lemmatization sheet** (`wip/<Module>/<CODE>.csv`) | Transcription fixes, refreshed positions, and `lemma`/`upos`/`NormForm=` (`apply_patch.py`), then `eaf/` & `linear-*/` | `apply_patch.py` (`--mode transcription`, then `--mode pos`, or default `both`) → `sync.py --from-vert` | [Lemmatization pipeline](lemmatization-pipeline.md) |
| **Many `.vert.tsv` or `.vert.tsv` schema** | All `tsv/*.vert.tsv`, `linear-*/`, `csv-metadata.json` (`eaf/` if tokenization/alignment changed) | Batch `tools` (`serialize.process`, `reconcile_vert`, `tsv2formats.py`, `generate_csvw.py`) | [TSV format](../core/format/tsv.md) |
| **`metadata/conversations.tsv` or `participants.tsv`** | `csv-metadata.json`, `unknown-participant` column; push validates CSVW | `check_participants.py` + `csvw/generate_csvw.py` (`validate-tsv.yml` on push) | [Metadata files](../core/metadata/files.md) |
| **Module release tag (`vX.Y.Z`)** | `docs/antora.yml`, `changelog.adoc`; then `KIParla-collection` (+ tag), `KIParla-NoSketch-Data`, `KIParla-artifacts` | `release.yml` + `update-changelog.yml` on GitHub; `regenerate_local.py` + `generate_artifacts.py` locally | [Release guide](release.md), [Collection automation](collection-automation.md) |
| **`KIParla-NoSketch-Data` verticals or registries** | Compiled Manatee indices on NoSketch Engine (Docker / production server) | `make compile FORCE_RECOMPILE=1` (after `build-sources.sh` in `regenerate_local.py`) | [NoSketch technical reference](../search/technical.md) |
| **Modules with treebank splits** (`tsv/*.vert.tsv` + `.conllu`) | Updated morphological features, `KID` links, variation in `MISC`, release splits | `UD_Italian-KIParlaForest/morphology-pipeline/code/pipeline.py` | [Treebank pipeline](treebank-pipeline.md) |
| **Module releases, schemas, or examples** | `data/snapshot/*.json`, `data/examples/*.json`, `data/known-issues.json`, `_site/` | `sync_modules.py`, `sync_examples.py`, `sync_known_issues.py`, `build.py --search` (and nightly/push CI `pages.yml`) | [Contribute](index.md) |

## Automated vs. manual steps {#automation}

* **Automated on GitHub:**
  * `validate-tsv.yml` checks `tsv/` and `metadata/` against `csv-metadata.json` whenever those folders are pushed in a module.
  * `release.yml` (`workflow_dispatch`) bumps `docs/antora.yml`, tags `vX.Y.Z`, and opens a draft release; publishing that release fires `update-changelog.yml` to update `docs/modules/ROOT/pages/changelog.adoc`.
  * `pages.yml` in `kiparla-docs` clones released module tags (skipping unreleased `dev`), refreshes snapshots and examples, and deploys GitHub Pages on push, `module-released` dispatch, or the daily schedule.
* **Run locally by maintainers:**
  * `tools/sync.py` (`--from-vert` / `--from-eaf`) and `tools/csvw/generate_csvw.py` when editing module data on `dev`.
  * `tools/regenerate_local.py` to rebuild `KIParla-collection` and `KIParla-NoSketch-Data` together in one pass from module tags (note: if the `.vert.tsv` column schema itself changed, bump `KIParla-collection` to a major version rather than a patch).
  * `tools/generate_artifacts.py` to regenerate per-conversation HTML, PDF, and TSV bundles in `KIParla-artifacts` (supports `--only CODE...` for targeted patch releases).
  * Recompiling NoSketch Engine corpora (`compilecorp` / `make compile FORCE_RECOMPILE=1`) after pushing `KIParla-NoSketch-Data`.
