---
title: "Overlapping speech"
order: 10
topic: overlap
---

`[` and `]` enclose the stretch of a token or tokens that overlaps with another speaker. The overlapping speakers' bracketed spans are aligned in the transcription so that the start of each `[` marks the same point in time.

Square brackets are used when **two speakers speak at the same time**: this is the important case, and it is always marked.

Square brackets are **not** used when:

- one speaker is talking and another only laughs (or produces other non-verbal behaviour);

- speech runs over background music.

Brackets may fall inside a token (`s[cherzavo]`) and may even split a [prolongation](prolongation.md) (`[e:]::h`). They never split a non-verbal behaviour or a short pause: `((ri[de))]` is not valid — an `((...))` span or a `(.)` is either wholly inside or wholly outside an overlap.

## Examples from the corpus {#examples}

{{ example KIPasti KPS017 125-126 }}

{{ example Stra-ParlaTO STCA004 465-466 }}

{{ example KIP BOA3021 649-650 }}

{{ tsv_link overlap }}

## How overlaps are resolved {#resolution}

In the vertical TSV files, each overlapping stretch carries an `overlap_id` (for instance `0-2(182)`) that links simultaneous stretches across speakers. The pipeline builds this identifier by combining the time alignment of the transcription units with the `[...]` markers written in the text:

1. **Time-based overlap graph.** Each included transcription unit (TU) is a node, and an undirected edge connects any two TUs whose `[start, end]` intervals overlap (`tu1.end > tu2.start` and `tu2.end > tu1.start`), storing the intersection interval `[max(start), min(end)]` and its duration. (When a module sets `overlaps.stretch_threshold > 0`, a TU carrying `[...]` with no actual time overlap and a single neighbour within that threshold has both boundaries nudged symmetrically to create a minimal overlap.)
2. **Pruning short unannotated overlaps.** Manually ignored pairs are removed, and any edge shorter than `overlaps.duration_threshold` (`0.1` seconds by default) where neither TU contains `[...]` is removed by shifting the two TU boundaries symmetrically (`MOVED_BOUNDARIES`).
3. **Overlap events (cliques).** Maximal cliques of size 2 or more in the pruned graph define the time-based overlap events. Each clique receives an `overlap_id` and the shared intersection interval `[max(starts), min(ends)]`.
4. **Matching `[...]` spans to cliques.** Within each TU, the `[...]` spans are ordered alongside its time-based overlap events (sorted by overlap start time):
   - When the counts match, spans pair one-to-one with the cliques and receive their `overlap_id`.
   - When there are more time-based events than `[...]` spans, removable events — those shorter than `duration_threshold`, or involving non-verbal/short-pause-only TUs when `overlaps.nvb_participates_in_overlaps` is `false` (true only in `ParlaBZ`) — are dropped shortest-first until the counts match.
   - If the counts still disagree, or a `[...]` span has no time-based partner, `MISMATCHING_OVERLAPS` or `OVERLAPS:MISSING_TIME` is flagged and the unmatched `overlaps` entries receive `?`.

## Overlaps splitting a prolongation {#prolongation}

Because `[` and `]` mark the exact point in time where a second speaker enters or leaves, an overlap bracket can fall in the middle of a [sound prolongation](prolongation.md), such as `s[o:]:la` or `[e:]::h`:

- `prolongations` counts **all** colons attached to the prolonged letter regardless of `[` or `]` (`s[o:]:la` has two colons after `o`, so `prolongations` is `1x2`).
- `overlaps` records the character range in `form` covered between `[` and `]`: colons inside `[...]` are not characters of `form` and do not shift `overlaps` indices (`s[o:]:la`, with `form` = `sola`, has `overlaps` = `1-2(250)`, covering character `1`, `o`).
- `span` keeps the exact interleaving of `[`, `]`, and `:` so the original transcription can be reconstructed without loss.

{{ example KIP BOA3001 766-767 }}
