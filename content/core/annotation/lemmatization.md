---
title: "Lemmatization and PoS tagging"
order: 3
---

Morphosyntactic annotation in KIParla adds **lemmas** (`lemma`) and **part-of-speech tags** (`upos`) on top of the
tokenized vertical representation (`.vert.tsv`). Annotation is carried out by automatic parsing followed by manual
revision, and feeds into the [KIParla Forest](syntax.md) treebank (see
[Pannitto et al., 2025](https://aclanthology.org/2025.depling-1.5/)).

> **Practical guide for annotators.** Step-by-step instructions for reviewing working spreadsheets (`wip/`), using
> GREW, and resolving recurring edge cases are available (in Italian) in the
> [Practical guides](../../guides/lemmatization.md) and [FAQ](../../guides/lemmatization-faq.md).

## Framework and tagset {#framework}

Annotation follows the **Universal Dependencies (UD)** standard:

- **`upos`**: one of the 17 universal POS tags (`ADJ`, `ADP`, `ADV`, `AUX`, `CCONJ`, `DET`, `INTJ`, `NOUN`, `NUM`,
  `PART`, `PRON`, `PROPN`, `PUNCT`, `SCONJ`, `SYM`, `VERB`, `X`).
- **`lemma`**: the standard Italian citation form (as in [Il Nuovo De Mauro](https://dizionario.internazionale.it/) and
  [Treccani](https://www.treccani.it/vocabolario/)). Morphological `feats` and syntactic dependencies are annotated
  later in the treebank rather than in the initial lemmatization pass.

## Segmentation and multiword tokens {#segmentation}

Lemmatization keeps the [surface token segmentation](../transcription/units.md#tokens), with one structural addition:

- **Fused surface tokens**: articulated prepositions (`sulla`, except partitive `del`) and verbs or adverbs with
  enclitics (`averlo`, `farti`, `dammi`, `eccola`, `farcela`) are split into syntactic sub-tokens on consecutive rows
  with lettered IDs (`5-7a`, `5-7b`, `type="syntactic"`).
- **Parent vs. sub-token rows**: the parent surface row keeps the transcribed `span` and `form` and joins component
  lemmas and tags with `+` (`su+il`, `ADP+DET`; `avere+lo`, `AUX+PRON`). Sub-token rows set `speaker`, `tu_id`, and
  `span` to `_` and keep the surface segment in `form` (`aver`, `lo`; `far`, `ce`, `la`).
- **Spelled-out acronyms**: sequences representing spelled-out initialisms (`cienneerre`, `elledue`, `cigielle`) stay a
  single token, take the standard capitalized acronym as `lemma` (`CNR`, `L2`, `CGIL`), and record `NormForm=<form>` in
  `meta_label` (`NormForm=cnr`, `NormForm=L2`) for treebank export. Single spelled-out letter names (`elle`, `bi`, `ics`)
  are `NOUN` with the lowercase letter name as `lemma`.

## Lemmatization principles {#lemmatization}

- **Canonical citation form**: `VERB` and `AUX` take the infinitive; `ADJ` and regular variable nouns take the masculine
  singular (`essere`, `alto`, `amico`). Superlatives normalize back to the positive base (`altissima` → `alto`,
  `benissimo` → `bene`, `tantissimo` → `tanto`).
- **Feminine occupational nouns**: feminine profession and role nouns keep the feminine singular as citation form
  (`professoressa` → `professoressa`, `attrici` → `attrice`, `studentesse` → `studentessa`, `sindaca` → `sindaca`).
- **Evaluative derivatives**: diminutives and similar lexicalized derivatives retain their derived base (`disegnino`,
  `casetta`, `sorellina`; adjectives in masc. sg., `piccolina` → `piccolino`).
- **Proper nouns (`PROPN`)**: proper names, surnames, and every token in titles of works (*Sister Act*) carry an initial
  capital in `lemma` (`Rossi`, `Anna`). Exclamatory uses of *madonna* and *dio* (`mado'`, `oddio`, `per l'amor di dio`)
  are consistently `PROPN` (`Madonna`, `Dio`), contrasting with common `NOUN` uses (*un dio greco* → `dio`).
- **Pronouns and clitics**: tonic third-person pronouns keep their spoken form (`lui`, `lei`, `loro`, not `egli`/`essi`);
  clitics keep their inflected form (`lo`, `la`, `li`, `le`, `gli`, `ne`), except pre-clitic `-e` allomorphs (`me lo` →
  `mi+lo`, `glielo` → `gli+lo`, `farcela` → `fare+ci+la`) and elided clitics (`m'`, `t'`, `c'`, `n'` → `mi`, `ti`, `ci`, `ne`).
- **Spoken conventions**: `ok` and `okay` share the lemma `ok` (`INTJ`); `sì` and `no` are `ADV`. Typos in transcribed
  forms are not invented into nonexistent lemmas (`chimato` → `chiamare`).

## PoS tagging principles {#pos}

PoS assignment prioritizes **morphological/etymological class** (following De Mauro) over pragmatic or discourse
function:

- **Verbal discourse markers**: forms that remain recognizably inflected verbs keep `VERB` even in pragmatic uses
  (`dai`, 2sg imperative of `dare`; `basta`, 3sg present of `bastare`). Causative `fare` and `bisognare` are always
  `VERB`, never `AUX`.
- **Fixed connective assignments**: core spoken connectives have fixed PoS tags so similar contexts are annotated
  uniformly: `CCONJ` (`cioè`, `eppure`, `ma`, `o`, `oppure`, `ovvero`, `né`), `ADV` (`quindi`, `però`, `comunque`, `dunque`,
  `perciò`, `anzi`, `poi`, `allora`, `infatti`, `invece`, `insomma` — with `comunque` introducing a subordinate clause as
  `SCONJ`), and `SCONJ` (`mentre`, `perché`, `siccome`, `finché`).
- **Possessives and participles**: possessives (`mio`, `tuo`, `suo`, `nostro`, `vostro`, `loro`) are `ADJ` both
  prenominally and postnominally (*la mia casa*, *casa mia*) and `PRON` when pronominal (*il mio*). Participles remain
  `VERB` in compound tenses (*ha mangiato*) and become `ADJ` in predicative/attributive adjectival uses (*è stanco*).

## Special, unintelligible, and non-Italian tokens {#special}

- **Unintelligible speech (`xxx`)**: annotated with `lemma = x` and `upos = X` (never parsed as Roman numerals).
- **Interrupted tokens (`~`)**: the full lemma and PoS are restored **only** when the same lexeme appears explicitly in
  the immediate context (e.g. speaker self-repetition); if the speaker changes word or intention, no semantic guess is
  made and the token receives `lemma = x`, `upos = X`.
- **Code-switching (non-Italian languages)**: words in another language are lemmatized according to that language and
  marked in `code_variation` with a three-letter ISO 639-3 code (`Language=eng`, `Language=spa`, `Language=fra`, etc.).
- **Dialectal forms**: dialect tokens have no standard dictionary lemma (`lemma = _`), take their contextual `upos`, and
  carry `Dialect=Yes` in `code_variation` alongside `ItalianLemma=<lemma>` when an Italian equivalent is identifiable
  (joined with `+` on multiword dialectal tokens). Italian forms inside a dialect stretch are lemmatized normally.

## Transcription corrections and pipeline {#pipeline}

When audio verification during lemmatization uncovers typos or wrong token boundaries in the source transcript, edits to
`span` and `form` are not applied manually to module repositories: maintainers generate unified diff patches and
integrate `lemma`, `upos`, and `syntactic` rows through the workflow documented in
[Correzioni alla trascrizione](../../contribute/lemmatization-patching.md) and
[Pipeline: dal CSV lemmatizzato al modulo](../../contribute/lemmatization-pipeline.md).
