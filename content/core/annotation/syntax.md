---
title: "Syntax: KIParla Forest"
order: 4
---

**KIParla Forest** is the spoken-Italian treebank built on KIParla within the
[Universal Dependencies (UD)](https://universaldependencies.org/#language-u) framework and distributed in the
[CoNLL-U](../format/conllu.md) format in
[UD_Italian-KIParlaForest](https://github.com/UniversalDependencies/UD_Italian-KIParlaForest).

Data annotation proceeds through automatic parsing with UDPipe, manual syntactic revision in
[ArboratorGrew](https://arborator.grew.fr/#/projects/KIParla-Forest) (accessed via a GitHub account), and post-processing
for morphological features, transcription alignment, and spoken metadata.

> **Practical guide and pipeline.** An Italian practical guide for annotators working in ArboratorGrew is available in
> [Practical guides](../../guides/syntax.md); the CoNLL-U post-processing and UD release workflow lives in
> [Contribute](../../contribute/treebank-pipeline.md).

## Document and sentence segmentation {#segmentation}

- **Document-level metadata (`# newdoc`)**: each conversation file begins with `# newdoc`, `# document_id`, and the
  interactional parameters defined by the [UD spoken language guidelines](https://grew.fr/spoken-language-guidelines/workgroups/spoken-data/metadata.html)
  (`genre`, `degree_of_spontaneity`, `number_of_participants`, `context`, `setting`, `channels`, `symmetry`).
- **Sentence boundaries (`sent_id`)**: syntactic units derive from KIParla transcription units (TUs), formatted as
  `<CONVERSATION>_<TU>` (or `<TU1>_<TU2>` when multiple TUs form one syntactic unit). When a sentence boundary falls inside
  a TU, consecutive sub-units append letter suffixes (`a`, `b`, `c`, …).
- **Text tiers**: `# text` is rebuilt from surface token forms and `SpaceAfter=No` (multiword tokens contribute their
  surface form); `# text_conversationanalysis` preserves the enriched transcription from `.vert.tsv`, joining merged TUs
  with ` | `; `# speaker_id` identifies the speaker.

## Token representation and vertical alignment {#tokens}

Every token links back to its [vertical TSV](../format/tsv.md) row through the `KID` attribute in `MISC`:

- **Non-verbal behaviour and pauses**: non-verbal tokens (`((ride))`, `type="nonverbalbehavior"`) are omitted as syntactic
  tokens. Short pauses (`(.)`) are not tokens either, and are encoded on the preceding syntactic token via
  `PauseAfter=Yes` in `MISC`.
- **Prosodic and alignment features (`MISC`)**: tokens carry `Begin` and `End` timestamps (seconds) at unit edges,
  `Intonation` (`Rising`, `WeaklyRising`, `Falling`), `Prolonged=Yes`, `Volume` (`High`, `Low`), `PaceFast=Yes`,
  `PaceSlow=Yes`, `Truncated=Yes`, and `OverlappingGroup` (zero-based overlap group identifiers within the TU).
- **Unintelligible and interrupted tokens**: unintelligible sequences carry `Unintelligible=Yes`, surface `form = x`, and
  attach via a generic `dep` relation. Interrupted tokens (`Interrupted=Yes`, trailing `~`) receive `UPOS = X`,
  `lemma = form`, and no morphological features, while any original lexical annotation is preserved in `ExtUPOS` and
  `ExtLemma` (when differing from `form`).

## Morphology and variation {#morphology}

- **Lemmas and UPOS**: manually revised alongside [lemmatization conventions](lemmatization.md), with articles
  normalized to `il` and clitic pronouns taking their own form (`l'` → `lo`).
- **Morphological features (`FEATS`)**: assigned automatically from a lexicon combining Morph-it! and Italian UD
  treebanks (ISDT, ParlaMint, PoSTWITA), then narrowed using syntactic context. Tokens tagged `PUNCT`, `INTJ`, `X`, and
  interrupted words carry no features; `Foreign=Yes` is not used.
- **Language variation (`MISC`)**: code-switched and dialect tokens keep Italian-compatible morphosyntactic analysis and
  record `Lang=<ISO code>` (`Lang=dia` for dialect, with Italian gloss in `Italian=<lemma>` when available), `Variety`
  (`Unsure`, `Unassignable`), and `Nonce=Yes`.

## Spoken relations and cross-turn syntax {#relations}

Alongside standard Italian UD dependency relations, KIParla Forest uses spoken-language subtypes documented in the
Italian UD guidelines:

- [`conj:reform`](https://universaldependencies.org/it/dep/conj-reform.html): reformulation of an expression
- [`discourse:filler`](https://universaldependencies.org/it/dep/discourse-filler.html): filled pauses and words used as fillers
- [`discourse:tag`](https://universaldependencies.org/it/dep/discourse-tag.html): confirmation-seeking tags
- [`parataxis:insert`](https://universaldependencies.org/it/dep/parataxis-insert.html): inserted reporting or comment clauses (*dicono*, *sai*)
- [`parataxis:parenth`](https://universaldependencies.org/it/dep/parataxis-parenth.html): parenthetical clauses
- [`parataxis:restart`](https://universaldependencies.org/it/dep/parataxis-restart.html): restart after an abandoned construction

Dependencies spanning across speaker turns are encoded in `MISC` as `[sent_id]::[tok_id]` references:

- `Backchannel=<sent_id>::<tok_id>`: links a backchannel token (and its dependents) to the targeted token.
- `Coconstruct=<deprel>::<sent_id>::<tok_id>`: links a token attached across turn boundaries (co-constructions, answers
  to wh-questions) with the relation `<deprel>` to its head token.

## Useful links {#useful-links}

- [Guidelines for the annotation of spoken data (in progress)](https://grew.fr/spoken-language-guidelines/workgroups/spoken-data/)
- [Introduction to UD](https://universaldependencies.org/introduction.html)
- [List of UD dependency relations](https://universaldependencies.org/u/dep/index.html)
- [Grewmatch](https://universal.grew.fr/) ([tutorial corpus](https://universal.grew.fr/?corpus=UD_English-ParTUT@2.18)) to query UD treebanks

## Publications {#publications}

- Marie-Catherine de Marneffe, Christopher D. Manning, Joakim Nivre, Daniel Zeman. 2021. *Universal Dependencies*. Computational Linguistics 47(2): 255–308. doi: [10.1162/coli_a_00402](https://doi.org/10.1162/coli_a_00402)
- Ludovica Pannitto, Eleonora Zucchini, Silvia Ballarè, Cristina Bosco, Caterina Mauri, and Manuela Sanguinetti. 2025. [*Introducing KIParla Forest: seeds for a UD annotation of interactional syntax*](https://aclanthology.org/2025.depling-1.5/). In *Proceedings of the Eighth International Conference on Dependency Linguistics (Depling, SyntaxFest 2025)*, pp. 54–73.
- Ludovica Pannitto, Kaja Dobrovoljc Zor, Sylvain Kahane, Elena Battaglia, Bruno Guillaume, Caterina Mauri and Eleonora Zucchini. 2026. [*Coconstructions in Spoken Data: UD Annotation Guidelines and First Results*](https://aclanthology.org/2026.udw-1.4/). In *Proceedings of the Ninth Workshop on Universal Dependencies (UDW 2026)*, pp. 60–75.
