---
title: "Treebank pipeline (KIParla Forest)"
order: 7
---

This guide documents the post-processing and release pipeline for
[UD_Italian-KIParlaForest](https://github.com/UniversalDependencies/UD_Italian-KIParlaForest), located in
`UD_Italian-KIParlaForest/morphology-pipeline/` (git-ignored inside the UD repository).

## Prerequisites {#prerequisites}

Run from `UD_Italian-KIParlaForest/morphology-pipeline/` with `grew` available on `PATH`:

```bash
python3 code/pipeline.py [file.conllu ...] [--out-dir output] [--tsv-dir DIR] [--lexicon FILE] [--keep]
```

- Without positional arguments, every `*.conllu` in `../not-to-release/` is processed and written to `output/<name>.conllu`
  (`--keep` retains intermediate per-step files).
- Vertical source files `<name>.vert.tsv` are discovered under `<KIParla>/moduli/*/tsv/` (skipping backup directories
  prefixed with `_`), or via `--tsv-dir`.
- The morphological lexicon (`it_ud_lexicon.or.tsv`, built from Morph-it! and UD Italian ISDT / ParlaMint / PoSTWITA) is
  located via `--lexicon`, `$MORPH_LEXICON`, `<KIParla>/morphology-data/data/`, or `<KIParla>/morphology-lexicon/data/`.

## Pipeline steps (`code/pipeline.py`) {#steps}

| Step | Script / Rule | Action |
|---|---|---|
| `-2` | `code/remove_nonverbal.py` | Removes non-verbal behaviour tokens (`Type=nonverbalbehavior`), renumbers sentence IDs/heads, and updates cross-sentence references (`sent_id::tok_id`). |
| `-1` | `code/fill_kids.py` | Fills missing `KID` values in `MISC` for multiword ranges and unambiguous ordinary tokens against `.vert.tsv`. |
| `0` | `grew/fix_lemmas.grs`, `grew/lemmas.lp` | Normalizes articles (`il`), clitic pronouns (own form; `l'` → `lo`), determiner `tutto`, and `san`/`sant'`/`santa` → `santo`. |
| `0b` | `grew/cop_aux.grs` | Ensures `cop` dependents (other than interrupted tokens) receive `UPOS = AUX`. |
| `1` | `grew/strip_feats.grs` | Strips lexical/inflectional `FEATS` and `Foreign`, preserving `Abbr`, `Typo`, and `ExtPos`. |
| `2` | `grew/interrupted.grs` | Converts `Interrupted=Yes` tokens to `UPOS = X`, `lemma = form`, storing prior values in `ExtUPOS` and `ExtLemma`. |
| `3` | `grew/apply_lexicon.grs`, `code/make_grew_lexicon.py` | Matches `FORM` + `LEMMA` + `UPOS` against `it_ud_lexicon.or.tsv` (skipping `PUNCT`, `INTJ`, `X`, and `Interrupted=Yes`), merging ambiguous analyses with `<OR>`. |
| `4` | `grew/resolve_or.grs`, `grew/resolve/*.lp` | Resolves `<OR>` feature ambiguities using mined syntactic rules (`make_resolve_or.py`) and gold Italian UD priors. |
| `5` | `code/build_conversation_analysis.py` | Rebuilds `# text` (from forms + `SpaceAfter=No`) and `# text_conversationanalysis` (from `KID` and `.vert.tsv` `span`, joining merged TUs with ` | `). |
| `6` | `code/convert_refs.py` | Resolves `Backchannel=<KID>` and `Coconstruct=<deprel>::<KID>` into `<sent_id>::<tok_id>`. |
| `7` | `code/update_variation.py` | Syncs TSV `code_variation` into `MISC` (`Language=` → `Lang=`, keeping `Variety=Unsure`/`Unassignable` and `Nonce=Yes`; manual `Lang=dia` preserved). |
| `8` | `code/add_doc_header.py` | Prepends `# newdoc`, `# document_id`, and spoken-data document metadata from `../not-to-release/metadata.json`. |

After processing all files, `code/report_missing_features.py` writes `output/missing_features.tsv` listing content tokens
(`NOUN`, `VERB`, `AUX`, `ADJ`, `DET`, `PRON`, `NUM`) still lacking features.

## Building UD release splits {#splits}

Conversations are developed individually under `UD_Italian-KIParlaForest/not-to-release/` and never split across partitions.
The train/dev/test files at the repository root follow UD size rules for 20K–110K-word treebanks (at least 10K test words,
~10% of the remainder in dev, the rest in train) and are concatenated by conversation file into:

- `it_kiparlaforest-ud-train.conllu`
- `it_kiparlaforest-ud-dev.conllu`
- `it_kiparlaforest-ud-test.conllu`
