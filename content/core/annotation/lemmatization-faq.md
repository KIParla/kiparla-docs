---
title: "Dubbi frequenti su lemmatizzazione e PoS Tagging"
order: 5
nav: false
lang: it
---

<details>
<summary>"caso mai" o "casomai"?</summary>

La trascrizione è `casomai`, il lemma `casomai` e la PoS `ADV`

</details>

<details>
<summary>"dopo di che" o "dopodiché"?</summary>

Teniamo i tre token separati, le rispettive PoS sono `ADP`, `ADP`, `PRON`

</details>

<details>
<summary>cosa fare nel caso di dialetto o altre lingue?</summary>

Il token dialettale **non ha lemma**: nella colonna `lemma` si scrive `_`. Nella colonna `code_variation` si mette `Dialect=Yes` e, se lo si conosce, il corrispettivo italiano come `ItalianLemma=`:

| form      | lemma | upos  | meta_label | code_variation                     |
|-----------|-------|-------|------------|------------------------------------|
| taliò     | \_    | VERB  | \_         | Dialect=Yes\|ItalianLemma=guardare |
| quanno    | \_    | SCONJ | \_         | Dialect=Yes\|ItalianLemma=quando   |
| moschettu | \_    | NOUN  | \_         | Dialect=Yes                        |

La `upos` resta quella della parola nel contesto. Se non sei sicuro del corrispettivo italiano, metti solo `Dialect=Yes` e segnala il `token_id`.

`Dialect=Yes` va messo solo sulle forme davvero dialettali: una forma italiana dentro un passo in dialetto (`pare`, `vidi`) si annota normalmente, con il suo lemma.

I verbi dialettali con clitico si dividono come in italiano. Il token intero ha lemma

e `ItalianLemma` con i lemmi uniti da `+`; la riga `a` dialettale ha lemma e il suo `ItalianLemma`; il clitico italiano ha il suo lemma normale:

| token_id | form       | lemma | upos      | code_variation                        |
|----------|------------|-------|-----------|---------------------------------------|
| 1016-3   | taliandolo | \_    | VERB+PRON | Dialect=Yes\|ItalianLemma=guardare+lo |
| 1016-3a  | taliando   | \_    | VERB      | Dialect=Yes\|ItalianLemma=guardare    |
| 1016-3b  | lo         | lo    | PRON      | \_                                    |

Se la colonna `code_variation` contiene già altri valori che vengono dalla trascrizione (`ContainsVariation=Yes`, `Code=Underspecified`), non si toccano: si aggiunge in coda, separando con `|`.

</details>

<details>
<summary>cosa fare nel caso di acronimi?</summary>

In trascrizione gli acronimi sono resi tramite lo spelling (`cienneerre`, `elledue`). I componenti dello spelling devono fare parte dello stesso token.

- `form` resta quella trascritta: `cienneerre`.

- `lemma` è la sigla in forma standard: `CNR`, `L2`, `PDF`.

- in `meta_label` si scrive `NormForm=` con la forma ortografica standard, quella che la treebank usa al posto dello spelling: `NormForm=cnr`, `NormForm=L2`, `NormForm=pdf`.

Nella treebank il token esce con forma `cnr` e la trascrizione originale in `OrigTranscription=cienneerre`. `NormForm` serve solo quando la forma trascritta è uno spelling: per `cfu`, `lim`, `ros` non va messo niente.

</details>

<details>
<summary>caso det/adj?</summary>

Usa il criterio morfologico: se la parola può flettere per genere/numero ed è usata in funzione attributiva o predicativa, è `ADJ`. Se introduce un nome e ne determina la referenza (articolo, dimostrativo…), è `DET`. In caso di dubbio, controlla il De Mauro per la categoria primaria.

I possessivi fanno eccezione: vedi la voce sui possessivi.

</details>

<details>
<summary>caso verb/adj?</summary>

Predicazione nominale: contesto ambiguo, guardiamo il contesto. I participi passati usati predicativamente (es. *è stanco*) sono tipicamente `ADJ`; quelli che formano i tempi composti (es. *ha mangiato*) restano `VERB`.

Quando il participio è `ADJ`, il lemma è il participio al maschile singolare, non l’infinito: `accentuata` → `accentuato`, `divise` → `diviso`, `sfatto` → `sfatto`. Lo stesso per i participi presenti: `costante` → `costante`. Con `VERB` il lemma resta l’infinito.

