---
title: "Automatic normalization"
order: 11
---

When the data are processed, a script checks and normalizes the text of every transcription unit:
[`normalize.py`](https://github.com/KIParla/tools/blob/main/normalize.py), in the
[KIParla tools](https://github.com/KIParla/tools). It applies a sequence of rules, each of which can
be switched on or off for a module in the pipeline
[configuration](https://github.com/KIParla/tools/blob/main/configs/defaults.yml).

This page describes the rules that the guidelines refer to. For the full reference of all
processing **warnings and errors** (including overlap checks, audio checks, and structural bracket
errors), see [processing warnings and errors](validation.md). The *code* links below point to a fixed
version of the script.

## `NUMBERS` {#numbers}

Numbers written as digits become Italian words: `2` → `due`, `23` → `ventitré`. The rule applies to
sequences of digits that stand on their own, not to digits attached to letters.
[Code](https://github.com/KIParla/tools/blob/5ddf0a9c32d747dbb6609c227358a0f0c21c3ff8/normalize.py#L350) ·
guideline: [numbers](../transcription/principles.md#numbers).

## `TRIM_PAUSES` {#trim-pauses}

A short pause `(.)` at the beginning or at the end of a unit is removed.
[Code](https://github.com/KIParla/tools/blob/5ddf0a9c32d747dbb6609c227358a0f0c21c3ff8/normalize.py#L182) ·
guideline: [pauses](../transcription/pauses.md).

## `WORD_CORRECTIONS` {#word-corrections}

Known variant spellings of interjections, discourse markers, and apheretic forms are replaced with the
canonical spelling:

- interjections and discourse markers (e.g. `mha` → `mah`, `va beh` → `vabbè`);
- apheretic demonstrative forms without leading apostrophe: `'sto`, `'sta`, `'sti`, `'ste`, `'stu` →
  `sto`, `sta`, `sti`, `ste`, `stu`, and elided `'st'anno` → `st'anno` (`replace_sto`);
- apheretic variants of *dove*: `'ndo`, `ndò`, `ndo'`, `n'do'`, `n' do'` → `ndo` (`replace_ndo`).

[Code](https://github.com/KIParla/tools/blob/main/normalize.py) ·
guideline: [interjections](../transcription/interjections.md).
