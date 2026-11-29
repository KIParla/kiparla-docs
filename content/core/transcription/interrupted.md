---
title: "Interrupted tokens"
order: 9
topic: interrupted
---

A trailing `~` marks a token that is cut off (`vole~`), typically a false start or self-repair. The `~` attaches directly to the truncated token with no space.

## Examples from the corpus {#examples}

{{ example KIPasti KPS005 448 }}

{{ example Stra-ParlaBO SBIA014 2194 }}

{{ example ParlaTO PTD010 1214 }}

## How it is encoded in the TSV {#tsv}

- The `~` remains in `form`, and the token is marked `Interrupted=Yes`.