</details>

<details>
<summary>caso intj/conj?</summary>

Se la parola connette due frasi o sintagmi coordinandoli, è `CCONJ` o `SCONJ`. Se è un segnale puramente discorsivo senza funzione connettiva, è `INTJ`. Per i connettivi più frequenti (`cioè`, `quindi`, `però`, `comunque`, `insomma`…) la PoS è fissata nella voce sui connettivi; per gli altri verifica su GREW come sono annotati nei corpora UD italiani.

</details>

<details>
<summary>`fare` causativo (*ci fanno capire*, *lo fa tostare*)?</summary>

`fare` è sempre `VERB`, mai `AUX`, anche nelle costruzioni causative. Nelle forme con clitico: `farlo` = `fare+lo`, `VERB+PRON`.

</details>

<details>
<summary>`bisognare` (*bisogna verificare*)?</summary>

`bisognare` è `VERB`, mai `AUX`.

</details>

<details>
<summary>lemma dei superlativi (*altissima*, *benissimo*, *tantissimo*)?</summary>

Il lemma torna alla base: `altissima` → `alto`, `bravissimissima` → `bravo`, `benissimo` → `bene`, `tantissimo` → `tanto`, `rapidissimamente` → `rapidamente`.

</details>

<details>
<summary>lemma dei diminutivi (*disegnino*, *casette*, *sorellina*)?</summary>

Il diminutivo resta nel lemma, al singolare: `disegnino` → `disegnino`, `casette` → `casetta`, `tesserine` → `tesserina`, `sorellina` → `sorellina`. Negli aggettivi il lemma è il maschile: `piccolina` → `piccolino`.

</details>

<details>
<summary>titoli di opere (*Sister Act*, *Grey’s Anatomy*)?</summary>

Le parole del titolo hanno PoS `PROPN` e lemma con la maiuscola. Se il titolo è in un’altra lingua, in `code_variation` resta `Language=` (vedi la voce sul code switching).

</details>

<details>
<summary>sia sia sia che?</summary>

La costruzione correlativa *sia… sia* usa `CCONJ` per entrambi gli elementi. La costruzione *sia… che* usa `CCONJ` per *sia* e `CCONJ` per *che*.

</details>

<details>
<summary>sì/no?</summary>

`ADV`

</details>

<details>
<summary>ok / okay?</summary>

PoS `INTJ`, lemma sempre `ok`, anche quando la forma trascritta è `okay`.

</details>

<details>
<summary>possessivi (mio, tuo, suo, nostro, vostro, loro)?</summary>

Davanti o dopo il nome sono sempre `ADJ`, mai `DET`: *la mia casa*, *casa mia*, *i loro amici*. Usati da soli al posto del nome restano `PRON` (*il mio è più bello*). Il lemma è il maschile singolare: `mia`, `miei`, `mie` → `mio`.

</details>

<details>
<summary>lemma dei pronomi clitici?</summary>

Il lemma è uguale alla forma: `lo` → `lo`, `la` → `la`, `li` → `li`, `le` → `le`, `gli` → `gli`, `ne` → `ne`, `mi`, `ti`, `si`, `ci`, `vi`. Non si riportano al maschile singolare: `li` **non** ha lemma `lo`.

Due eccezioni:

- le forme in `-e` davanti a un altro clitico tornano alla forma in `-i`: `me lo` → `mi`, `te la` → `ti`, `se ne` → `si`, `ce l’ho` → `ci`, `ve lo` → `vi`, `glielo` → `gli` + `lo`;

- le forme elise prendono la forma piena: `m'` → `mi`, `t'` → `ti`, `s'` → `si`, `c'` → `ci`, `v'` → `vi`, `n'` → `ne`.

`me`, `te`, `sé` tonici (*a me*, *per te*) hanno lemma `me`, `te`, `sé`. Gli articoli non cambiano: `la`, `le`, `i`, `gli`, `l'` con PoS `DET` hanno lemma `il`.

</details>

<details>
<summary>femminili di professione (professoressa, attrice, studentessa)?</summary>

