---
title: "Phonetically reduced forms"
order: 12
topic: reductions
---

Round brackets **inside a word** mark sounds that belong to the canonical form of the word but were not pronounced: a phonetic reduction, not transcriber uncertainty. The letters outside the brackets are what was heard; the letters inside are the reduced-away part. For example, `c(io)è` is *cioè* pronounced "cè".

In the derived data, the form is resolved to its canonical spelling and the token is marked `Reduced=Yes`. This happens only when both conditions are met:

1.  there is a letter immediately before `(` and one immediately after `)` (note that word-initial or word-final reductions can also occur phonetically, such as `(i)nsomma` pronounced *nsomma*; however, the current processing rule requires letters on both sides so that word-boundary brackets are not confused with uncertain speech);

2.  the reconstructed word is on the *reduction whitelist*.

Any other bracketed span is treated as an ordinary [uncertain span](uncertain.md). This includes brackets at the beginning or at the end of a word.

## Reduction whitelist {#_reduction_whitelist}

| Canonical form | Written, for example |
|----|----|
| *cioè* (also spelled *cioé*) | `c(io)è`, `ci(o)è` |
| *buono*, *buona*, *buoni*, *buone* | `b(u)ono`, `b(u)ona`, `b(u)oni`, `b(u)one` |
| *può*, *puoi* | `p(u)ò`, `p(u)oi` |
| *vuole*, *vuoi*, *vuol* | `v(u)ole`, `v(u)oi`, `v(u)ol` |
| *scuola* | `sc(u)ola` |
| *perché* | `p(er)ché`, `p(e)rché`, `pe(r)ché` |
| *fuori* | `f(u)ori` |

The list is defined by `reduction_words` in the [pipeline configuration](https://github.com/KIParla/tools/blob/main/configs/defaults.yml). It is module-configurable: a module that reduces forms the shared list does not cover records them on its own *Transcription conventions* page and adds them to its config. The same mechanism covers a reduction that spans a word boundary, when the whole sequence of words is listed.

## Examples from the corpus {#examples}

{{ example KIP BOA3017 1153 }}

{{ example ParlaTO PTD015 1396 }}

{{ example Stra-ParlaBO SBIB007 535 }}

{{ tsv_link reductions }}
