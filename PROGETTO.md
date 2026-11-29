# Nuovo sito di documentazione KIParla

Stato: **bozza in revisione**, pubblicata su <https://kiparla.github.io/kiparla-docs/> con un avviso
su ogni pagina e senza indicizzazione (`draft` in `site.yml`). Il sito pubblico resta quello
attuale e gli altri repository non sono stati modificati. Per rileggere: [RILETTURA.md](RILETTURA.md).

## Perché lasciare Antora

* Il contenuto è sparso in più di dieci repository: per leggere il sito nel suo insieme
  bisogna clonarli tutti, e il playbook locale ne copriva solo una parte.
* Servono un playbook, un tema separato (`antora-ui`), token e workflow di notifica in ogni
  repository, e un tag `v*` da solo non fa ripartire il build.
* Le versioni per componente non servono al lettore, che cerca *le regole* e *cosa cambia
  in un modulo*.
* Le descrizioni ripetute in ogni modulo si sono disallineate dai dati.

## Il modello

| Universal Dependencies | KIParla |
|---|---|
| universal guidelines | **core**: metadati, trascrizione, annotazione, formato |
| una pagina per feature o relazione | una pagina per fenomeno o argomento |
| documentazione per lingua | documentazione per **modulo** |
| la pagina di lingua specializza quella universale | `extends:` nella pagina del modulo |
| tabella delle lingue in home | tabella dei moduli in home |
| treebank hub con statistiche | pagina del modulo con numeri calcolati dalla release |
| validazione | confronto dei metadati rilasciati con lo schema del core |

### Regole

1. **Il core vale per tutti.** Un modulo non ripete il core: scrive solo la differenza,
   dichiarando `extension`, `override` o `new`.
2. **I collegamenti si scrivono una volta.** Dal front matter il build genera l'avviso sulla
   pagina del modulo, il riquadro "In the modules" sulla pagina del core e la matrice.
3. **Ciò che si ricava dai dati non si scrive a mano:** numeri, livello di annotazione, campi
   di metadati usati, marcatori di variazione, changelog.
4. **La documentazione descrive le release,** non i branch di lavoro: si legge l'ultimo tag `v*`.
5. **Una sola versione del sito.** Le versioni precedenti restano nei tag dei repository.
   `core_version` in `site.yml` identifica la versione delle linee guida.

### Dove sta il contenuto

Tutta la documentazione per chi usa il corpus sta in questo repository, come le linee guida
nel repository `docs` di UD. Nei repository dei moduli restano dati, README, changelog e
citazione. La documentazione tecnica di `tools` resta accanto al codice.

Il prezzo: chi aggiorna un modulo apre una modifica in due repository (dati e sito).

### Tecnologia

Markdown più un generatore in Python (`build.py`), con Jinja2, markdown-it e Pagefind per
la ricerca. UD usa Jekyll; qui un generatore proprio permette di leggere lo schema dei metadati
e le release senza Ruby né plugin, nello stesso linguaggio dei `tools`. Il prezzo è che il
generatore va mantenuto. Le pagine sono Markdown con front matter, quindi passare a un altro
generatore resta possibile: andrebbero riscritti shortcode e collegamenti core/moduli.

## Pubblicazioni

La pagina *Publications* raccoglie da OpenAlex i lavori che citano una delle pubblicazioni di
riferimento (`cites`) o che contengono «KIParla» nel testo indicizzato (`mentions`).

* **Copertura parziale.** OpenAlex non indicizza tutto, né il testo completo di tutti i lavori.
  Google Scholar ne troverebbe probabilmente altri, ma non offre un'API.
* **Nessun controllo manuale.** `mentions` non significa che il corpus sia stato usato.
* **Autocitazioni incluse:** i lavori del gruppo KIParla non sono distinti dagli altri.
* **Metadati di OpenAlex così come sono:** alcuni titoli, sedi e date sono imprecisi.
* **Elenco di riferimento:** viene da kiparla.it/pubblicazioni, con in più l'articolo su ParlaTO.
  Va controllato: per ParlaTO qui c'è il 2020 (come in `CITATION.cff`), OpenAlex lo data 2021.

