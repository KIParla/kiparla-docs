---
title: Metadata
order: 0
---

Every module describes its conversations and participants in two tab-separated
files, `metadata/conversations.tsv` and `metadata/participants.tsv`.

* [Conversations](conversations.md)
* [Participants](participants.md)
* [Occupation labels](occupation.md)
* [Regions](regions.md)
* [English and Italian terms](translations.md)
* [Metadata files and schema (CSVW)](files.md)

The schema has three kinds of fields: the **core** fields, present in every module with
the same names and values; the **derived** fields, computed from the data and therefore
not collected by hand; the **module-specific** fields, which depend on the sampling design.

## Missing values {#missing-values}

Missing values are recorded as `N/A` (not available), in all fields.

## Qualified values {#qualified-values}

A value can be made more precise with a specification after a colon, as in
`estero:colombia` or `free-conversation:meal`. The part before the colon is the
standard value. [KIParla-collection](../../collection.md) removes the subtype of `type`.

## Metadata in KIParla-collection {#collection}

[KIParla-collection](../../collection.md) contains only the core metadata, with core values,
and the derived fields. Module-specific fields, such as `collection-point`, `birth-region`,
`school-region`, `languages` or `L1`, are not included, and the subtype of `type` is removed
(`free-conversation:meal` becomes `free-conversation`). To use this information, refer to the modules.

> **Note.** Collection releases built before this rule also include `collection-point` and a
> `birth-region` column which, for KIP and ParlaBZ, contains the region of *schooling*.

## Released data against the schema {#checks}

This table is computed from the latest release of each module.

{{ all_checks }}