Il lemma è il femminile singolare, non il maschile: `professoressa` → `professoressa`, `attrici` → `attrice`, `studentesse` → `studentessa`, `relatrice`, `dottoressa`, `sindaca`, `cameriera`.

</details>

<details>
<summary>connettivi: `ADV` o `CCONJ`?</summary>

Per i connettivi più frequenti la PoS è fissa, non si decide caso per caso:

| PoS | Forme |
|----|----|
| `CCONJ` | `cioè`, `eppure`, `ma`, `o`, `oppure`, `ovvero`, `né` |
| `ADV` | `quindi`, `però`, `comunque`, `dunque`, `perciò`, `anzi`, `poi`, `allora`, `infatti`, `invece`, `insomma` |
| `SCONJ` | `mentre`, `perché`, `siccome`, `finché` |

Unica eccezione: `comunque` che introduce una subordinata (*comunque vada*) è `SCONJ`.

</details>

<details>
<summary>dai?</summary>

Anche se usato come segnale discorsivo, morfologicamente è la seconda persona singolare dell’imperativo di *dare*. Lemma: `dare`, POS: `VERB`.

</details>

<details>
<summary>madonna usato come esclamazione?</summary>

Lemma `Madonna`, POS `PROPN`, anche nelle esclamazioni e nelle forme troncate (`mado'`).

</details>

<details>
<summary>dio usato come esclamazione?</summary>

Come *madonna*: lemma `Dio`, POS `PROPN` (*oddio*, *dio mio*, *per l’amor di dio*). Resta `NOUN` con lemma `dio` solo quando è un nome comune (*un dio greco*, *gli dei*).

</details>

<details>
<summary>lemma di lui, lei, loro?</summary>

Il lemma è uguale alla forma: `lui` → `lui`, `lei` → `lei`, `loro` → `loro`. Non si riportano a `egli`/`essi`.

</details>

<details>
<summary>basta usato come segnale discorsivo?</summary>

Morfologicamente è la terza persona singolare del presente indicativo di *bastare*. Lemma: `bastare`, POS: `VERB`.

</details>

<details>
<summary>cosa fare con parole troncate / interruzioni?</summary>

Completa il lemma **solo** se la stessa base lessicale appare in prossimità (il parlante riprende e ripete la parola). Se il parlante cambia parola, usa lemma `x` e POS `X`. Non fare ipotesi semantiche.

</details>

<details>
<summary>cosa fare con le parole incomprensibili (XXX)?</summary>

Lemma: `x`, POS: `X`. Se riascoltando l’audio riesci a trascrivere la parola, puoi correggerla nella colonna `form`.

</details>

<details>
<summary>del come articolo partitivo (*ho comprato del pane*)?</summary>

Non è una preposizione articolata ma un determinante partitivo. Il parser lo divide spesso erroneamente in `di` + `il`: in quel caso elimina le due righe extra e annota la riga originale come lemma `del`, POS `DET`.

</details>

<details>
<summary>code switching: parola in inglese o altra lingua?</summary>