## Pagine dei moduli, grafici, formati

* **Elenco dei moduli** (home e *Modules*): una riga per modulo, che si espande con riepilogo e link.
  I testi brevi stanno in `data/modules.yml` e sono una **bozza da rivedere**.
* **Hub di modulo:** riepilogo con numeri, autori, licenza e link (da `CITATION.cff` e dalla release).
* **Bilanciamento:** donut per l'intero corpus e per modulo. Le fasce (età, anni), il raggruppamento
  di occupazioni e titoli di studio e le aree geografiche sono scelte del prototipo
  (`scripts/balance.py`), **da validare**. In `macro-region`, `nord` è contato come `north`. In
  `birth-region` e `school-region` ogni valore che non è una regione italiana è contato come *Abroad*.
  La home non mostra i campi raccolti solo in uno o due moduli.
* **Formati:** una pagina di panoramica, una per formato e una con gli stessi estratti in tutti i formati.
  Le tabelle di esempio scritte a mano nelle pagine di trascrizione sono state sostituite da estratti
  generati dalle release, dopo aver controllato che il testo citato coincidesse. Sono rimaste le note
  *How it is encoded in the TSV*, che vanno rilette perché ora la tabella mostra anche altre colonne.
* **CoNLL-U:** compare solo per le conversazioni presenti nel treebank, quando coincidono id e parole.

## Mappa dalle pagine attuali

| Prima | Dopo |
|---|---|
| `portal` home | `content/index.md` |
| `transcription-conventions.adoc` (pagina unica) | `core/transcription/`, una pagina per sezione |
| `metadata.adoc` | `core/metadata/` + `data/metadata.yml` |
| `metadata-translations.adoc` | `core/metadata/translations.md` |
| `annotation-levels`, `variation-format` | `core/annotation/` |
| `lemmatization-project/docs` | `core/annotation/lemmatization*.md` |
| `KIParla-Forest/docs` | `core/annotation/syntax.md` |
| `eaf-structure`, formato TSV del README modello | `core/format/` |
| `index.adoc` dei moduli | `modules/<M>/index.md` (descrizione, note, citazione) |
| `transcription-conventions.adoc` dei moduli | pagine con `extends:` |
| NoSketch | `search/` |
| `collection` | `collection.md` |
| release guide, collection automation | `contribute/` |
| altre pagine di `tools` (script, normalizzazione, validazione) | **non migrate**, restano in `tools` |

Delle pagine di convenzioni dei moduli ho tenuto `.h` (ParlaBZ, estende il comportamento non
verbale) e i tier di traduzione (Stra, argomento nuovo). `#_`, `#*`, `$` e `# `, elencati come
estensioni dei moduli Stra, sono già descritti nella pagina del core sulla variazione.

## Cosa è emerso dai dati

La tabella aggiornata è nella pagina *Metadata*, sezione *Released data against the schema*.
Al 29 novembre 2026, sulle ultime release presenti nelle copie locali:

* **KIP:** manca la colonna `study-level`, che la documentazione dice derivata dall'occupazione.
* **KIPasti:** `macro-region` contiene `nord` in 30 conversazioni (lo schema prevede `north`).
* **Stra-ParlaBO e Stra-ParlaTO:** la colonna è `mothertongue`, con valori liberi in italiano,
  mentre la documentazione parla di `L1`.
* **Valori fuori lista:** `unknown` in `occupation` (entrambi gli Stra) e `none` in `study-level`
  (Stra-ParlaBO).
* **`CITATION.cff` di KIP:** per Silvia Ballarè nome e cognome sono invertiti.
* **File `linear` incompleti (in quasi tutti i moduli con nomi anonimizzati):** `tsv2formats.py`
  non gestisce i tipi `anonymized` e `warning`, quindi quei token, con la notazione che portano
  (per esempio un `°` di chiusura), mancano in `linear-enriched/` e `linear-orthographic/`. TSV ed
  EAF li conservano. Da correggere in `tools`, rigenerando i file.
* **Tipi di token:** nelle release ci sono `anonymized` e `warning`, che la documentazione del
  formato non elencava.
