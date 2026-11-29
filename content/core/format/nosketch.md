---
title: NoSketch vertical
order: 8
---

The input of the [search interface](../../search/index.md): one vertical file per conversation
(`<corpus>/vertical/conversations/<CODE>.vert`) concatenated into `<corpus>/vertical/source` in
[KIParla-NoSketch-Data](https://github.com/KIParla/KIParla-NoSketch-Data), together with a registry schema under
`registry/<corpus>`. It is generated from the [vertical TSV](tsv.md), [metadata](../metadata/files.md), and
[translations](../extensions/translations.md) by `tsv2vert.py` in [KIParla/tools](https://github.com/KIParla/tools). It is meant for the
NoSketch Engine / Manatee indexer and is not part of the module releases.

Each corpus exists either for a single module (`KIP`, `KIPasti`, `ParlaBO`, `ParlaTO`, `ParlaBZ`, `StraParlaBO`,
`StraParlaTO`) or as the conjoined `KIParla` corpus covering all modules once. Its schema and searchable features depend
on its [annotation level](../annotation/levels.md); labels and metadata values are translated into Italian.

## File structure {#structure}

A vertical file is UTF-8 plain text made of XML-like **structures** nested around **token lines** (one token per line):

1. **`<conversation ...>`** (top level — there is no corpus root element): wraps a single recording with its conversation
   metadata as attributes.
2. **`<transcription_unit ...>`**: wraps each turn with its time boundaries, audio link, optional translation and report link,
   and the speaker's `participant_*` metadata.
3. **Token lines**: one line per surface token, with tab-separated positional attributes. Multi-word `syntactic` rows in a
   `.vert.tsv` are skipped, so token lines correspond one-to-one with transcription tokens.
4. **Zero-width tags** (`<g/>`, `<pause/>`, `<nvb descr="…"/>`): self-closing structural markers placed between token lines.
   They occupy no token position, so they never interrupt phrase queries or collocations.

Because every `<transcription_unit>` in NoSketch must contain at least one token, pauses or non-verbal behaviour occurring
between turns (or making up an entire pause/NVB-only turn) are flushed at the `<conversation>` level, outside
`<transcription_unit>`. Consecutive runs of markers between two tokens collapse to at most one `<pause/>` and one
`<nvb descr="…"/>` (multiple NVB descriptions in the same gap are joined with `; `), since Manatee drops duplicate
zero-width structures at the same corpus position.

```text
<conversation code="BOA3017" full_conversation="https://kiparla.github.io/KIParla-artifacts/KIP/html/BOA3017.html" type="conversazione-libera" duration="00:30:22" duration_range="30-60 min" participants_number="4" participants="BO139,BO145,BO146,BO147" year="2019" collection_point="BO" linguistic_annotation="no">
<transcription_unit begin="1797044" end="1798208" audio_file="https://search.corpuskiparla.it/corpus/player/player.cgi?code=BOA3017&begin=1797044&end=1798208" participant_code="BO145" participant_occupation="studenti" participant_gender="F" participant_school_region="emilia-romagna" participant_age_range="21-25" participant_study_level="laurea-in-corso" report_url="https://github.com/KIParla/KIP/issues/new?…">
buoni	1153-0	b(u)oni				
a	1153-1	a				
me	1153-2	me				
piace	1153-3	piace				
un	1153-4	(u)n				
bel	1153-5	bel				
po'	1153-6	po'				
</transcription_unit>
</conversation>
```

The trailing empty tab-separated fields hold the empty `lemma`, `upos`, `variety`, and `nonce` columns. Complete real
excerpts (with long links shortened) are in the *NoSketch vertical* tab of [one excerpt in every format](excerpts.md).

## Positional attributes (token lines) {#positional}

Each module corpus emits **7** tab-separated columns per token line. The `KIParla` aggregate keeps only the **5** columns
shared across all modules (`variety` and `nonce` are omitted, because not every module marks code variation). The
registry also defines one computed attribute, `lc`.

| Col | Attribute | Modules | `KIParla` | Content and normalisation |
|---|---|---|---|---|
| 1 | `word` | ✓ | ✓ | Searchable word form, built from the TSV `form` column (lowercased canonical form without prosodic symbols). A leading `@` on pseudonymised items is stripped (`@nome` → `nome`). In level 1–2 corpora, variation/nonce prefixes (`#`, `#*`, `$`) are kept on `word` (`#je`, `$forma`); in the `KIParla` aggregate, those prefixes are stripped so queries behave uniformly across modules. |
| 2 | `token_id` | ✓ | ✓ | Unique token identifier (`<tu_id>-<token_index>`, e.g. `1153-0`), empty if missing. |
| 3 | `span` | ✓ | ✓ | Original transcribed token from the TSV `span` column, keeping enriched notation attached to the token (e.g. `b(u)oni`, `ve:ro]`, `@nome.`, `#_ je`, `qua.`); `_` becomes empty. |
| 4 | `lemma` | ✓ | ✓ | Lemma from the TSV `lemma` column (`_` becomes empty). Currently empty across all corpora (reserved for future annotation). |
| 5 | `upos` | ✓ | ✓ | Universal POS tag from the TSV `upos` column (`_` becomes empty). Currently empty across all corpora; drives conversation-level `linguistic_annotation`. |
| 6 | `variety` | ✓ | — | Code-variation label in Italian from `code_variation`: `altro` (`#` or `#_`), `incerto` (`#*`), `non specificato` (inside a `# ` unit), or empty. |
| 7 | `nonce` | ✓ | — | `sì` for a `$` nonce/non-standard token, empty otherwise. Independent of `variety`. |
| — | `lc` | ✓ | ✓ | Dynamic `utf8lowercase` attribute derived from `word` (`TRANSQUERY yes`), used for case-insensitive matching. |

## Enriched transcription symbols and Level 0 {#symbols}

Even at [annotation level 0](../annotation/levels.md), KIParla corpora include most of the
[enriched transcription conventions](../transcription/symbols.md). In the NoSketch vertical format, those phenomena appear in
two places depending on whether they attach to a token or stand between tokens:

- **Preserved in `span` on each token line**: sound prolongations (`ve:ro` → `word="vero"`, `span="ve:ro]"`), phonetic
  reductions and uncertain guesses (`b(u)oni`), overlapping speech brackets (`[è`, `ve:ro]`), loudness (`UPPERCASE`, `°word°`),
  pace (`>fast<`, `<slow>`), word-final intonation (`.`, `,`, `?`), interruptions (`~`, `-`), truncations (`po'`),
  unintelligible syllables (`xxx`), `@` pseudonymisation markers (`@nome`), and variation prefixes (`#`, `#*`, `$`, and
  unit/span-opening `#_ ` or `# `) where present. Queries targeting `[word="vero"]` find every occurrence regardless of
  notation, while `[span=".*:.*"]` matches the enriched transcription directly.
- **Turned into zero-width structures between tokens**:
  - **Prosodic linking (`=`) and elisions (`SpaceAfter=No`)** emit `<g/>` between the two tokens (displayed without a space in
    concordances, unless a `<pause/>` or `<nvb/>` intervenes). The `=` character itself is not emitted as a token.
  - **Short pauses (`(.)`)** (`type="shortpause"`) become `<pause/>`, displayed as `·(.)·`.
  - **Non-verbal behaviour (`((...))`)** (`type="nonverbalbehavior"`) becomes `<nvb descr="…"/>`, displayed as `·((…))·`. Outer
    `((` `))` and leading/trailing underscores are stripped from `descr`, while internal underscores (as in `versa_il_tè`) are
    retained because NoSketch `DISPLAYBEGIN` cannot render spaces in an attribute template.

## Structural attributes {#structural}

### `<conversation>` {#conversation-attrs}

`<conversation>` is the document structure (`DOCSTRUCTURE conversation`, `SHORTREF "=conversation.code"`). It carries `code`,
`full_conversation`, every translated column of `conversations.tsv` (hyphens turned into underscores; `unknown-participant`
omitted), plus derived attributes:

| Attribute | Meaning and registry notes |
|---|---|
| `code` | Conversation identifier (e.g. `BOA3017`). |
| `full_conversation` | Link to the static HTML transcript in `KIParla-artifacts` (`MAXLISTSIZE "0"`). In `KIParla`, each code is mapped by prefix back to its source module. |
| `linguistic_annotation` | `sì` if any token in the conversation has a non-empty `upos`, `no` otherwise (`no` everywhere in current releases). |
| `type`, `year`, `participants_number`, `participants` | Core metadata in Italian; `participants` is multivalue (`MULTIVALUE "1"`, `MULTISEP ","`). |
| `duration`, `duration_range` | `duration` (`hh:mm:ss`, `MAXLISTSIZE "0"`) and the derived five-band filter `duration_range`: `0-15 min`, `15-30 min`, `30-60 min`, `60-90 min`, `90+ min` (or `N/A`). |
| Module-specific attributes | Present only in modules whose `conversations.tsv` provides them: `collection_point` (all except `ParlaBZ`), `languages` (multivalue `,`; `KIPasti`, `ParlaBO`, `ParlaTO`, `StraParlaBO`, `StraParlaTO`), `collection_region` and `macro_region` (`KIPasti`), `community` (`StraParlaBO`, `StraParlaTO`). |

### `<transcription_unit>` {#unit-attrs}

`<transcription_unit>` is displayed in concordances via `DISPLAYBEGIN "·[%(participant_code)]·"`:

| Attribute | Meaning and registry notes |
|---|---|
| `begin`, `end` | Turn start and end times in milliseconds (`MAXLISTSIZE "0"`). |
| `audio_file` | Link to the KIParla audio player (`player.cgi?code=…&begin=…&end=…`, `MAXLISTSIZE "0"`). |
| `report_url` | Prefilled GitHub issue link (`transcription-error.yml`) on the conversation's module repository (`MAXLISTSIZE "0"`). |
| `participant_code` | Speaker code (`BO145`), or unidentified code (`???`). |
| `participant_*` | Speaker metadata columns from the translated `participants.tsv` (`participant_occupation`, `participant_gender`, `participant_age_range` everywhere; `participant_school_region` in `KIP`/`ParlaBZ`; `participant_birth_region` in the other modules; `participant_study_level` in all modules except `KIP`; `participant_L1` in `KIPasti`/`ParlaBO`; `participant_mothertongue`, `participant_age_of_arrival_italy`, `participant_years_in_italy` in `StraParlaBO`/`StraParlaTO`). Speakers without a `participants.tsv` row receive `N/A` in every field so NoSketch does not display `===NONE===`. |
| `contains_code_variation` | `sì`/`no` unit-level flag on level 1–2 corpora (`KIPasti`, `ParlaBO`, `ParlaTO`, `StraParlaBO`, `StraParlaTO`). |
| `translation` | Italian translation text for translated units (`StraParlaBO`, `StraParlaTO`; `MAXLISTSIZE "0"` in the corpus configuration/display). |

## Modules vs. the `KIParla` aggregate {#aggregate}

The `KIParla` aggregate registry is pruned automatically from the seven module registries (`registry_attrs.py`): it keeps
only positional and structural attributes declared by **every** module (excluding `variety` and `nonce`), so subcorpus
filters never miscount across modules. As a result, `KIParla` exposes the 5 shared positional attributes
(`word`, `token_id`, `span`, `lemma`, `upos`, plus `lc`) and only the conversation/speaker attributes common to all modules.
To filter by code variation, translations, or module-specific speaker attributes, query the module's own corpus.

## Querying the vertical structure (CQL examples) {#queries}

```cql
# Match a canonical word regardless of prolongations, reductions, or loudness
[word="buoni"]

# Match a phenomenon in the enriched transcription span (e.g. a prolonged vowel)
[span=".*:.*"]

# Immediate adjacency still matches across <pause/> and <nvb/>
[word="poi"] <pause/> [word="comunque"]
[word="ci"] [word="si"]

# Filter by level 1 code variation or level 2 translation
[variety="altro"]
[] within <transcription_unit contains_code_variation="sì" />
[] within <transcription_unit translation=".*casa.*" />
```

The generator options, registry internals, and Docker compilation/deployment instructions live in the
[technical reference](../../search/technical.md).
