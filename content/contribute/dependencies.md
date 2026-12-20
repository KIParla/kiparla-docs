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
  <text x="112" y="220" text-anchor="middle" font-size="11" font-family="ui-monospace,Menlo,monospace" fill="#333a42">CITATION.cff</text>
  <text x="112" y="236" text-anchor="middle" font-size="10.5" fill="#6b747e">GitHub Release → CHANGELOG.md</text>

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

## 3. Script dependencies in `tools/` {#scripts}

The [`KIParla/tools`](https://github.com/KIParla/tools) repository is organized in four layers: top-level **orchestrators / CLI entrypoints**, **domain processing & conversion scripts**, **core engine / standalone utilities**, and **shared base libraries** imported across the stack.

<figure class="schema">
<svg viewBox="0 0 880 510" width="100%" role="img" aria-label="Layered dependency diagram of Python scripts in KIParla tools" style="max-width:880px;height:auto;display:block;font-family:system-ui,-apple-system,sans-serif">
  <defs>
    <marker id="arr3" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1.5 L 10 5 L 0 8.5 z" fill="#4b5563"/>
    </marker>
    <marker id="arr3-red" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1.5 L 10 5 L 0 8.5 z" fill="#ab0101"/>
    </marker>
  </defs>

  <!-- Band labels -->
  <text x="16" y="16" font-size="10" font-weight="700" letter-spacing="0.8" fill="#ab0101">1. ENTRYPOINTS / ORCHESTRATORS</text>

  <!-- Layer 1: Entrypoints -->
  <rect x="16" y="24" width="150" height="62" rx="8" fill="#fff1f1" stroke="#dd3333" stroke-width="1.8"/>
  <text x="91" y="47" text-anchor="middle" font-size="12.5" font-weight="700" font-family="ui-monospace,Menlo,monospace" fill="#16191d">cli.py</text>
  <text x="91" y="64" text-anchor="middle" font-size="10" fill="#4b5563">process · vert2eaf</text>
  <text x="91" y="77" text-anchor="middle" font-size="10" fill="#4b5563">vert2tei · align</text>

  <rect x="182" y="24" width="152" height="62" rx="8" fill="#fff1f1" stroke="#dd3333" stroke-width="1.8"/>
  <text x="258" y="47" text-anchor="middle" font-size="12.5" font-weight="700" font-family="ui-monospace,Menlo,monospace" fill="#16191d">sync.py</text>
  <text x="258" y="64" text-anchor="middle" font-size="10" fill="#4b5563">--from-eaf</text>
  <text x="258" y="77" text-anchor="middle" font-size="10" fill="#4b5563">--from-vert</text>

  <rect x="350" y="24" width="160" height="62" rx="8" fill="#fff1f1" stroke="#dd3333" stroke-width="1.8"/>
  <text x="430" y="47" text-anchor="middle" font-size="12.5" font-weight="700" font-family="ui-monospace,Menlo,monospace" fill="#16191d">apply_patch.py</text>
  <text x="430" y="64" text-anchor="middle" font-size="10" fill="#4b5563">WIP CSV → .vert.tsv</text>
  <text x="430" y="77" text-anchor="middle" font-size="10" fill="#4b5563">transcription &amp; PoS</text>

  <rect x="526" y="24" width="172" height="62" rx="8" fill="#fff1f1" stroke="#dd3333" stroke-width="1.8"/>
  <text x="612" y="47" text-anchor="middle" font-size="12.5" font-weight="700" font-family="ui-monospace,Menlo,monospace" fill="#16191d">regenerate_local.py</text>
  <text x="612" y="64" text-anchor="middle" font-size="10" fill="#4b5563">collection · NoSketch</text>
  <text x="612" y="77" text-anchor="middle" font-size="10" fill="#4b5563">org profile README</text>

  <rect x="714" y="24" width="150" height="62" rx="8" fill="#fff1f1" stroke="#dd3333" stroke-width="1.8"/>
  <text x="789" y="46" text-anchor="middle" font-size="11.5" font-weight="700" font-family="ui-monospace,Menlo,monospace" fill="#16191d">generate_artifacts</text>
  <text x="789" y="62" text-anchor="middle" font-size="11.5" font-weight="700" font-family="ui-monospace,Menlo,monospace" fill="#16191d">build_index.py</text>
  <text x="789" y="77" text-anchor="middle" font-size="10" fill="#4b5563">HTML · PDF · index</text>

  <!-- Band 2 label -->
  <text x="16" y="122" font-size="10" font-weight="700" letter-spacing="0.8" fill="#4b5563">2. DOMAIN PROCESSING &amp; CONVERSION MODULES</text>

  <!-- Layer 2: Domain modules -->
  <rect x="16" y="130" width="150" height="122" rx="8" fill="#f6f7f9" stroke="#cfd5dd" stroke-width="1.5"/>
  <text x="91" y="150" text-anchor="middle" font-size="11" font-weight="700" fill="#16191d">Core pipeline</text>
  <text x="91" y="170" text-anchor="middle" font-size="11" font-family="ui-monospace,Menlo,monospace" fill="#333a42">serialize.py</text>
  <text x="91" y="187" text-anchor="middle" font-size="10" fill="#6b747e">↓</text>
  <text x="91" y="202" text-anchor="middle" font-size="11" font-family="ui-monospace,Menlo,monospace" fill="#333a42">data.py</text>
  <text x="91" y="221" text-anchor="middle" font-size="10.5" font-family="ui-monospace,Menlo,monospace" fill="#4b5563">alignment.py</text>
  <text x="91" y="239" text-anchor="middle" font-size="10.5" font-family="ui-monospace,Menlo,monospace" fill="#4b5563">audio_check.py</text>

  <rect x="182" y="130" width="152" height="122" rx="8" fill="#f6f7f9" stroke="#cfd5dd" stroke-width="1.5"/>
  <text x="258" y="150" text-anchor="middle" font-size="11" font-weight="700" fill="#16191d">ELAN / Linear / Sync</text>
  <text x="258" y="170" text-anchor="middle" font-size="10.5" font-family="ui-monospace,Menlo,monospace" fill="#333a42">eaf_layered.py</text>
  <text x="258" y="187" text-anchor="middle" font-size="10.5" font-family="ui-monospace,Menlo,monospace" fill="#333a42">tsv2eaf_layered.py</text>
  <text x="258" y="204" text-anchor="middle" font-size="10.5" font-family="ui-monospace,Menlo,monospace" fill="#333a42">reconcile.py</text>
  <text x="258" y="221" text-anchor="middle" font-size="10.5" font-family="ui-monospace,Menlo,monospace" fill="#333a42">tsv2formats.py</text>
  <text x="258" y="238" text-anchor="middle" font-size="10.5" font-family="ui-monospace,Menlo,monospace" fill="#4b5563">tsv2tei.py</text>

  <rect x="350" y="130" width="160" height="122" rx="8" fill="#f6f7f9" stroke="#cfd5dd" stroke-width="1.5"/>
  <text x="430" y="150" text-anchor="middle" font-size="11" font-weight="700" fill="#16191d">Patching &amp; IDs</text>
  <text x="430" y="170" text-anchor="middle" font-size="10.5" font-family="ui-monospace,Menlo,monospace" fill="#333a42">make_patch.py</text>
  <text x="430" y="187" text-anchor="middle" font-size="10.5" font-family="ui-monospace,Menlo,monospace" fill="#333a42">wip2tsv.py</text>
  <text x="430" y="204" text-anchor="middle" font-size="10.5" font-family="ui-monospace,Menlo,monospace" fill="#333a42">refresh_positions.py</text>
  <text x="430" y="221" text-anchor="middle" font-size="10.5" font-family="ui-monospace,Menlo,monospace" fill="#333a42">unit_check.py</text>
  <text x="430" y="238" text-anchor="middle" font-size="10.5" font-family="ui-monospace,Menlo,monospace" fill="#4b5563">→ realign_token_ids.py</text>

  <rect x="526" y="130" width="172" height="122" rx="8" fill="#f6f7f9" stroke="#cfd5dd" stroke-width="1.5"/>
  <text x="612" y="150" text-anchor="middle" font-size="11" font-weight="700" fill="#16191d">Collection &amp; NoSketch</text>
  <text x="612" y="170" text-anchor="middle" font-size="10.5" font-family="ui-monospace,Menlo,monospace" fill="#333a42">collection_filter.py</text>
  <text x="612" y="187" text-anchor="middle" font-size="10.5" font-family="ui-monospace,Menlo,monospace" fill="#333a42">merge_metadata.py</text>
  <text x="612" y="204" text-anchor="middle" font-size="10.5" font-family="ui-monospace,Menlo,monospace" fill="#333a42">translate_metadata.py</text>
  <text x="612" y="221" text-anchor="middle" font-size="10.5" font-family="ui-monospace,Menlo,monospace" fill="#333a42">tsv2vert.py</text>
  <text x="612" y="238" text-anchor="middle" font-size="10.5" font-family="ui-monospace,Menlo,monospace" fill="#4b5563">→ registry_attrs.py</text>

  <rect x="714" y="130" width="150" height="122" rx="8" fill="#f6f7f9" stroke="#cfd5dd" stroke-width="1.5"/>
  <text x="789" y="150" text-anchor="middle" font-size="11" font-weight="700" fill="#16191d">Render &amp; Checks</text>
  <text x="789" y="170" text-anchor="middle" font-size="10.5" font-family="ui-monospace,Menlo,monospace" fill="#333a42">linear2html.py</text>
  <text x="789" y="189" text-anchor="middle" font-size="10.5" font-family="ui-monospace,Menlo,monospace" fill="#333a42">check_participants.py</text>
  <text x="789" y="208" text-anchor="middle" font-size="10.5" font-family="ui-monospace,Menlo,monospace" fill="#333a42">generate_validation_</text>
  <text x="789" y="221" text-anchor="middle" font-size="10.5" font-family="ui-monospace,Menlo,monospace" fill="#333a42">report.py</text>
  <text x="789" y="239" text-anchor="middle" font-size="10.5" font-family="ui-monospace,Menlo,monospace" fill="#4b5563">csvw/generate_csvw.py</text>

  <!-- Layer 1 -> Layer 2 vertical & cross arrows -->
  <path d="M 91 86 L 91 130" fill="none" stroke="#ab0101" stroke-width="1.6" marker-end="url(#arr3-red)"/>
  <path d="M 140 86 L 210 130" fill="none" stroke="#4b5563" stroke-width="1.3" marker-end="url(#arr3)"/>
  <path d="M 258 86 L 258 130" fill="none" stroke="#ab0101" stroke-width="1.6" marker-end="url(#arr3-red)"/>
  <path d="M 218 86 L 138 130" fill="none" stroke="#4b5563" stroke-width="1.3" marker-end="url(#arr3)"/>
  <path d="M 430 86 L 430 130" fill="none" stroke="#ab0101" stroke-width="1.6" marker-end="url(#arr3-red)"/>
  <path d="M 612 86 L 612 130" fill="none" stroke="#ab0101" stroke-width="1.6" marker-end="url(#arr3-red)"/>
  <path d="M 552 86 C 480 112, 345 102, 298 130" fill="none" stroke="#4b5563" stroke-width="1.2" stroke-dasharray="4 3" marker-end="url(#arr3)"/>
  <path d="M 668 86 L 748 130" fill="none" stroke="#4b5563" stroke-width="1.2" stroke-dasharray="4 3" marker-end="url(#arr3)"/>
  <path d="M 789 86 L 789 130" fill="none" stroke="#ab0101" stroke-width="1.6" marker-end="url(#arr3-red)"/>

  <!-- Cross-module horizontal dependency: refresh_positions -> Core pipeline -->
  <path d="M 350 202 C 330 272, 165 272, 140 252" fill="none" stroke="#4b5563" stroke-width="1.2" stroke-dasharray="4 3" marker-end="url(#arr3)"/>

  <!-- Band 3 label -->
  <text x="16" y="286" font-size="10" font-weight="700" letter-spacing="0.8" fill="#4b5563">3. CORE ENGINE &amp; STANDALONE UTILITIES</text>

  <!-- Layer 3: Core engine & standalone tools -->
  <rect x="16" y="294" width="248" height="82" rx="8" fill="#fafbfc" stroke="#cfd5dd" stroke-width="1.5"/>
  <text x="140" y="315" text-anchor="middle" font-size="11" font-weight="700" fill="#16191d">Tokenization &amp; Normalization</text>
  <text x="140" y="336" text-anchor="middle" font-size="11" font-family="ui-monospace,Menlo,monospace" fill="#333a42">tokens.py  ·  normalize.py</text>
  <text x="140" y="357" text-anchor="middle" font-size="10" fill="#6b747e">Called by data.py &amp; refresh_positions.py</text>

  <rect x="280" y="294" width="280" height="82" rx="8" fill="#fafbfc" stroke="#cfd5dd" stroke-width="1.5"/>
  <text x="420" y="315" text-anchor="middle" font-size="11" font-weight="700" fill="#16191d">Validation, Metadata &amp; Stats</text>
  <text x="420" y="336" text-anchor="middle" font-size="10.5" font-family="ui-monospace,Menlo,monospace" fill="#333a42">validate_csvw.py  ·  derive_metadata.py</text>
  <text x="420" y="355" text-anchor="middle" font-size="10.5" font-family="ui-monospace,Menlo,monospace" fill="#333a42">summarize.py  ·  eaf2csv.py</text>

  <rect x="576" y="294" width="288" height="82" rx="8" fill="#fafbfc" stroke="#cfd5dd" stroke-width="1.5"/>
  <text x="720" y="315" text-anchor="middle" font-size="11" font-weight="700" fill="#16191d">ASR, Explorer &amp; Pre-annotation</text>
  <text x="720" y="336" text-anchor="middle" font-size="10.5" font-family="ui-monospace,Menlo,monospace" fill="#333a42">whisperx_run.py → whisperx_align.py</text>
  <text x="720" y="355" text-anchor="middle" font-size="10.5" font-family="ui-monospace,Menlo,monospace" fill="#333a42">asr2kiparla* · build_explorer · preannotate_udpipe</text>

  <!-- Layer 2 -> Layer 3 arrows -->
  <path d="M 91 252 L 91 294" fill="none" stroke="#ab0101" stroke-width="1.6" marker-end="url(#arr3-red)"/>
  <path d="M 390 252 L 220 294" fill="none" stroke="#4b5563" stroke-width="1.2" stroke-dasharray="4 3" marker-end="url(#arr3)"/>
  <path d="M 750 252 L 495 294" fill="none" stroke="#4b5563" stroke-width="1.2" stroke-dasharray="4 3" marker-end="url(#arr3)"/>

  <!-- Band 4 label -->
  <text x="16" y="408" font-size="10" font-weight="700" letter-spacing="0.8" fill="#4b5563">4. SHARED BASE LIBRARIES (IMPORTED ACROSS ALL LAYERS)</text>

  <!-- Layer 4: Shared base libraries -->
  <rect x="16" y="416" width="848" height="62" rx="8" fill="#f3f4f6" stroke="#b8c0cc" stroke-width="1.5" stroke-dasharray="5 3"/>
  <text x="440" y="443" text-anchor="middle" font-size="12" font-weight="700" font-family="ui-monospace,Menlo,monospace" fill="#16191d">config.py  ·  dataflags.py  ·  jefferson_feats.py  ·  variety.py  ·  textutil.py  ·  args_check.py</text>
  <text x="440" y="463" text-anchor="middle" font-size="10.5" fill="#4b5563">YAML module configs · enums · transcription_feats parser · code_variation / iter_vert_rows · UTF-8 NFC I/O · CLI validators</text>

  <!-- Legend -->
  <line x1="16" y1="497" x2="42" y2="497" stroke="#ab0101" stroke-width="1.6" marker-end="url(#arr3-red)"/>
  <text x="48" y="501" font-size="10" fill="#4b5563">Primary pipeline / invocation flow</text>
  <line x1="230" y1="497" x2="256" y2="497" stroke="#4b5563" stroke-width="1.3" stroke-dasharray="4 3" marker-end="url(#arr3)"/>
  <text x="262" y="501" font-size="10" fill="#4b5563">Cross-module helper import / subprocess call</text>
</svg>
</figure>

| Orchestrator / Script | Direct script dependencies | Role |
|---|---|---|
| **`cli.py`** | `serialize`, `data`, `tsv2eaf_layered`, `tsv2tei`, `alignment`, `audio_check`, `config`, `args_check` | Main CLI (`process`, `eaf2csv`, `vert2eaf-layered`, `vert2tei`, `align`). |
| **`sync.py`** | `eaf_layered`, `serialize`, `reconcile`, `tsv2eaf_layered`, `tsv2formats`, `audio_check`, `check_participants`, `generate_validation_report`, `config` | One-shot `--from-eaf` / `--from-vert` single-conversation sync. |
| **`serialize.py`** → **`data.py`** | `data` → `tokens`, `normalize`, `dataflags`, `textutil` | Core normalization, tokenization, overlap resolution, split-word continuations (`Continues`), and `.vert.tsv` writing. |
| **`apply_patch.py`** | `make_patch`, `wip2tsv`, `refresh_positions`, `unit_check` (→ `realign_token_ids`), `config` | Applies transcription edits and `lemma`/`upos`/`syntactic` rows from `lemmatization-project` WIP CSVs. |
| **`refresh_positions.py`** | `serialize`, `data`, `normalize`, `config`, `dataflags`, `jefferson_feats`, `textutil` | Recomputes character offsets (`prolongations`, `pace`, `guesses`, `overlaps`) after in-place TSV edits. |
| **`regenerate_local.py`** | `collection_filter`, `tsv2formats`, `merge_metadata`, `csvw/generate_csvw`, `translate_metadata`, `tsv2vert` (→ `registry_attrs`) | Rebuilds `KIParla-collection`, `KIParla-NoSketch-Data`, and `.github/profile/README.md` from released module tags. |
| **`generate_artifacts.py`** & **`build_index.py`** | `linear2html` (→ `jefferson_feats`, `variety`), `args_check` | Generates per-conversation HTML/PDF views and the filterable `index.html` in `KIParla-artifacts`. |
| **`validate_csvw.py`** & **`generate_validation_report.py`** | `csvw/generate_csvw`, `check_participants` | Validates module TSV/metadata tables against `csv-metadata.json` and builds validation reports. |

Full CLI reference: [Scripts reference (`tools`)](https://kiparla.github.io/tools/scripts.html).

## 4. Quick action matrix: "If I changed X, what must run next?" {#matrix}

| What changed | Derived outputs to regenerate | How it runs | Guide |
|---|---|---|---|
| **Single `.vert.tsv` pivot** (`tsv/<CODE>.vert.tsv`) | `eaf/<CODE>.eaf`, `linear-enriched/`, `linear-orthographic/`, `summary.json`, validation report | `python sync.py --from-vert tsv/<CODE>.vert.tsv` | [ELAN sync](../core/format/eaf.md#_editing_and_syncing) |
| **Single ELAN file** (`eaf/<CODE>.eaf`) | `tsv/<CODE>.vert.tsv` (reconciled), `linear-*/`, `translations/`, `summary.json` | `python sync.py --from-eaf eaf/<CODE>.eaf` | [ELAN sync](../core/format/eaf.md#_editing_and_syncing) |
| **Lemmatization sheet** (`wip/<Module>/<CODE>.csv`) | Transcription fixes, refreshed positions, and `lemma`/`upos`/`NormForm=` (`apply_patch.py`), then `eaf/` & `linear-*/` | `apply_patch.py` (`--mode transcription`, then `--mode pos`, or default `both`) → `sync.py --from-vert` | [Lemmatization pipeline](lemmatization-pipeline.md) |
| **Many `.vert.tsv` or `.vert.tsv` schema** | All `tsv/*.vert.tsv`, `linear-*/`, `csv-metadata.json` (`eaf/` if tokenization/alignment changed) | Batch `tools` (`serialize.process`, `reconcile_vert`, `tsv2formats.py`, `generate_csvw.py`) | [TSV format](../core/format/tsv.md) |
| **`metadata/conversations.tsv` or `participants.tsv`** | `csv-metadata.json`, `unknown-participant` column; push validates CSVW | `check_participants.py` + `csvw/generate_csvw.py` (`validate-tsv.yml` on push) | [Metadata files](../core/metadata/files.md) |
| **Module release tag (`vX.Y.Z`)** | `CHANGELOG.md`; then `KIParla-collection` (+ tag), `KIParla-NoSketch-Data`, `KIParla-artifacts`, `.github/profile/README.md` | `release.yml` + `update-changelog.yml` on GitHub; `regenerate_local.py` + `generate_artifacts.py` locally | [Release guide](release.md), [Collection automation](collection-automation.md) |
| **`KIParla-NoSketch-Data` verticals or registries** | Compiled Manatee indices on NoSketch Engine (Docker / production server) | `make compile FORCE_RECOMPILE=1` (after `build-sources.sh` in `regenerate_local.py`) | [NoSketch technical reference](../search/technical.md) |
| **Modules with treebank splits** (`tsv/*.vert.tsv` + `.conllu`) | Updated morphological features, `KID` links, variation in `MISC`, release splits | `UD_Italian-KIParlaForest/morphology-pipeline/code/pipeline.py` | [Treebank pipeline](treebank-pipeline.md) |
| **Module releases, schemas, or examples** | `data/snapshot/*.json`, `data/examples/*.json`, `data/known-issues.json`, `_site/` | `sync_modules.py`, `sync_examples.py`, `sync_known_issues.py`, `build.py --search` (and nightly/push CI `pages.yml`) | [Contribute](index.md) |

## Automated vs. manual steps {#automation}

* **Automated on GitHub:**
  * `validate-tsv.yml` checks `tsv/` and `metadata/` against `csv-metadata.json` whenever those folders are pushed in a module.
  * `release.yml` (`workflow_dispatch`) reads `CITATION.cff`, tags `vX.Y.Z`, and opens a draft release; publishing that release fires `update-changelog.yml` to prepend the notes to `CHANGELOG.md`.
  * `pages.yml` in `kiparla-docs` clones released module tags (skipping unreleased `dev`), refreshes snapshots and examples, and deploys GitHub Pages on push, `module-released` dispatch, or the daily schedule.
* **Run locally by maintainers:**
  * `tools/sync.py` (`--from-vert` / `--from-eaf`) and `tools/csvw/generate_csvw.py` when editing module data on `dev`.
  * `tools/regenerate_local.py` to rebuild `KIParla-collection` and `KIParla-NoSketch-Data` together in one pass from module tags (note: if the `.vert.tsv` column schema itself changed, bump `KIParla-collection` to a major version rather than a patch).
  * `tools/generate_artifacts.py` to regenerate per-conversation HTML, PDF, and TSV bundles in `KIParla-artifacts` (supports `--only CODE...` for targeted patch releases).
  * Recompiling NoSketch Engine corpora (`compilecorp` / `make compile FORCE_RECOMPILE=1`) after pushing `KIParla-NoSketch-Data`.
