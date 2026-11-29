---
title: "General principles"
order: 1
topic: principles
---

## Fidelity to speech {#as-said}

The transcription represents what the speaker actually pronounced, not a corrected version of it.
Words appear in their standard Italian spelling, as recorded in the major dictionaries of Italian, such
as [Il Nuovo De Mauro](https://dizionario.internazionale.it/) and the
[Vocabolario Treccani](https://www.treccani.it/vocabolario/): the transcription records which forms
the speaker uses, not how each sound is realised. The principles below follow from this one.

### Phonetic variation {#phonetic-variation}

Phonetic variation is **not** represented in the transcription. The one exception is
[phonetically reduced forms](reductions.md), where round brackets mark the sounds that were not
pronounced, as in `c(io)è`. The page on reduced forms explains when a bracket is read as a reduction.

### Morphological variation {#morphological-variation}

Morphological variation **is** preserved: the transcription reports the form that the speaker
produces, also where it differs from the standard one. For instance, a speaker's *le violenza* is
transcribed as `le violenza`.

### Numbers {#numbers}

Numbers are written out in letters (`due`, not `2`), so that prolongations and overlaps can be
marked on them. This is also enforced automatically: when the data are processed, numbers written as
digits are converted into Italian words by the normalization script (rule
[`NUMBERS`](../format/normalization.md#numbers)).

### Acronyms and initialisms {#acronyms}

Acronyms and initialisms are spelled out as they are **pronounced**, with the Italian letter names
as separate words and digits as words: `elle due`, not `l due` or `l 2`.

## Pseudonymisation {#pseudonymisation}

The data are pseudonymised, to protect the people who take part in the conversations and the people
they talk about. This is the one case in which the transcription deliberately departs from what was
said: an item that could identify a person is replaced. The replacement is marked with an initial `@`, so
that it can be recognised. It is either a label naming the kind of item, such as `@nomeluogo`, or a
name that stands in for the original one, such as `@ivan`.

Participants are identified only by a code, in the transcriptions and in the
[metadata](../metadata/participants.md). The audio is distributed in pseudonymised form too, under
restricted access. A replaced item remains a token of the speaker:
see [pseudonymised items](units.md#pseudonymised).

> **Work in progress.** The `@` mark is still being added in some modules. In their current releases
> a replaced item may not carry it.

## Capitalisation {#capitalisation}

All transcription is lowercased. Capital letters only mark [higher volume](volume.md). Proper nouns, including personal names and place names, are **not** capitalised.

## Transcription of non-verbal elements {#nonverbal}

Non-verbal elements are not words: they are described, in Italian, between double round brackets, as
in `((ride))`. They include non-verbal behaviour of the participants, such as laughter, sighs, coughs
and gestures relevant to the interaction. Background noise is transcribed only when it is relevant to
the interaction, and routine ambient noise is left out. The page on
[non-verbal behaviour, noise and music](non-verbal.md) gives the complete rules.

## Examples from the corpus {#examples}

{{ example Stra-ParlaTO STIA001 501 }}

{{ example KIPasti KPN010 450 }}

{{ example ParlaBO PBA004 155 }}