* **`_` al posto di `N/A`:** in alcune righe di `participants.tsv`.
* **Documentazione superata:** le pagine di KIP, KIPasti, ParlaBO e ParlaTO descrivono TSV di
  12 o 13 colonne; la descrizione a 20 colonne è nel README di `KIParla-module`.
* **Refuso** nella pagina sul comportamento non verbale: `((leggndo))`, presente anche nel
  sorgente attuale.

I numeri di conversazioni e parlanti calcolati differiscono in alcuni casi di una unità da quelli
scritti nelle vecchie pagine: vanno controllati prima di pubblicare.

La matrice dei marcatori calcolata dai dati coincide con quella scritta a mano nelle
convenzioni attuali.

## Modifiche decise per i dati e per `tools`

- [ ] **Eliminare il tipo `anonymized`** (decisione del 29/11/2026): gli elementi pseudonimizzati
  sono token `linguistic`, riconoscibili da `Anonymized=Yes`. Il sito li conta già così; le release
  hanno ancora il tipo separato. In `tools`: `tokens.py` (classificazione), `dataflags.py`,
  `serialize.py` (oggi scrive `Anonymized=Yes` in base al tipo: serve un'altra informazione),
  `summarize.py`, `tsv2tei.py`, `tsv2chat_bak.py`, `csvw/vert-schema.json`, test e documentazione.
  `tsv2vert.py` riconosce già `Anonymized=Yes`. Poi rigenerare i `tsv/` dei moduli. Dovrebbe
  risolvere anche i nomi mancanti nei file `linear` (resta il caso `warning`).

- [ ] **Riorganizzare la colonna `jefferson_feats`** (deciso il 29/11/2026). Oggi mescola informazioni di natura diversa.
  - `transcription_feats` (nuovo nome): solo ciò che marca chi trascrive: `Intonation`,
    `ProsodicLink`, `Volume`, `Interrupted`, `Truncated`, `Reduced`. Non `feats`, che è già una
    colonna riservata.
  - Una seconda colonna, **`token_flags`**, per `SpaceAfter=No` e
    `Anonymized=Yes`. Si potrebbe riusare `meta_label`, vuota in tutte le righe delle release,
    dopo aver verificato che non sia riservata ad altro. `SpaceAfter` serve a ricostruire il testo.
  - Eliminare `PauseAfter` e `Syllables`, ricavabili dalle righe di pausa e dal numero di `x`; gli
    export li calcolano quando servono.
  - Da controllare: 3 occorrenze di `Lang` nella colonna (di norma la lingua sta in `code_variation`).
  - È una modifica incompatibile: in `tools` (esclusi test e `docs/`) citano `jefferson_feats` 18
    file, compresi script della lemmatizzazione. Farla in **un'unica major release** insieme
    all'eliminazione di `anonymized`, tenendo conto della lemmatizzazione in corso.
- [ ] **Marcatura `@` degli elementi pseudonimizzati:** in corso in alcuni moduli. Quando è
  completa, togliere le note *Work in progress* in *General principles* e in *Transcription units
  and tokens*.

- [x] **Errore su `pace` e numero di span:** quando due tratti veloci sono vicini (`>…< parola >…<`), le parole in
  mezzo risultavano `Slow`, perché `<` e `>` venivano letti come un tratto lento (visto in ParlaTO
  `PTA001`, unità 378), e `serialize.py` appendeva un numero tra parentesi `(N)` anche a `pace`.
  Entrambi corretti in `tools` (`normalize.extract_pace_spans`, `data.py`, `refresh_positions.py`,
  `serialize.py`) e rigenerati nei sette moduli su `main` (nuovi tag locali `v3.0.2`/`v2.0.2`/`v3.1.1`/`v2.0.1`,
  in attesa di push).
- [ ] **Intervalli fuori dalla parola:** in alcune righe la fine di `overlaps`, `pace` o `guesses`
  supera la lunghezza di `form`. Da controllare. La pagina *Vertical (TSV) files* descrive inoltre
  alcune fini come incluse, mentre nei dati sono escluse: da correggere.

## Da fare prima di pubblicare

1. **Rileggere i contenuti migrati.** La conversione è automatica. Alcune tabelle restano in
   HTML; le sezioni in forma di elenco di definizioni e le pagine `search/` meritano una
   rilettura. Le pagine in `core/metadata/`, le pagine indice e i testi dei moduli sono stati
   riscritti a partire dagli originali: vanno confrontati con questi.
2. **Allineare i testi**: rimandi a "module documentation" e *Transcription conventions* di
   modulo, riferimenti ad Antora in `contribute/` (release guide, collection automation).
3. **Citazioni:** i BibTeX sono in `data/kiparla.bib`. Vanno controllate le voci compilate a mano
   (indicate nei commenti). Da verificare: volume di *Rivista Italiana di Dialettologia* (44 su
   kiparla.it, 4 nei `CITATION.cff`); anno de *Il corpus KIParla* (2021 su kiparla.it, 2022 in
   Crossref); nei README di KIPasti e ParlaBO il campo `doi` è malformato.
4. **Traduzioni dei metadati:** decidere se spostarle in `data/metadata.yml`, per generare sia
   la pagina sia il `translations.tsv` di NoSketch.
5. A revisione conclusa, mettere `draft: false` in `site.yml`.
6. Nel workflow di release dei moduli, inviare `module-released` al nuovo repository. È
   facoltativo: il build giornaliero raccoglie comunque le release.

## Passaggio

Le fasi vanno eseguite in quest'ordine.

### 1. Subito

- [x] Pubblicare il nuovo sito a un URL di prova, per confrontarlo con quello attuale.
- [x] Eliminare lo script di migrazione da Antora (resta nella storia di git). Da qui in poi le
  modifiche ai contenuti si fanno in `content/`.

### 2. Dopo la rilettura: il nuovo sito diventa ufficiale

- [ ] Mettere `draft: false` in `site.yml`: spariscono l'avviso di bozza e il blocco
  all'indicizzazione. L'indirizzo resta `https://kiparla.github.io/kiparla-docs/`.
- [ ] Aggiornare i link al vecchio sito. Nell'organizzazione ne risulta uno, nel README di
  `KIParla-collection` (la ricerca può non essere completa; vanno controllati anche i siti
  esterni, come kiparla.it).
- [ ] Reindirizzare le vecchie pagine: chi apre un indirizzo
  `kiparla.github.io/docs-site/…` da un segnalibro o da un articolo deve arrivare alla pagina
  corrispondente. GitHub Pages non ha reindirizzamenti lato server, quindi in `docs-site` si
  pubblicano piccole pagine HTML che rimandano a quelle nuove.

### 3. Pulizia dei repository

- [ ] Spostare i changelog dei moduli in `CHANGELOG.md`, aggiornando prima il workflow di
  release (oggi scrive in `docs/`), `sync_modules.py` e il modello `KIParla-module`.
- [ ] Rimuovere `docs/` e `notify-docs-site.yml` dai repository, dopo aver controllato che ciò
  che serve sia stato migrato. La documentazione tecnica di `tools` **non** è stata migrata e
  resta dov'è. Le modifiche ai moduli si fanno partendo da `main` (i branch `dev` servono alla
  lemmatizzazione).

### 4. Alla fine

- [ ] Archiviare `docs-site` e `antora-ui`, dopo aver verificato i reindirizzamenti. Un
  repository archiviato è in sola lettura, e finché esistono le notifiche verso `docs-site` ci si
  aspetta che falliscano: per questo viene per ultimo.

## Decisioni da prendere

| Domanda                                                   | Proposta nel prototipo                                  |
| --------------------------------------------------------- | ------------------------------------------------------- |
| Documentazione dei moduli nel sito o nei loro repository? | Nel sito                                                |
| Lingua                                                    | Inglese; la guida di lemmatizzazione resta in italiano  |
| Guide per i manutentori nel sito pubblico?                | Solo release e collection, sotto *Contribute*           |
| Nome del repository                                       | `KIParla/kiparla-docs` (deciso)                         |
| Discrepanze nei metadati                                  | Correggere i dati o lo schema, caso per caso            |
| Differenze nei dati bloccano il build?                    | No: sono solo mostrate. I link rotti invece lo bloccano |
