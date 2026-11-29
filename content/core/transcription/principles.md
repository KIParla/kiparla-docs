---
title: "General principles"
order: 1
topic: principles
---

**Transcribe what is said**  
Write what the speaker actually produces, not a corrected version. If a speaker says *le violenza*, transcribe `le violenza`.

**Capitalisation**  
Capital letters mark [higher volume](volume.md) only. Do **not** capitalise proper nouns, personal names, or place names.

**Numbers**  
Always write numbers out in letters (`due`, not `2`), so that prolongations and overlaps can be transcribed on them. Arabic numerals are converted to Italian words automatically during processing (`NUMBERS` rule).

**Acronyms and initialisms**  
Spell them out as they are **said** — the Italian letter-names as separate words, digits as words: `elle due`, not `l due`, `l 2`, or `LD`.

**Never lengthen `h`**  
A prolonged vowel is marked on the **vowel**, never on a following `h`: write `e:::h`, not `eh:::` (see [Sound prolongation](prolongation.md)).

## Examples from the corpus {#examples}

{{ example Stra-ParlaTO STIA001 501 }}

{{ example KIPasti KPN010 450 }}

{{ example ParlaBO PBA004 155 }}

## How it is encoded in the TSV {#tsv}

- An elided form is a token of its own, marked `SpaceAfter=No`.
- Numbers written as digits are converted to words during processing, and `span` records the converted text.
