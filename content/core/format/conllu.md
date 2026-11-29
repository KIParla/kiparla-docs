---
title: CoNLL-U (KIParla Forest)
order: 9
---

[KIParla Forest](../annotation/syntax.md) is the Universal Dependencies treebank built on KIParla. It is
distributed in the [CoNLL-U format](https://universaldependencies.org/format.html) in
[UD_Italian-KIParlaForest](https://github.com/UniversalDependencies/UD_Italian-KIParlaForest).
It covers only part of the corpus: each [module page](../../modules/index.md) links to it when the
module contributes conversations.

Besides the ten standard columns:

* the comment `text_conversationanalysis` keeps the transcription with its notation, and `speaker_id` the speaker;
* in the `MISC` column, `KID` is the `token_id` of the [vertical file](tsv.md), and `Begin` and `End` are times in seconds.

Sentences of the treebank do not necessarily coincide with transcription units. The treebank follows
its own release schedule, so it may be based on an earlier version of a module.

{{ example KIP BOA3017 1153 }}
