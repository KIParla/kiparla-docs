---
title: "TEI P5 XML (work in progress)"
order: 11
---

> **Work in progress.** TEI export is under active development in [KIParla/tools](https://github.com/KIParla/tools) and
> is not yet distributed as part of module releases.

The script `tools/tsv2tei.py` (`cli.py vert2tei` / `vert2tei()`) converts a `.vert.tsv` file (optionally paired with
module metadata) into a **TEI P5 XML** document following SpeechTEI / ISO 24624 conventions:

* **`<teiHeader>`**: conversation metadata and participant list derived from `conversations.tsv` and `participants.tsv`.
* **Timeline and turns**: a `<timeline unit="s">` of `<when>` anchors (`PT<ts>S`), `<annotationBlock>` blocks per
  transcription unit, and tokenized words/pauses/NVBs.
* **Standoff layers**: TSV token annotations exported as `<spanGrp>` layers anchored to token `xml:id`s (`#w<token_id>`),
  and overlap groups represented via `<linkGrp type="overlaps">`.
