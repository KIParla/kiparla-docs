---
title: "What is kept in the aggregated resources"
order: 10
---

The transcription is distributed in several forms, which do not all carry the same information:

- the **module repositories**, which are the reference and keep everything;

- [**KIParla-collection**](https://github.com/KIParla/KIParla-collection), which puts the files of all modules together;

- the **module corpora** in the [search interface](https://kiparla.it/search/) (NoSketch Engine);

- the **aggregated `KIParla` corpus** in the same interface, built from KIParla-collection.

KIParla-collection and the aggregated `KIParla` corpus follow the same rule: they only offer the annotation that **every** module offers. Since not all modules mark language variation or have translations, both are removed.

## KIParla-collection {#_kiparla_collection}

When the collection is built, `collection_filter.py` changes the files copied from the module releases:

| Files | Differences from the modules |
|----|----|
| `tsv/` | `code_variation` is always `_` (the column is kept, so that the files have the same format), and the markers are removed from `span` and `form`. |
| `linear-enriched/`, `linear-orthographic/` | Generated from the filtered `tsv/` files: they contain no language markers. |
| `eaf/` | The translation tiers (`ft@<speaker>`) are removed, and the markers are removed from the transcription. |
| `translations/` | Not included. |
| `metadata/` | Reduced to the core and derived fields: see [Metadata in KIParla-collection](../metadata/index.md#collection). |

All the other annotation described on this page is kept. When the same conversation code belongs to two modules, the collection holds a single file for it.

> **Note.**
>
> Collection releases built before this rule still contain language markers, translation tiers and the `code_variation` values.

## Search corpora {#_search_corpora}

The aggregated `KIParla` corpus only offers the annotation that **every** module corpus offers (rule applied by `tsv2vert.py --common-attrs-of` and `registry_attrs.py`). The module corpora keep what their module offers.

| Information | Module corpora | Aggregated `KIParla` corpus |
|----|----|----|
| `#`, `#*`, `$` on words | Kept: written before the word (`#word`, `#*word`, `$word`), where the module marks them | **Removed**, also from the written word |
| Type of variation and nonce (attributes `variety`, `nonce`) | Kept, where the module marks them. Words of a `#` unit are only identified by `variety` | **Removed** |
| Unit contains another code (`contains_code_variation`) | Kept, in the modules that mark variation | **Removed** |
| Translation of a unit (`translation`) | Stra modules only | **Removed** |
| `Language` code | Not included | Not included |
| Short pauses and non-verbal behaviour | Kept as `<pause/>` and `<nvb/>` between words; consecutive ones of the same kind are merged | Same |
| Interrupted words (`~`), unintelligible speech (`xxx`) | Kept in the word form | Same |
| Intonation, prolongations, linking, volume, pace, overlaps, uncertain and reduced forms | Not indexed at present: words appear in their orthographic form | Not indexed at present |

Information that the search corpora do not index is not lost: it is in the `tsv/` files of the modules and of KIParla-collection.

To study any information marked as removed or not included, use the module corpora where available, or the files of the module repositories.

> **Note.**
>
> In the current corpora a small number of words, mostly coming from irregularly formed transcriptions, still contain notation symbols.
