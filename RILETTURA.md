# Ordine di rilettura

L'ordine va da quello da cui dipende il resto a quello che si può rimandare. Spunta le righe man mano.

## Come leggere

Il sito di prova è su <https://kiparla.github.io/kiparla-docs/>. Per correggere, apri il file dal link
sul titolo (su GitHub: icona della matita) oppure usa *Edit this page on GitHub* in fondo alla pagina.
Ogni modifica su `main` ripubblica il sito in pochi minuti; con una pull request viene solo
controllata la build. Per segnalare senza correggere, apri una
[issue](https://github.com/KIParla/kiparla-docs/issues/new).

In locale: `.venv/bin/python build.py --search --serve` (vedi il [README](README.md)).

I file in `data/snapshot/`, `data/examples/` e `data/publications.json` sono generati: non vanno corretti a mano.

| Sigla | Origine del testo                                     | Cosa controllare                                                                           |
| ----- | ----------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| `R`   | **Riscritto o condensato da me**, in tutto o in parte | contenuto: confrontalo con l'originale; possono esserci omissioni o affermazioni sbagliate |
| `A`   | **Convertito automaticamente** dal vecchio sito       | impaginazione, rimandi, parti superate                                                     |
| `G`   | **Generato dai dati**                                 | numeri e categorie; si corregge la fonte, non la pagina                                    |

Una pagina può avere più sigle. Il testo `A` viene dalle copie locali dei repository, non
necessariamente da `main`. Le pagine dei moduli le ho condensate a partire dai file locali
(branch `dev`, con eventuali modifiche non committate).

Se una frase è sbagliata **anche nell'originale**, segnatela: il vecchio sito è ancora quello pubblico.

## 1. Decisioni e impianto

Prima di correggere le frasi: se cambia l'impianto, parte del testo si sposta.

- [ ] [PROGETTO.md](PROGETTO.md) — modello, mappa vecchie/nuove pagine, **Decisioni da prendere**
- [ ] [KIParla documentation](content/index.md) ([preview](https://kiparla.github.io/kiparla-docs/index.html)) `R G` — presentazione, schede, elenco moduli, grafici
- [ ] [Core guidelines](content/core/index.md) ([preview](https://kiparla.github.io/kiparla-docs/core/index.html)) `R` — definizioni di *extends*, *overrides*, *adds*: valgono per tutto il resto

## 2. File da cui si generano le pagine

Un errore qui si ripete in più pagine, quindi conviene leggerli presto.

- [ ] [data/metadata.yml](data/metadata.yml) — campi, descrizioni, elenchi di valori. Confronta con `../docs/docs/modules/ROOT/pages/metadata.adoc`
- [ ] [data/modules.yml](data/modules.yml) — **riepiloghi dei moduli scritti da me**, luogo e tipo di interazione
- [ ] [scripts/balance.py](scripts/balance.py) — fasce di età e anni, gruppi di occupazione e studio, aree geografiche, etichette dei grafici
- [ ] [data/kiparla.bib](data/kiparla.bib) — BibTeX: controlla le voci con commento *compiled from*
- [ ] [data/publications.yml](data/publications.yml) — elenco di riferimento (anno di ParlaTO compreso)

## 3. Trascrizione (core)

È il cuore delle linee guida. Il testo è `A`; gli esempi sono `G`.
In ogni pagina controlla che l'esempio illustri ancora la regola. Le spiegazioni sul TSV sono raccolte in *From transcription to TSV*.

- [ ] [Transcription](content/core/transcription/index.md) ([preview](https://kiparla.github.io/kiparla-docs/core/transcription/index.html)) `R`
- [ ] [General principles](content/core/transcription/principles.md) ([preview](https://kiparla.github.io/kiparla-docs/core/transcription/principles.html)) `A G`
- [ ] [Transcription units and silence](content/core/transcription/units.md) ([preview](https://kiparla.github.io/kiparla-docs/core/transcription/units.html)) `A G`
- [ ] [Intonation](content/core/transcription/intonation.md) ([preview](https://kiparla.github.io/kiparla-docs/core/transcription/intonation.html)) `A G`
- [ ] [Sound prolongation](content/core/transcription/prolongation.md) ([preview](https://kiparla.github.io/kiparla-docs/core/transcription/prolongation.html)) `A G`
- [ ] [Prosodic linking (latching)](content/core/transcription/linking.md) ([preview](https://kiparla.github.io/kiparla-docs/core/transcription/linking.html)) `A G`
- [ ] [Pauses](content/core/transcription/pauses.md) ([preview](https://kiparla.github.io/kiparla-docs/core/transcription/pauses.html)) `A G` — «conventions of the module's alignment layer»: vale ancora?
- [ ] [Volume](content/core/transcription/volume.md) ([preview](https://kiparla.github.io/kiparla-docs/core/transcription/volume.html)) `A G`
- [ ] [Pace](content/core/transcription/pace.md) ([preview](https://kiparla.github.io/kiparla-docs/core/transcription/pace.html)) `A G`
- [ ] [Interrupted tokens](content/core/transcription/interrupted.md) ([preview](https://kiparla.github.io/kiparla-docs/core/transcription/interrupted.html)) `A G`
- [ ] [Overlapping speech](content/core/transcription/overlap.md) ([preview](https://kiparla.github.io/kiparla-docs/core/transcription/overlap.html)) `A G`
- [ ] [Uncertain and unintelligible speech](content/core/transcription/uncertain.md) ([preview](https://kiparla.github.io/kiparla-docs/core/transcription/uncertain.html)) `A G`
- [ ] [Phonetically reduced forms](content/core/transcription/reductions.md) ([preview](https://kiparla.github.io/kiparla-docs/core/transcription/reductions.html)) `A G` — rimanda alle pagine *Transcription conventions* dei moduli, che non esistono più in quella forma
- [ ] [Non-verbal behaviour, noise and music](content/core/transcription/non-verbal.md) ([preview](https://kiparla.github.io/kiparla-docs/core/transcription/non-verbal.html)) `A G` — refuso `((leggndo))`

Subito dopo, l'estensione che dipende da quest'ultima pagina:

- [ ] [.h: inhalation](content/modules/ParlaBZ/transcription/inhalation.md) ([preview](https://kiparla.github.io/kiparla-docs/modules/ParlaBZ/transcription/inhalation.html)) `R` — nomina ancora la notazione Jefferson

- [ ] [Language variation and code-switching](content/core/transcription/language-variation.md) ([preview](https://kiparla.github.io/kiparla-docs/core/transcription/language-variation.html)) `A G` — controlla in particolare `#_` a metà unità, ora nel core
- [ ] [Translation tiers](content/modules/Stra-ParlaBO/transcription/translation-tiers.md) ([preview](https://kiparla.github.io/kiparla-docs/modules/Stra-ParlaBO/transcription/translation-tiers.html)) `R`
- [ ] [Translation tiers](content/modules/Stra-ParlaTO/transcription/translation-tiers.md) ([preview](https://kiparla.github.io/kiparla-docs/modules/Stra-ParlaTO/transcription/translation-tiers.html)) `R`
- [ ] [Interjections, disfluencies and discourse markers](content/core/transcription/interjections.md) ([preview](https://kiparla.github.io/kiparla-docs/core/transcription/interjections.html)) `A G` — stesso rimando alle vecchie pagine di modulo
- [ ] [Symbol reference](content/core/transcription/symbols.md) ([preview](https://kiparla.github.io/kiparla-docs/core/transcription/symbols.html)) `A` — leggila per ultima: deve coincidere con le pagine precedenti
- [ ] [What each module adds to the core](content/modules/deviations.md) ([preview](https://kiparla.github.io/kiparla-docs/modules/deviations.html)) `R G` — la tabella deve riflettere tutte le differenze reali; se ne manca una, va aggiunta una pagina di modulo

## 4. Metadati

- [ ] [Metadata](content/core/metadata/index.md) ([preview](https://kiparla.github.io/kiparla-docs/core/metadata/index.html)) `R G` — tabella delle discrepanze in fondo; sezione sulla collection
- [ ] [Conversations](content/core/metadata/conversations.md) ([preview](https://kiparla.github.io/kiparla-docs/core/metadata/conversations.html)) `R G`
- [ ] [Participants](content/core/metadata/participants.md) ([preview](https://kiparla.github.io/kiparla-docs/core/metadata/participants.html)) `R G`
- [ ] [Occupation labels](content/core/metadata/occupation.md) ([preview](https://kiparla.github.io/kiparla-docs/core/metadata/occupation.html)) `R`
- [ ] [Regions](content/core/metadata/regions.md) ([preview](https://kiparla.github.io/kiparla-docs/core/metadata/regions.html)) `R`
- [ ] [English and Italian terms](content/core/metadata/translations.md) ([preview](https://kiparla.github.io/kiparla-docs/core/metadata/translations.html)) `A` — corrispondenze italiano/inglese; non è collegata a `metadata.yml`

## 5. Formati dei dati

Parti dalla panoramica. Dove descrivo un formato (`R`), controllalo su un file vero.

- [ ] [Data format](content/core/format/index.md) ([preview](https://kiparla.github.io/kiparla-docs/core/format/index.html)) `R` — la tabella di tutti i formati: ne manca qualcuno?
- [ ] [One excerpt in every format](content/core/format/excerpts.md) ([preview](https://kiparla.github.io/kiparla-docs/core/format/excerpts.html)) `R G`
- [ ] [Vertical (TSV) files](content/core/format/tsv.md) ([preview](https://kiparla.github.io/kiparla-docs/core/format/tsv.html)) `R` — copiato dal README di `KIParla-module`: verifica le 20 colonne e il link agli strumenti
- [ ] [From transcription to TSV](content/core/format/tsv-encoding.md) ([preview](https://kiparla.github.io/kiparla-docs/core/format/tsv-encoding.html)) `R G` — testo raccolto dalle pagine dei fenomeni; schede in `data/encoding.yml`
- [ ] [ELAN files](content/core/format/eaf.md) ([preview](https://kiparla.github.io/kiparla-docs/core/format/eaf.html)) `A` — contiene dettagli da manutentori (configurazioni, comandi)
- [ ] [Linear files](content/core/format/linear.md) ([preview](https://kiparla.github.io/kiparla-docs/core/format/linear.html)) `R G`
- [ ] [Metadata tables](content/core/format/metadata-files.md) ([preview](https://kiparla.github.io/kiparla-docs/core/format/metadata-files.html)) `R`
- [ ] [Translations](content/core/format/translations.md) ([preview](https://kiparla.github.io/kiparla-docs/core/format/translations.html)) `R G`
- [ ] [HTML and PDF](content/core/format/html-pdf.md) ([preview](https://kiparla.github.io/kiparla-docs/core/format/html-pdf.html)) `R`
- [ ] [NoSketch vertical](content/core/format/nosketch.md) ([preview](https://kiparla.github.io/kiparla-docs/core/format/nosketch.html)) `R`
- [ ] [CoNLL-U (KIParla Forest)](content/core/format/conllu.md) ([preview](https://kiparla.github.io/kiparla-docs/core/format/conllu.html)) `R G`
- [ ] [What is kept in the aggregated resources](content/core/format/aggregated.md) ([preview](https://kiparla.github.io/kiparla-docs/core/format/aggregated.html)) `A` — cosa resta nella collection e nei corpora di ricerca
- [ ] [Automatic normalization](content/core/format/normalization.md) ([preview](https://kiparla.github.io/kiparla-docs/core/format/normalization.html)) `R` — tre regole verificate sul codice di `tools`

## 6. Moduli

Per ogni modulo: descrizione, finanziamento, note sui metadati e citazione sono `R`;
riepilogo numerico, link, grafici e controlli sono `G`. Confronta con
`../moduli/<modulo>/docs/modules/ROOT/pages/index.adoc` e con il README del modulo.
Alcuni numeri differiscono di un'unità da quelli delle vecchie pagine.

- [ ] [Modules](content/modules/index.md) ([preview](https://kiparla.github.io/kiparla-docs/modules/index.html)) `G`
- [ ] [KIP](content/modules/KIP/index.md) ([preview](https://kiparla.github.io/kiparla-docs/modules/KIP/index.html)) `R G` — autore con nome e cognome invertiti (da `CITATION.cff`); dice che il titolo di studio è derivato dall’occupazione, ma nella release la colonna `study-level` manca
- [ ] [KIPasti](content/modules/KIPasti/index.md) ([preview](https://kiparla.github.io/kiparla-docs/modules/KIPasti/index.html)) `R G` — `nord` in `macro-region`
- [ ] [ParlaBO](content/modules/ParlaBO/index.md) ([preview](https://kiparla.github.io/kiparla-docs/modules/ParlaBO/index.html)) `R G`
- [ ] [ParlaTO](content/modules/ParlaTO/index.md) ([preview](https://kiparla.github.io/kiparla-docs/modules/ParlaTO/index.html)) `R G`
- [ ] [ParlaBZ](content/modules/ParlaBZ/index.md) ([preview](https://kiparla.github.io/kiparla-docs/modules/ParlaBZ/index.html)) `R G`
- [ ] [Stra-ParlaBO](content/modules/Stra-ParlaBO/index.md) ([preview](https://kiparla.github.io/kiparla-docs/modules/Stra-ParlaBO/index.html)) `R G` — `mothertongue` invece di `L1`
- [ ] [Stra-ParlaTO](content/modules/Stra-ParlaTO/index.md) ([preview](https://kiparla.github.io/kiparla-docs/modules/Stra-ParlaTO/index.html)) `R G` — `mothertongue` invece di `L1`

I changelog (`/modules/<modulo>/changelog.html`) sono `G`: basta scorrerli per controllare l'impaginazione.

## 7. Annotazione

La guida alla lemmatizzazione è lunga (circa 7.600 parole in quattro pagine): puoi rimandarla alla fine.

- [ ] [Annotation](content/core/annotation/index.md) ([preview](https://kiparla.github.io/kiparla-docs/core/annotation/index.html)) `R`
- [ ] [Annotation levels](content/core/annotation/levels.md) ([preview](https://kiparla.github.io/kiparla-docs/core/annotation/levels.html)) `A` — tabella dei corpora scritta a mano: confrontala con i livelli calcolati in home
- [ ] [Variation labels](content/core/annotation/variation-labels.md) ([preview](https://kiparla.github.io/kiparla-docs/core/annotation/variation-labels.html)) `A` — nomina Jefferson; contiene parti sulla migrazione dal vecchio formato
- [ ] [Syntax: KIParla Forest](content/core/annotation/syntax.md) ([preview](https://kiparla.github.io/kiparla-docs/core/annotation/syntax.html)) `A` — sezione ancora *work in progress*
- [ ] [Lemmatizzazione e PoS: guida pratica](content/core/annotation/lemmatization.md) ([preview](https://kiparla.github.io/kiparla-docs/core/annotation/lemmatization.html)) `A` — usa ancora i nomi Jefferson
- [ ] [Correzioni alla trascrizione originale: generare e applicare patch](content/core/annotation/lemmatization-patching.md) ([preview](https://kiparla.github.io/kiparla-docs/core/annotation/lemmatization-patching.html)) `A`
- [ ] [Dubbi frequenti su lemmatizzazione e PoS Tagging](content/core/annotation/lemmatization-faq.md) ([preview](https://kiparla.github.io/kiparla-docs/core/annotation/lemmatization-faq.html)) `A`
- [ ] [Pipeline: dal CSV lemmatizzato al modulo KIP](content/core/annotation/lemmatization-pipeline.md) ([preview](https://kiparla.github.io/kiparla-docs/core/annotation/lemmatization-pipeline.html)) `A`

Le ultime tre pagine non compaiono nella barra laterale: ci si arriva dalla pagina *Annotation*. Decidi se devono stare nel sito pubblico.

## 8. Pubblicazioni e uso del corpus

Le pagine di ricerca sono lunghe (circa 9.100 parole) e solo convertite.

- [ ] [Publications](content/publications.md) ([preview](https://kiparla.github.io/kiparla-docs/publications.html)) `R G` — scorri l'elenco: falsi positivi da mettere in `exclude`, lavori mancanti in `extra`
- [ ] [Searching KIParla: what NoSketch is and why we use it](content/search/index.md) ([preview](https://kiparla.github.io/kiparla-docs/search/index.html)) `A`
- [ ] [How to search the corpus](content/search/how-to-search.md) ([preview](https://kiparla.github.io/kiparla-docs/search/how-to-search.html)) `A` — tabelle rimaste in HTML
- [ ] [Running NoSketch on your own laptop](content/search/running-locally.md) ([preview](https://kiparla.github.io/kiparla-docs/search/running-locally.html)) `A` — tabelle rimaste in HTML
- [ ] [NoSketch Engine: technical reference](content/search/technical.md) ([preview](https://kiparla.github.io/kiparla-docs/search/technical.html)) `A` — due rimandi rotti, mostrati come `[translations]`; valuta se è documentazione da manutentori
- [ ] [KIParla-collection](content/collection.md) ([preview](https://kiparla.github.io/kiparla-docs/collection.html)) `A`

## 9. Per chi mantiene il sito

- [ ] [Contribute](content/contribute/index.md) ([preview](https://kiparla.github.io/kiparla-docs/contribute/index.html)) `R`
- [ ] [Releasing a New Version of a KIParla Module](content/contribute/release.md) ([preview](https://kiparla.github.io/kiparla-docs/contribute/release.html)) `A` — **superata**: parla di `docs/antora.yml` e del menu delle versioni di Antora
- [ ] [Collection Automation](content/contribute/collection-automation.md) ([preview](https://kiparla.github.io/kiparla-docs/contribute/collection-automation.html)) `A` — controlla i riferimenti al vecchio sito e a `tools/docs`
- [ ] [README.md](README.md) — istruzioni per costruire e aggiornare il sito

## Ultimo giro

- [ ] Sfoglia home, una pagina di trascrizione e un modulo da telefono.
- [ ] Prova la ricerca nel sito.
- [ ] `build.py` termina senza righe `ERROR` (controlla i link interni, non quelli esterni).
