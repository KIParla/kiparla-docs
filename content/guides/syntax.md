---
title: "Sintassi (KIParla Forest): guida pratica"
order: 3
lang: it
---

> **Riferimenti collegati.** Per i principi generali dell’annotazione sintattica in KIParla Forest vedi
> [Syntax: KIParla Forest](../core/annotation/syntax.md) e la guida alla
> [lemmatizzazione e PoS tagging](lemmatization.md). Il flusso di post-processing morfologico e rilascio CoNLL-U è in
> [Contribute](../contribute/treebank-pipeline.md).

Questa guida raccoglie i riferimenti operativi per chi lavora alla revisione sintattica delle conversazioni di KIParla
Forest secondo lo schema [Universal Dependencies (UD)](https://universaldependencies.org/#language-u).

## 1. Strumenti di lavoro {#strumenti}

1. **Parsing automatico e revisione su ArboratorGrew**: le conversazioni pre-analizzate con UDPipe vengono riviste
   manualmente su [ArboratorGrew](https://arborator.grew.fr/#/projects/KIParla-Forest) (accesso con account GitHub).
2. **Verifica su altri treebank con Grewmatch**: per confrontare costruzioni simili nell’italiano parlato o in altri
   treebank UD puoi interrogare [Grewmatch](https://universal.grew.fr/) (vedi anche il
   [tutorial](https://universal.grew.fr/?corpus=UD_English-ParTUT@2.18) e le
   [linee guida per il parlato](https://grew.fr/spoken-language-guidelines/workgroups/spoken-data/)).

## 2. Segmentazione in unità sintattiche (`sent_id`) {#segmentazione}

- Le frasi partono dalle unità di trascrizione (TU) del corpus (`<CONVERSATION>_<TU>`).
- Se una stessa TU contiene più unità sintattiche indipendenti, la frase può essere divisa usando i suffissi alfabetici
  `a`, `b`, `c`, … (`BOA3017_12a`, `BOA3017_12b`).
- Se più TU consecutive formano un’unica costruzione sintattica, vengono unite in una sola frase (`<CONVERSATION>_<TU1>_<TU2>`).
- Le note trascrizionali originali restano visibili in `# text_conversationanalysis` (con `|` a separare TU unite) e ogni
  token conserva il proprio collegamento `KID` al file verticale `.vert.tsv`.

## 3. Relazioni specifiche del parlato italiano {#relazioni}

Oltre alle normali [relazioni UD](https://universaldependencies.org/u/dep/index.html) per l’italiano, controlla con attenzione i
sottotipi dedicati al parlato:

| Relazione | Quando usarla | Riferimento |
|---|---|---|
| `conj:reform` | Riformulazione o autocorrezione di un’espressione precedente | [UD it/conj:reform](https://universaldependencies.org/it/dep/conj-reform.html) |
| `discourse:filler` | Pause piene e segnali discorsivi usati come riempitivi | [UD it/discourse:filler](https://universaldependencies.org/it/dep/discourse-filler.html) |
| `discourse:tag` | Elementi in coda che chiedono conferma all’interlocutore (*no?*, *vero?*) | [UD it/discourse:tag](https://universaldependencies.org/it/dep/discourse-tag.html) |
| `parataxis:insert` | Incisi riportativi o di commento (*dicono*, *sai*) | [UD it/parataxis-insert](https://universaldependencies.org/it/dep/parataxis-insert.html) |
| `parataxis:parenth` | Proposizioni parentetiche | [UD it/parataxis-parenth](https://universaldependencies.org/it/dep/parataxis-parenth.html) |
| `parataxis:restart` | Ripresa dopo una costruzione abbandonata | [UD it/parataxis-restart](https://universaldependencies.org/it/dep/parataxis-restart.html) |

## 4. Casi speciali e legami tra turni (`MISC`) {#casi-speciali}

- **Parole incomprensibili (`x`)**: contrassegnate con `Unintelligible=Yes`, si collegano con una relazione generica `dep`.
- **Parole interrotte (`~`)**: mantengono `Interrupted=Yes`; a livello di rilascio vengono normalizzate come `X` con lemma
  uguale alla forma (conservando eventuali candidati in `ExtUPOS` / `ExtLemma`).
- **Pause brevi e fenomeni non verbali**: le pause brevi `(.)` non sono token sintattici (compaiono come `PauseAfter=Yes` in
  `MISC`); eventuali comportamenti non verbali (`((ride))`) non fanno parte dell’albero sintattico.
- **Riferimenti inter-turno (`Backchannel` e `Coconstruct`)**:
  - `Backchannel`: collega un turno di *backchannel* (e i suoi dipendenti) al token bersaglio nell’altro turno.
  - `Coconstruct`: collega un token agganciato attraverso i turni (co-costruzioni, risposte a domande *wh-*) specificando
    la relazione sintattica e la testa bersaglio (`<deprel>::<token>`).

> **In preparazione.** Gli esempi guidati passo per passo sull’interfaccia ArboratorGrew saranno aggiunti man mano che le
> linee guida condivise per il parlato saranno finalizzate.
