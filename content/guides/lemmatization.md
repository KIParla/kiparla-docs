---
title: "Lemmatizzazione e PoS: guida pratica"
order: 1
lang: it
---

> **Riferimenti collegati.** Questa è la guida operativa per chi svolge la revisione manuale. Per il quadro normativo sintetico vedi [Lemmatization and PoS tagging](../core/annotation/lemmatization.md); per casi specifici già risolti consulta i [Dubbi frequenti](lemmatization-faq.md). La generazione e applicazione delle patch sui repository è documentata nella sezione [Contribute](../contribute/lemmatization-patching.md).

## 1. Contesto del lavoro {#_1_contesto_del_lavoro}

Il tuo compito **non è annotare da zero**, ma:

- partire da un file **già lemmatizzato e POS-taggato automaticamente**;

- **verificare e correggere manualmente** lemma e POS quando necessario;

- seguire in modo coerente le linee guida di **Universal Dependencies (UD)**.

L’obiettivo è migliorare la qualità dell’annotazione, soprattutto nei casi tipici dell’**italiano parlato**.

## 2. Riferimenti fondamentali (da consultare spesso) {#_2_riferimenti_fondamentali_da_consultare_spesso}

### Framework generale - Universal Dependencies: {#_framework_generale_universal_dependencies}

Ci basiamo sul framework **Universal Dependencies (UD)**, che fornisce:

- un insieme standard di **parts of speech** (POS);

- regole di annotazione morfosintattica;

- linee guida per la lemmatizzazione.

Universal Dependencies è un progetto per creare **treebank annotati** comparabili tra lingue. I principali concetti:

- **Lemma**: forma di base di una parola (es. **andare** per **andavo**);

- **POS tag**: categoria grammaticale (es. VERB, NOUN, ADJ, …);

- **Morfologia**: attributi aggiuntivi (numero, genere, tempo, modo, …). NB. per ora non la annotiamo!

Risorse utili:

