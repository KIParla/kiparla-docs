---
title: Metadata files and schema (CSVW)
order: 6
---

Two tab-separated files with a header line live in `metadata/`:

* `conversations.tsv`: one row per conversation; `code` matches the file names in `eaf/`, `tsv/` and the linear folders;
* `participants.tsv`: one row per participant; `code` matches the `speaker` column of the vertical files.

Fields and values are described in [Metadata](index.md) ([Conversations](conversations.md) and
[Participants](participants.md)). Lists, such as `participants` or `languages`, are separated by `;`. Placeholders of
unidentified speakers (`??`, `???`) have a row too.

## Table schema (CSVW) {#csvw}

`csv-metadata.json`, at the root of each module repository, is a machine-readable [CSV on the Web (CSVW)](https://www.w3.org/ns/csvw)
JSON-LD descriptor (`"@context": "http://www.w3.org/ns/csvw"`) covering all tabular data in the repository:

* **Shared dialect**: tab-delimited (`"\t"`), UTF-8 encoded, with a single header row (`"header": true`).
* **`metadata/conversations.tsv`**: declares `primaryKey: "code"`, column datatypes (`integer` for `participants-number`,
  `gYear` for `year`, `HH:mm:ss` time for `duration`, `yes|no` boolean for `unknown-participant`), list separators
  (`;` for `participants` and `languages`), and a foreign key from `participants` to `metadata/participants.tsv`.
* **`metadata/participants.tsv`**: declares missing-value representation (`null: "N/A"`), controlled vocabularies, and
  links back to conversation codes.
* **`tsv/<code>.vert.tsv`** (see [Vertical (TSV) files](../format/tsv.md#csvw)): lists every `.vert.tsv` file with its
  column schema (`primaryKey: "token_id"`, `null: "_"`, datatypes, required flags, column descriptions, and a foreign
  key from `speaker` to `metadata/participants.tsv` declaring `environment` and `??`, `???`, … placeholders as `null`).

`csv-metadata.json` is generated automatically by `tools/csvw/generate_csvw.py` from the schema definitions in
`tools/csvw/` (`conversations-schema.json`, `participants-schema.json`, `vert-schema.json`) and checked on every push
by the repository validation workflow. Do not edit it by hand.
