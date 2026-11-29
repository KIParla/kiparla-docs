---
title: "Processing warnings and errors"
order: 12
---

When a module is processed with the [KIParla tools](https://github.com/KIParla/tools), the pipeline
validates and normalizes each transcription unit (`normalize.py`), aligns overlaps across speakers
(`data.py`), tokenizes the text (`tokens.py`), and compares the last timestamp with the recording
duration (`audio_check.py`).

Two kinds of diagnostics are recorded per conversation and summarized on each module's **Known
issues** page:

* **Warnings** record automatic normalizations and reconciliations already applied by the pipeline
  during export, as well as recording-length discrepancies (`AUDIO_OVERRUN`, `AUDIO_UNDERRUN`).
* **Errors** mark structural problems in the transcription, time-overlap mismatches, or unparsed
  tokens that the pipeline could not fix automatically and that remain in the released data.

See also [automatic normalization](normalization.md) for examples of the main cleanup rules.

## Errors {#errors}

Errors signal notation or alignment issues that need manual inspection in the source `.eaf` / `.vert.tsv`.

| Rule | Meaning | Effect on derived data |
|---|---|---|
| `UNBALANCED_DOTS` | Odd number of `°` low-volume markers in a unit. | Low-volume spans are not extracted for that unit (`Volume=Low` omitted). |
| `UNBALANCED_PACE` | Unclosed or nested `<...>` (slow) or `>...<` (fast) pace markers. | Pace spans are not extracted for that unit. |
| `UNBALANCED_GUESS` | Unclosed or nested `(...)` brackets (after masking `(.)` and `((...))`). | Guess and reduction spans are not extracted for that unit. |
| `UNBALANCED_OVERLAP` | Unclosed or nested `[...]` overlap brackets. | Overlap spans are not extracted for that unit. |
| `OVERLAPS:MISSING_ANNOTATION` | Two or more units overlap in time for at least the configured duration threshold, without `[...]` brackets in the text (and not exempted as short or NVB/shortpause). | Overlap duration is recorded internally, no overlap group is assigned to tokens. |
| `OVERLAPS:MISSING_TIME` | A unit contains `[...]` overlap brackets, but has no matching time-based overlap with another speaker's unit. | `overlaps` uses `?` as the group identifier (`0-3(?)`). |
| `MISMATCHING_OVERLAPS` | Both `[...]` spans and time-based overlaps exist in the unit, but their counts still differ after dropping short or NVB/shortpause touches. | `overlaps` uses `?` as the group identifier. |
| `TOKEN_ERROR` (`type=error`) | After stripping notation markers, a token does not match any valid word, pause `(.)`, non-verbal `((...))`, anonymized `@...`, or unintelligible `xxx` pattern. | Kept as `type=error` in `tsv/` so it stays visible for correction. |

## Audio warnings {#audio}

`audio_check.py` compares the last `End=` timestamp of each transcript against the duration of the
recording (from the audio file when available, otherwise from `duration` in `conversations.tsv`).

| Rule | Meaning |
|---|---|
| `AUDIO_OVERRUN` | The last annotation ends after the recording ends (beyond the configured `max_overrun` tolerance, widened by `metadata_slack` when checking against table metadata). |
| `AUDIO_UNDERRUN` | The last annotation ends well before the end of the recording (beyond `max_underrun`), pointing to an incomplete transcription or a long silent tail. |

## Warnings (automatic normalizations) {#warnings}

Warnings are informational: each rule records how many times the pipeline automatically normalized
the text or reconciled minor timing touches during export.

| Rule | What the pipeline normalizes | Details |
|---|---|---|
| `SYMBOL_NOT_ALLOWED` | Removes characters outside the module's `allowed_symbols` whitelist. | `normalize.py` |
| `PAUSE_LABEL` | Rewrites legacy `((P))` pause markers to `(.)`. | `normalize.py` |
| `META_TAGS` | Replaces spaces inside `((...))` non-verbal behavior tags with `_` (`((ride forte))` → `((ride_forte))`). | `normalize.py` |
| `MULTIPLE_SPACES` | Collapses tabs, newlines, and repeated spaces into a single space. | `normalize.py` |
| `UNEVEN_SPACES` | Fixes spacing inside/around brackets (`[ ]`, `( )`, `< >`, `° °`), prosodic links (`=`), and punctuation (`. , : ?`). | `normalize.py` |
| `TRIM_PAUSES` | Removes leading or trailing short pauses `(.)` from a unit. | [automatic normalization](normalization.md#trim-pauses) |
| `TRIM_PROSODICLINKS` | Removes leading or trailing prosodic links `=` from a unit. | `normalize.py` |
| `OVERLAP_PROLONGATION` | When enabled by module config, moves `[` before a final prolonged letter (`word:*[:` → `wor[d:*:`). | `normalize.py` |
| `ACCENTS` | Fixes common Italian accent typos (`-ché`/`-né`, `pò` → `po'`, `perche'`/`pero'`/`puo'`, `cioé`/`cioe'`/`cioe` → `cioè`). | `normalize.py` |
| `WORD_CORRECTIONS` | Replaces known variant spellings of discourse markers and interjections (`mha` → `mah`, `va beh` → `vabbè`). | [automatic normalization](normalization.md#word-corrections) |
| `NUMBERS` | Converts standalone digit sequences to Italian words (`2` → `due`, `23` → `ventitré`). | [automatic normalization](normalization.md#numbers) |
| `SWITCHES` | Fixes marker ordering (punctuation `. , ?` after `[:-~]`, and moves NVB/`(.)` outside `(...)`, `<...>`, `°...°` while preserving `[...]`). | `normalize.py` |
| `EMPTY_SPANS` | Removes empty bracket pairs left behind by earlier rules (`[]`, `()`, `<>`, `><`, `°°`). | `normalize.py` |
| `EMPTY_UNIT` | Flags units with no remaining transcription content after cleanup so they are excluded. | `normalize.py` |
| `HASH_UNIT_SPACE` | When enabled by module config, separates `#_` from adjacent words or brackets so it tokenizes cleanly. | [language variation](../transcription/language-variation.md) |
| `MOVED_BOUNDARIES` | Slightly shifts adjacent unit timestamps to remove short unannotated overlaps below `duration_threshold`. | `data.py` |
| `MISMATCHING_OVERLAPS` | Reconciles extra time-based overlaps automatically when the excess events are short or NVB/shortpause touches. | `data.py` |