- [Introduzione](https://universaldependencies.org/introduction.html)

- [Principi di tokenizzazione](https://universaldependencies.org/u/overview/tokenization.html)

- [Panorama morfologico](https://universaldependencies.org/u/overview/morphology.html)

### Parts of Speech in UD {#_parts_of_speech_in_ud}

Le categorie POS usate in UD sono standardizzate e relativamente poche: `ADJ, ADP, ADV, AUX, CCONJ, DET, INTJ, NOUN, NUM, PART, PRON, PROPN, PUNCT, SCONJ, SYM, VERB, X`

- [Documentazione ufficiale](https://universaldependencies.org/u/pos/index.html)

Per ogni tag trovi:

- una descrizione;

- esempi;

- indicazioni di uso.

## 3. Dal file EAF al formato verticale {#_3_dal_file_eaf_al_formato_verticale}

I file sorgente del KIParla sono in formato `.eaf`, il formato nativo di [ELAN](https://archive.mpi.nl/tla/elan). Internamente un EAF è un file XML: ogni blocco di trascrizione corrisponde a un tag `<ALIGNABLE_ANNOTATION>` con timestamp di inizio/fine e il testo trascritto.

``` highlight
<ALIGNABLE_ANNOTATION ANNOTATION_ID="a42" TIME_SLOT_REF1="ts83" TIME_SLOT_REF2="ts84">
  <ANNOTATION_VALUE>mi chiamo rossi, anna: giulia</ANNOTATION_VALUE>
</ALIGNABLE_ANNOTATION>
```

Questo formato è comodo per lavorare in ELAN, ma non è adatto all’analisi linguistica: il testo è una stringa continua, i simboli Jefferson (prolungamenti, sovrapposizioni, intonazione…) sono mescolati alle parole, e non c’è modo di cercare per lemma o parte del discorso.

### La verticalizzazione {#_la_verticalizzazione}

Per rendere il corpus interrogabile, i file EAF vengono convertiti in un formato **verticale** (`.vert.tsv`): ogni parola occupa una riga, e le informazioni che in Jefferson erano simboli inline diventano colonne separate.

| Colonna | Contenuto |
|----|----|
| `token_id` | Identificatore unico del token (unità-posizione, es. `4-2`) |
| `speaker` | Codice del parlante (es. `BO020`) |
| `tu_id` | Indice dell’unità di trascrizione (turno) |
| `span` | La trascrizione originale, con notazione Jefferson intatta (es. `preparo:,`) |
| `form` | La forma ortografica ripulita dai simboli prosodici (es. `preparo`) |
| `lemma` | Forma citazionale — **da completare/correggere** |
| `upos` | Parte del discorso UD — **da completare/correggere** |
| `meta_label` | Annotazioni aggiuntive sul token; per le sigle `NormForm=cnr` |
| `code_variation` | Lingua e dialetto del token (`Language=eng`, `Dialect=Yes`, `ItalianLemma=guardare`) |
| `jefferson_feats` | Feature prosodiche estratte (es. `Intonation=WeaklyRising`) |
| `space_after` | `SpaceAfter=No` se il token è attaccato al successivo (es. `l'`), altrimenti `_` |

Per esempio, il blocco EAF sopra diventa:

| token_id | speaker | tu_id | span     | form   | lemma    | upos  | jefferson_feats         |
|----------|---------|-------|----------|--------|----------|-------|-------------------------|
| 4-0      | BO020   | 4     | `mi`     | mi     | mi       | PRON  | \_                      |
| 4-1      | BO020   | 4     | `chiamo` | chiamo | chiamare | VERB  | \_                      |
| 4-2      | BO020   | 4     | `rossi,` | rossi  | Rossi    | PROPN | Intonation=WeaklyRising |
| 4-3      | BO020   | 4     | `anna:`  | anna   | Anna     | PROPN | \_                      |
| 4-4      | BO020   | 4     | `giulia` | giulia | Giulia   | PROPN | \_                      |

### Il ruolo della lemmatizzazione in questo processo {#_il_ruolo_della_lemmatizzazione_in_questo_processo}

Il formato verticale viene prodotto automaticamente. Le colonne `lemma` e `upos` vengono pre-compilate da un parser statistico, ma il parser fa errori — in particolare sull’italiano parlato (prima persona dei verbi, nomi propri, interiezioni, parole troncate).

Il tuo compito è **correggere** queste due colonne. Una volta corrette, le informazioni vengono integrate nel corpus e rendono possibile cercare per lemma o per parte del discorso in NoSketchEngine.

## 4. File di lavoro (Excel / CSV) {#_4_file_di_lavoro_excel_csv}

Il lavoro principale si svolge su un file excel ma alla fine della correzione l’informazione verrà trasportata nel formato standard delle UD, ovvero [CoNLL-U](https://universaldependencies.org/format.html)

I file sono in formato tabulare (TSV) e contengono almeno:

- **forma** (token così come appare nel parlato);

- **lemma**;

- **POS tag UD**.

Del nostro file di lavoro ci interessano principalmente le colonne:

- `token_id`: identificatore unico del token

- `span`: la trascrizione originale (notazione Jefferson)

- `form`: la trascrizione in versione ortografica (senza simboli prosodici)

- `lemma`

- `upos`

- `code_variation`: lingua e dialetto del token — vedi [Code switching e dialetto](#_code_switching_e_dialetto)

- `meta_label`: forma standard delle sigle (`NormForm=`)

- `jefferson_feats`: attributi prosodici (non va toccata)

#### Il sistema degli ID token {#_il_sistema_degli_id_token}

Ogni token ha un `token_id` unico che codifica l’unità di trascrizione e la posizione all’interno di essa. Gli ID devono rimanere **unici** all’interno del file: lo script di integrazione li usa per collegare lemma/POS ai file sorgente

- **Token divisi** (preposizioni articolate, clitici): usa il formato `5-7a` / `5-7b` per i sotto-token.

- **Token aggiunto** (parola saltata in trascrizione): usa il primo ID numerico non ancora assegnato nell’unità (es. se l’unità `8` ha token `8-0`–`8-4`, aggiungi `8-5`). L’importante è che l’ID non esista già nel file.

- **Token rimosso** (parola di troppo in trascrizione): elimina semplicemente la riga.

##### Esempio: aggiungere un token mancante {#_esempio_aggiungere_un_token_mancante}

Riascoltando l’audio, ti accorgi che nell’unità 8 manca la parola *moderne*. L’unità ha già i token `8-0` … `8-4`. Aggiungi una riga con il primo ID libero:

| token_id | speaker | tu_id | span        | form      | lemma     | upos                |
|----------|---------|-------|-------------|-----------|-----------|---------------------|
| 8-3      | BO026   | 8     | `lingue`    | lingue    | lingua    | NOUN                |
| 8-4      | BO026   | 8     | `modern]e?` | moderne   | moderno   | ADJ                 |
| 8-5      | BO026   | 8     | `straniere` | straniere | straniero | ADJ ← riga aggiunta |

## 5. Cosa correggere {#_5_cosa_correggere}

### Approccio del progetto KIParla Forest {#_approccio_del_progetto_kiparla_forest}

La lemmatizzazione ed annotazione del KIParla è stata brevemente descritta nel progetto "KIParla Forest", la treebank sintattica del KIParla: [articolo](https://aclanthology.org/2025.depling-1.5/)

### Lemmatizzazione {#_lemmatizzazione}

Il lemma è la forma citazionale del token (quella che cercheresti nel dizionario).

Controlla che il lemma sia una **forma canonica** (infinito per i verbi, singolare maschile per nomi/aggettivi, quando appropriato).

Cose da tenere a mente:

- I nomi propri vanno lemmatizzati con la lettera maiuscola

- sigle (es. RSA o CGIL): nella trascrizione a volte vengono trascritte con uno spazio tra le lettere (`erre esse a`), altre volte univerbate (`cigielle`). Vanno riportate alla forma univerbata e lemmatizzate come da standard italiano (es. `R.S.A.`, `CGIL`). Nella colonna `meta_label` si aggiunge la forma standard come `NormForm=` (es. `NormForm=rsa`): è quella che la treebank usa al posto dello spelling

### POS tagging {#_pos_tagging}

- Usa sempre **solo** i POS UD ufficiali.

- Verifica in particolare:

  - **VERB vs AUX**

  - **NOUN vs PROPN**

  - **ADV**

  - **INTJ** per segnali discorsivi (**eh, mh, boh, sì, no**)

- [Dizionario di riferimento](https://dizionario.internazionale.it/)

#### Criterio morfologico per il POS {#_criterio_morfologico_per_il_pos}

In caso di dubbio, basati su **indizi morfologici**, non su come la parola si comporta nel contesto. Esempi:

- *dai* — anche se usato come segnale discorsivo ("dai, basta"), morfologicamente è la seconda persona singolare del verbo *dare*. POS: `VERB`, lemma: `dare`.

- *basta* — anche se usato come segnale discorsivo, morfologicamente è la terza persona singolare di *bastare*. POS: `VERB`, lemma: `bastare`.

Fanno eccezione *madonna* e *dio* usati come esclamazione, che sono sempre `PROPN` con lemma `Madonna` e `Dio`.

Consulta sempre il [dizionario De Mauro](https://dizionario.internazionale.it/) per verificare la categoria grammaticale originaria.

##### Esempi di correzione: lemma e POS errati prodotti dal parser {#_esempi_di_correzione_lemma_e_pos_errati_prodotti_dal_parser}

Il file `BOA1001` contiene questi errori tipici. La parlante si presenta dicendo *"io mi chiamo rossi anna giulia"*:

| token_id | form | lemma (parser) | upos (parser) | Correzione | Note |
|----|----|----|----|----|----|
| 0-1 | `mh` | mh | NOUN | lemma invariato, upos → `INTJ` | segnale discorsivo |
| 0-2 | `eh` | eh | NOUN | lemma invariato, upos → `INTJ` | segnale discorsivo |
| 4-3 | `chiamo` | chare | VERB | lemma → `chiamare` | il parser ha inventato un lemma |
| 4-4 | `rossi` | rosso | ADJ | `PROPN`, lemma → `Rossi` | nome proprio: maiuscola, non aggettivo |
| 4-6 | `anna` | anno | ADJ | `PROPN`, lemma → `Anna` | nome proprio: maiuscola, non nome comune |
| 4-7 | `giulia` | giulia | NOUN | `PROPN`, lemma → `Giulia` | nome proprio: maiuscola |

### Token speciali {#_token_speciali}

#### Parole troncate / interruzioni {#_parole_troncate_interruzioni}

Il parlante può interrompere una parola a metà. In questi casi:

- **Completa il lemma solo se** la stessa base lessicale appare in un contesto vicino (es. il parlante riprende e ripete la stessa parola).

- **Non completare** se il parlante cambia lessema (es. `qui a Bologna conosco molte per~ famiglie del sud` inizia a dire *persone* ma si corregge con *famiglie*): in quel caso non sappiamo cosa volesse dire, e non facciamo ipotesi semantiche.

- Se non è possibile determinare il lemma, usa `x` come lemma e `X` come POS.

##### Esempio: parola troncata con ripetizione vicina → lemma completabile {#_esempio_parola_troncata_con_ripetizione_vicina_lemma_completabile}

Il token `7-5` contiene `abili~` (troncato con `~`). Poco dopo, nell’unità 10, lo stesso parlante dice `abilitato`. La base lessicale è la stessa: si può completare.

| token_id | speaker | tu_id | span | form | lemma | upos | jefferson_feats |
|----|----|----|----|----|----|----|----|
| 7-1 | BO020 | 7 | lei | lei | lei | PRON | \_ |
| 7-2 | BO020 | 7 | non | non | non | ADV | \_ |
| 7-3 | BO020 | 7 | ha | ha | avere | VERB | \_ |
| 7-4 | BO020 | 7 | ancora | ancora | ancora | ADV | \_ |
| 7-5 | BO020 | 7 | abili~\] | abili~ | abili~ | PROPN | Interrupted=Yes |
| 8-0 | BO026 | 8 | \[di | di | di | ADP | \_ |
| 8-1 | BO026 | 8 | didattica | didattica | didattica | NOUN | \_ |
| 8-2 | BO026 | 8 | delle | delle | \_ | \_ | \_ |
| 8-2a | \_ | \_ | \_ | di | di | ADP | \_ |
| 8-2b | \_ | \_ | \_ | le | il | DET | \_ |
| 8-3 | BO026 | 8 | lingue | lingue | lingua | NOUN | \_ |
| 8-4 | BO026 | 8 | modern\]e? | moderne | moderno | ADJ | Intonation=Rising |
| 9-0 | BO020 | 9 | sì. | sì | sì | ADV | Intonation=Falling |
| 10-0 | BO020 | 10 | non | non | non | ADV | \_ |
| 10-1 | BO020 | 10 | ha | ha | avere | AUX | \_ |
| 10-2 | BO020 | 10 | ancora | ancora | ancora | ADV | \_ |
| 10-3 | BO020 | 10 | abilitato | abilitato | abilitare | VERB | \_ |
| 10-4 | BO020 | 10 | per | per | per | ADP | ProsodicLink=Yes |
| 10-5 | BO020 | 10 | eh, | eh | eh | NOUN | Intonation=WeaklyRising |
| 11-0 | BO020 | 11 | per | per | per | ADP | \_ |

Correggi `7-5`:

| token_id | speaker | tu_id | span      | form   | lemma     | upos | jefferson_feats |
|----------|---------|-------|-----------|--------|-----------|------|-----------------|
| 7-5      | BO020   | 7     | `abili~]` | abili~ | abilitare | VERB | Interrupted=Yes |

#### Parole incomprensibili (XXX) {#_parole_incomprensibili_xxx}

I token trascritti come `XXX` (o con grafia simile) indicano parole non comprensibili.

- Lemma: `x`

- POS: `X`

> **Note.**
>
> Durante la lemmatizzazione puoi riascoltare l’audio. Se riesci a trascrivere parole che erano state marcate come incomprensibili, puoi correggerle nella colonna `form` (e `span`). Vedi [Correzioni alla trascrizione](../contribute/lemmatization-patching.md).

#### Token divisi: preposizioni articolate e verbi con clitici {#_token_divisi_preposizioni_articolate_e_verbi_con_clitici}

Il parser divide automaticamente alcune forme in più token:

- **Preposizioni articolate**: *sulla* → `su` (ADP) + `la` (DET)

- **Verbi con clitici**: *averlo* → `avere` (AUX) + `lo` (PRON)

Quando avviene la divisione, alla riga originale (es. `sulla`) seguono due righe con ID del tipo `5-7a` e `5-7b`; la riga originale porta i lemmi e le POS delle due righe uniti da `+` (`su+il`, `ADP+DET`).

##### Esempio: divisione già fatta correttamente dal parser {#_esempio_divisione_già_fatta_correttamente_dal_parser}

Il token `sulla` nell’unità 5 è stato diviso correttamente:

| token_id | speaker | tu_id | span     | form  | lemma | upos    |
|----------|---------|-------|----------|-------|-------|---------|
| 5-7      | BO020   | 5     | `sulla:` | sulla | su+il | ADP+DET |
| 5-7a     | \_      | \_    | \_       | su    | su    | ADP     |
| 5-7b     | \_      | \_    | \_       | la    | il    | DET     |

La riga `5-7` conserva `span` e `form` originali; lemma e upos sono quelli delle righe `5-7a` e `5-7b` uniti da `+`, e vanno tenuti allineati a ogni correzione. Nelle righe `a`/`b`, `speaker`, `tu_id` e `span` sono sempre `_`; la `form` è il pezzo di parola così com’è (`aver`, non `avere`). Il lemma dei clitici è uguale alla forma (`lo`, `la`, `li`, `le`, `gli`, `ne`), tranne `me`/`te`/`se`/`ce`/`ve`/`glie` davanti a un altro clitico, che tornano a `mi`/`ti`/`si`/`ci`/`vi`/`gli` (`farcela` = `fare+ci+la`).

##### Esempio: divisione mancante — aggiungere sotto-token a mano {#_esempio_divisione_mancante_aggiungere_sotto_token_a_mano}

Il parser non ha diviso `averlo`. La situazione nel file è:

| token_id | speaker | tu_id | span     | form   | lemma | upos |
|----------|---------|-------|----------|--------|-------|------|
| 12-3     | BO020   | 12    | `averlo` | averlo | avere | VERB |

Va corretta così:

| token_id | speaker | tu_id | span     | form   | lemma    | upos     |
|----------|---------|-------|----------|--------|----------|----------|
| 12-3     | BO020   | 12    | `averlo` | averlo | avere+lo | AUX+PRON |
| 12-3a    | \_      | \_    | \_       | aver   | avere    | AUX      |
| 12-3b    | \_      | \_    | \_       | lo     | lo       | PRON     |

##### Esempio: divisione errata — rimuovere sotto-token {#_esempio_divisione_errata_rimuovere_sotto_token}

Il parser ha diviso `del` (*ho comprato del pane*) come preposizione articolata, ma è un articolo partitivo. La situazione nel file:

| token_id | speaker | tu_id | span  | form | lemma | upos    |
|----------|---------|-------|-------|------|-------|---------|
| 15-2     | BO020   | 15    | `del` | del  | di+il | ADP+DET |
| 15-2a    | \_      | \_    | \_    | di   | di    | ADP     |
| 15-2b    | \_      | \_    | \_    | il   | il    | DET     |

Elimina le righe `15-2a` e `15-2b` e completa la riga originale:

| token_id | speaker | tu_id | span  | form | lemma | upos |
|----------|---------|-------|-------|------|-------|------|
| 15-2     | BO020   | 15    | `del` | del  | del   | DET  |

### Errori nella trascrizione originale {#_errori_nella_trascrizione_originale}

Le colonne `span` e `form` in linea di principio non andrebbero toccate, perché rispecchiano la trascrizione originale. Tuttavia, se riascoltando l’audio individui un **errore di battitura** o una **tokenizzazione sbagliata**, puoi intervenire anche su queste colonne.

> **Note.**
>
> Ogni modifica a `span` o `form` verrà poi essere propagata al file sorgente del corpus in automatico tramite una patch. Vedi [Correzioni alla trascrizione](../contribute/lemmatization-patching.md). È importante fare particolare attenzione durante queste operazioni

#### Esempio: errore di battitura (*bibliotreche* → *biblioteche*) {#_esempio_errore_di_battitura_bibliotreche_biblioteche}

Il trascrittore ha scritto una parola in modo errato. Nel file trovi:

| token_id | speaker | tu_id | span           | form         | lemma      | upos |
|----------|---------|-------|----------------|--------------|------------|------|
| 22-3     | BO020   | 22    | `bibliotreche` | bibliotreche | biblioteca | NOUN |

Correggi `span` e `form`:

| token_id | speaker | tu_id | span          | form        | lemma      | upos |
|----------|---------|-------|---------------|-------------|------------|------|
| 22-3     | BO020   | 22    | `biblioteche` | biblioteche | biblioteca | NOUN |

#### Esempio: tokenizzazione errata — parole unite (*casamia* → *casa* + *mia*) {#_esempio_tokenizzazione_errata_parole_unite_casamia_casa_mia}

Il trascrittore ha unito due parole in un unico token. Nel file trovi:

| token_id | speaker | tu_id | span      | form    | lemma | upos |
|----------|---------|-------|-----------|---------|-------|------|
| 14-1     | BO020   | 14    | `casamia` | casamia | casa  | NOUN |

Sostituisci la riga con due righe. Per la seconda, usa il primo ID libero nell’unità:

| token_id | speaker | tu_id | span   | form | lemma | upos |
|----------|---------|-------|--------|------|-------|------|
| 14-1     | BO020   | 14    | `casa` | casa | casa  | NOUN |
| 14-2     | BO020   | 14    | `mia`  | mia  | mio   | ADJ  |

> **Note.**
>
> Se nell’unità esistono già token con ID `14-2`, `14-3` ecc., gli ID di quei token non vanno rinumerati: aggiungi solo la nuova riga con un ID non ancora usato (es. `14-1bis` oppure un ID numerico libero successivo all’ultimo esistente, es. `14-101`).

### Code switching e dialetto {#_code_switching_e_dialetto}

Lingua e dialetto si annotano nella colonna `code_variation` (non più in `jefferson_feats`).

Se nella conversazione compaiono parole in un’altra lingua (inglese, francese, spagnolo…):

- Lemmatizza secondo la lingua di quella parola (es. un verbo inglese va lemmatizzato all’infinito inglese).

- In `code_variation` aggiungi `Language=XXX` con il codice lingua ISO 639-3 (tre lettere minuscole):

| Lingua         | Codice         | Lingua        | Codice         |
|----------------|----------------|---------------|----------------|
| inglese        | `Language=eng` | latino        | `Language=lat` |
| spagnolo       | `Language=spa` | arabo         | `Language=ara` |
| francese       | `Language=fra` | portoghese    | `Language=por` |
| tedesco        | `Language=deu` | greco moderno | `Language=ell` |
| sanscrito      | `Language=san` | quechua       | `Language=que` |
| inglese antico | `Language=ang` |               |                |

- Non usare codici a due lettere (`en`, `fr`) né la vecchia chiave `Lang=`. Nella treebank il codice viene poi convertito in quello a due lettere richiesto da UD (`Lang=en`).

- Se la cella contiene già altri valori (`ContainsVariation=Yes`, `Code=Underspecified`: arrivano dalla trascrizione e non si toccano), aggiungi il nuovo in coda separandolo con `|`.

Se la parola è in dialetto:

- La colonna `lemma` resta `_`: il token dialettale non ha un lemma.

- In `code_variation` scrivi `Dialect=Yes` e, se lo conosci, il **corrispondente italiano** come `ItalianLemma=` (`taliò` → `ItalianLemma=guardare`, `supra` → `ItalianLemma=sopra`).

- Nei token divisi, il token intero e le righe `a`/`b` dialettali hanno lemma `_`, `Dialect=Yes` e il proprio `ItalianLemma` (sul token intero i lemmi uniti da `+`).

- Le forme italiane all’interno di un passo dialettale si annotano normalmente.

| token_id | span     | form   | lemma | upos | code_variation                     |
|----------|----------|--------|-------|------|------------------------------------|
| 269-5    | `spiava` | spiava | \_    | VERB | Dialect=Yes\|ItalianLemma=chiedere |
| 271-5    | `essiri` | essiri | \_    | AUX  | Dialect=Yes\|ItalianLemma=essere   |
| 252-0    | `iorno`  | iorno  | \_    | NOUN | Dialect=Yes                        |

## 6. Uso di GREW per i dubbi {#_6_uso_di_grew_per_i_dubbi}

GREW serve per:

- cercare **come casi simili sono annotati** in altri corpora UD;

- confrontare lemma e POS in contesti simili.

Link utili:

- [Interfaccia di ricerca](https://universal.grew.fr/):

- [Tutorial](https://universal.grew.fr/?corpus=UD_English-ParTUT@2.17), molto più ampio ed esteso di quanto sia utile per il task di lemmatizzazione

Per ora è sufficiente:

- cercare per [`form`](https://universal.grew.fr/?custom=696ca66f60adf)

- cercare per [`lemma`](https://universal.grew.fr/?custom=696ca683dcb40)

- cercare per [`upos`](https://universal.grew.fr/?custom=696ca6990b3b0)

- osservare esempi annotati correttamente

## 7. Buone pratiche {#_7_buone_pratiche}

- Sii **coerente**: stessi casi → stesse soluzioni

- Prendi note dei casi problematici ricorrenti

- Meglio **segnalare un dubbio** che introdurre un errore sistematico

- In caso di dubbio, tieni traccia del `token_id` in modo da ritrovare velocemente i punti da discutere
