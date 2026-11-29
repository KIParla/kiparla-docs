---
title: Linear files
order: 4
---

Two plain-text versions of each conversation, with **one transcription unit per line** and two
tab-separated columns: speaker code and text. There is no header line. Units are sorted by
start time. The files have no unit ids and no times: use the [vertical](tsv.md) or
[ELAN](eaf.md) files when you need them.

> **Known issue.** In the current releases, both files leave out
> [pseudonymised items](../transcription/units.md#pseudonymised) and
> [`warning` tokens](../transcription/units.md#irregular), together with
> any notation written on them: the script that writes the files does not handle these types. The
> [vertical](tsv.md) and [ELAN](eaf.md) files keep them.

## Linear enriched {#enriched}

`linear-enriched/<code>.txt` has the text of each unit with the
[transcription notation](../transcription/symbols.md).

{{ example Stra-ParlaTO STIA022 939 }}

## Linear orthographic {#orthographic}

`linear-orthographic/<code>.txt` keeps the words in their orthographic form: prosodic notation,
overlap and uncertainty brackets, pauses and non-verbal behaviour are removed. Variation markers
such as `#_` are kept in the module repositories. A unit with no words has no line, so the two
files can have a different number of lines: do not pair them by line number.