Lemmatizza secondo la lingua di quella parola. Nella colonna `code_variation` aggiungi `Language=` con il codice ISO 639-3 a tre lettere: `Language=eng`, `Language=spa`, `Language=fra`, `Language=deu`, `Language=lat`, `Language=ara` (lista completa nella [guida](lemmatization.md#_code_switching_e_dialetto)). Non usare i codici a due lettere (`en`, `es`, `fr`) né la vecchia chiave `Lang=`: la lingua non si scrive più in `jefferson_feats`, che contiene solo le feature prosodiche. Più valori nella stessa cella si separano con `|`, mai con lo spazio. Per il dialetto non si usa `Language=` ma `Dialect=Yes` (vedi sopra).

</details>

<details>
<summary>il lemma proposto dal parser non esiste (`predere`, `immagiare`, `dirare`)?</summary>

Il parser a volte inventa il lemma (`preso` → `predere`, `immagino` → `immagiare`, `ventotto` → `ventompere`) e, con il lemma, spesso sbaglia anche la PoS (`watson` → `eswatsere`, `AUX`). Va sempre corretto: il lemma deve essere una parola del dizionario (`prendere`, `immaginare`), e la PoS va ricontrollata (`ventotto` → `NUM`, `watson` → `Watson`, `PROPN`). Vale anche per i refusi nel lemma: `perchè` → `perché`, `cioé` → `cioè`, `vabbé` → `vabbè`. Se è la forma trascritta a contenere un refuso (`chimato`), il lemma è comunque quello corretto (`chiamare`); la forma si corregge solo riascoltando l’audio.

</details>

<details>
<summary>lemma del token intero e delle righe `a`/`b`?</summary>

Nei token divisi la riga del token intero porta i lemmi e le PoS delle righe `a`/`b`, uniti da `+` e nello stesso ordine: `eccolo` = `ecco+lo`, `ADV+PRON`; `sulla` = `su+il`, `ADP+DET`. Quando correggi una riga `a`/`b`, correggi anche la riga del token intero (e viceversa): le due devono sempre coincidere. Il clitico si lemmatizza come pronome, non come articolo: `diglielo` = `dire+gli+lo`, non `dire+il`.

Nelle righe `a`/`b`, `speaker`, `tu_id` e `span` sono sempre `_` (mai vuoti, mai `-`, mai copiati dal token intero). La `form` è il pezzo di parola così com’è nel token: `averlo` = `aver` + `lo` (non `avere`), `farcela` = `far` + `ce` + `la`.

</details>

<details>
<summary>parole incomprensibili lemmatizzate come numeri (`xxx` → `xventesimo`)?</summary>

Il parser scambia `x`, `xx`, `xxx` per numeri romani (`decimo`, `diciannovesimo`, `ventesimo`, `ADJ`). Sono parole incomprensibili: lemma `x`, PoS `X`. Lo stesso per le parole troncate di cui non si può ricostruire il lemma (`co~`, `~tegia`): lemma `x`, mai la forma con la tilde.

</details>

<details>
<summary>verbo con clitico non diviso (`farti`, `dammi`, `spiegami`, `eccola`)?</summary>

Va sempre diviso, anche all’imperativo e al gerundio: `farti` = `far` + `ti`, `spiegami` = `spiega` + `mi`, `ricordatevi` = `ricordate` + `vi`, `eccola` = `ecco` (`ADV`) + `la`. Con la consonante raddoppiata il verbo è la forma breve e il clitico quella normale: `dammi` = `da` + `mi`, `fallo` = `fa` + `lo`, `dimmelo` = `di` + `me` + `lo`. Anche `glielo`, `gliene` da soli si dividono: `glie` (lemma `gli`) + `lo`.

Attenzione alle forme uguali a un participio (`abituati`, `fidati`, `alzati`, `figurati`): si dividono solo se sono imperativi (*fidati di me*), non se sono participi (*ci siamo abituati*).

</details>

<details>
<summary>quali colonne deve avere il file di lavoro?</summary>

Tutti i CSV in `wip/` hanno le stesse undici colonne, in quest’ordine:

`token_id,speaker,tu_id,span,form,lemma,upos,meta_label,code_variation,jefferson_feats,space_after`

| Colonna | Cosa ci va |
|----|----|
| `meta_label` | `NormForm=` per le sigle (vedi la voce sugli acronimi); altrimenti `_` |
| `code_variation` | lingua e dialetto: `Language=eng`, `Dialect=Yes`, `ItalianLemma=…`, più i valori che arrivano dalla trascrizione (`ContainsVariation=Yes`, `Code=…`), che non si toccano |
| `jefferson_feats` | solo feature prosodiche (`Intonation`, `Volume`, `Truncated`…); di norma non si modifica |
| `space_after` | `SpaceAfter=No` oppure `_` |

Non vanno aggiunte né tolte colonne, e nessuna cella resta vuota: dove non c’è un valore si scrive `_`. Le vecchie colonne `unit` e `id` non esistono più.

</details>

<details>
<summary>nomi delle lettere (`elle`, `bi`, `ics`, `zeta`)?</summary>

Il lemma è il nome della lettera in minuscolo, uguale alla forma: `elle` → `elle`, `bi` → `bi`, `ics` → `ics`, `zeta` → `zeta`, `i` → `i`. PoS `NOUN`. Non si usa la lettera sola (`b`, `L`, `X`) né la maiuscola.

Le maiuscole restano per le sigle, che sono un unico token: `cigielle` → `CGIL`, `elledue` → `L2`, `pidieffe` → `PDF` (vedi la voce sugli acronimi).

</details>
