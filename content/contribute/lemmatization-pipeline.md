---
title: "Pipeline: dal CSV lemmatizzato al modulo KIP"
order: 6
lang: it
---

Questa guida descrive, passo per passo, come portare una conversazione lemmatizzata (`wip/<modulo>/<codice>.csv`) nel repository del modulo, sul branch `dev`: correzioni alla trascrizione, lemma e UPOS, file `.eaf` e lineari. Gli esempi usano KIP e `BOA1002`; i comandi si lanciano dalla cartella `lemmatization-project/`, con i repository affiancati (`../tools`, `../moduli/KIP`). Il dettaglio delle patch è in [Lemmatization patching](lemmatization-patching.md).

> **Important.**
>
> Con `apply_patch.py` le modifiche vengono applicate **semanticamente** dal CSV al TSV su `dev` (in un solo comando o in due passaggi `--mode transcription` e `--mode pos`) e l’operazione è idempotente. Se comunque si interviene a mano sul TSV in un secondo momento, ritocchi successivi si committano sul TSV (e per riallineare `wip/` si può generare la review).

## 0. Controllare i `token_id` {#_0_controllare_i_token_id}

CSV e TSV sono accoppiati **solo** tramite `token_id`. Se un CSV usa una numerazione diversa, parole e annotazioni finiscono sui token sbagliati. `apply_patch.py`, `make_patch.py` e `wip2tsv.py` si fermano in questo caso (`token_ids do not match the tsv`). Per riallineare il CSV al TSV **prima dell’applicazione** (quello di `main`, per una conversazione non ancora portata su `dev`):

``` highlight
../tools/.venv/bin/python ../tools/realign_token_ids.py wip/KIP/BOA1002.csv ../moduli/KIP/tsv/BOA1002.vert.tsv          # controllo
../tools/.venv/bin/python ../tools/realign_token_ids.py wip/KIP/BOA1002.csv ../moduli/KIP/tsv/BOA1002.vert.tsv --write
```

Riscrive solo la colonna `token_id`, abbinando le parole di ogni unità per contenuto.

## 1. Anteprima, recap e file di review {#_1_generare_la_patch_e_il_file_di_review}

Per verificare cosa cambierebbe senza scrivere il TSV e produrre (opzionalmente) recap e foglio di revisione:

``` highlight
../tools/.venv/bin/python ../tools/apply_patch.py \
  wip/KIP/BOA1002.csv ../moduli/KIP/tsv/BOA1002.vert.tsv \
  --dry-run --recap patches/KIP/BOA1002.vert.tsv.recap.md --review patches/KIP/BOA1002.review.csv
```

Il percorso del TSV va passato esplicitamente: in alternativa si può usare `--batch wip/<modulo> ../moduli` per verificare o applicare un’intera cartella.

Con `--recap` e `--review` (o con `make_patch.py`), lo script scrive in `patches/KIP/`:

- `BOA1002.vert.tsv.recap.md`: elenco delle modifiche (`mod`/`del`/`agg`) e delle voci da verificare;

- `BOA1002.review.csv`: copia del CSV con due colonne in più, `merge` (`OK`, `WARN`, `FAIL`) e `note`, su cui fare l’eventuale revisione;

- `.review-base/BOA1002.csv`: istantanea del CSV al momento della generazione, usata con `--pull-review` per riportare le modifiche nel `wip/` (non toccarla).

## 2. Rivedere {#_2_rivedere}

Apri `BOA1002.review.csv` e controlla le righe con `WARN` o `FAIL` e le voci `[ ]` del recap. Tipicamente: forma non derivabile dallo span (`WARN`), token duplicati, `overlaps`/`prolongations` da sistemare.

Il review è l’unico posto in cui si lavora: si possono correggere celle (`span`, `form`, `lemma`, `upos`, …​) e anche aggiungere, togliere o spostare righe, unire token (`elle` + `due` → `elledue`) e creare righe `a`/`b` per i token multiparola. Con `--pull-review` (o rilanciando `make_patch.py`), lo script riporta tutto nel `wip/` (stampa `Riportate in <codice>.csv le modifiche …`) e rigenera recap e review.

> **Warning.**
>
> Non modificare lo stesso file contemporaneamente in `wip/` e nel review. Se il `wip/` è cambiato dopo la generazione del review **e** nel review hai cambiato le righe, le due versioni non si possono unire: lo script stampa `ERRORE … NON riportate` e non tocca né il review né il `wip/` (nessun lavoro va perso). In questo caso porta a mano le modifiche in un solo dei due file e rigenera il review. Se hai cambiato solo celle, le due versioni si uniscono cella per cella (se la stessa cella è cambiata in entrambi vince il `wip/` e viene segnalato un `CONFLITTO`).

Le righe con `FAIL` o `WARN` e le voci `[ ]` del recap indicano cosa guardare:

- `WARN`: forma non derivabile dallo span; `overlaps`/`prolongations` di un token eliminato da riassegnare a mano nel TSV dopo l’applicazione;

- `FAIL`: token_id duplicato nel CSV (da correggere); oppure conflitto di timestamp su un token eliminato (avviso, non blocca la patch: i timestamp del token eliminato si perdono).

Dopo ogni correzione rilancia il controllo in `--dry-run --recap … --review …` (o con `--pull-review` se hai editato il review) finché il recap indica **0 da verificare**. Se il recap segnala cose strane nei dati (es. un token duplicato dopo un’aggiunta, `rispetto a quel quel programma`), correggi il `wip/` e ricontrolla.

## 3. Applicare le correzioni alla trascrizione su `dev` {#_3_applicare_la_patch_su_dev}

Sul branch `dev` del modulo, applicare prima le correzioni alla trascrizione (il ricalcolo di `prolongations`, `pace`, `guesses` e `overlaps` sulle unità toccate avviene automaticamente):

``` highlight
cd ../moduli/KIP
git checkout dev && git pull
../../../tools/.venv/bin/python ../../tools/apply_patch.py \
  ../../lemmatization-project/wip/KIP/BOA1002.csv tsv/BOA1002.vert.tsv --mode transcription
git add tsv/BOA1002.vert.tsv
git commit -m "fix: transcription corrections from lemmatization of BOA1002"
```

Un commit per conversazione (oppure in batch con `--batch` su `--mode transcription`).

Se nel recap o nell’output ci sono `⚠️` / `WARN` (es. `overlaps` su token rimosso, o `unbalanced <>: pace not recomputed`), sistemale a mano nel TSV prima del commit. Se si vuole escludere il ricalcolo posizionale automatico, passare `--no-refresh-positions`.

## 4. Aggiungere lemma, UPOS e righe sintattiche {#_4_aggiungere_lemma_e_upos}

``` highlight
../tools/.venv/bin/python ../tools/apply_patch.py \
  wip/KIP/BOA1002.csv ../moduli/KIP/tsv/BOA1002.vert.tsv --mode pos
```

(In alternativa, saltando la divisione in due commit, `--mode both` è il default di `apply_patch.py` ed esegue passi 3 e 4 insieme. L’operazione è sempre idempotente.)

Lo script scrive `lemma`, `upos`, `NormForm=` (da `norm_form` o `jefferson_feats`), e per i token multiparola (`sulla` = `su` + `la`) lemma e UPOS delle parole uniti da `+` (`su+la`, `ADP+PRON`) più una riga `type=syntactic` per parola. Rifiuta di scrivere le PoS se TSV e CSV non concordano (`--force-pos` solo se sai perché).

``` highlight
git -C ../moduli/KIP add tsv/BOA1002.vert.tsv
git -C ../moduli/KIP commit -m "feat(tsv): lemma, upos and syntactic rows for BOA1002"
```

## 4bis. Ricalcolo manuale delle colonne di posizione (opzionale) {#_4bis_ricalcolare_le_colonne_di_posizione}

`apply_patch.py` esegue già `refresh_positions` sulle unità il cui `span` è cambiato (a meno che non venga passato `--no-refresh-positions`). Se dopo l’applicazione modifichi a mano uno `span` nel TSV (es. correggendo `WARN unbalanced <>`), puoi rilanciare `refresh_positions.py` manualmente confrontando con `main`:

``` highlight
git -C ../moduli/KIP show main:tsv/BOA1002.vert.tsv > /tmp/BOA1002.main.vert.tsv
../tools/.venv/bin/python ../tools/refresh_positions.py --module KIP /tmp/BOA1002.main.vert.tsv ../moduli/KIP/tsv/BOA1002.vert.tsv --write
```

Sono ricalcolate solo le unità modificate. Lo script elenca ciò che lascia invariato (parentesi non chiuse, forme corrette a mano, numeri di sovrapposizione che non tornano): va sistemato a mano. Poi si committa il TSV.

## 5. Rigenerare `.eaf` e file lineari {#_5_rigenerare_eaf_e_file_lineari}

Dalla cartella `tools/`, con il suo ambiente virtuale:

``` highlight
cd ../tools
.venv/bin/python sync.py --from-vert ../moduli/KIP/tsv/BOA1002.vert.tsv --audio-ext mp3
```

Questo riscrive `eaf/BOA1002.eaf`, `linear-enriched/BOA1002.txt` e `linear-orthographic/BOA1002.txt` (le righe `syntactic` sono ignorate). Gli avvisi `participant ??` sul rapporto di validazione sono già presenti e non dipendono da questo lavoro.

Controlla `git diff --stat` in `moduli/KIP`: le differenze devono corrispondere alle correzioni della patch (poche righe per conversazione). Se compaiono molte righe diverse, qualcosa non va (es. spazi inattesi dopo gli apostrofi).

``` highlight
cd ../moduli/KIP
git add eaf linear-enriched linear-orthographic
git commit -m "chore: regenerate eaf and linear files of BOA1002"
git push origin dev
```

## 6. Chiudere nel lemmatization-project {#_6_chiudere_nel_lemmatization_project}

- Committare i file `wip/` aggiornati (e l’eventuale cartella `patches/<modulo>/` se si tengono recap/review).

- Aggiornare `TODO.md` (conteggi e liste: è un’istantanea, non si aggiorna da solo).

## Riepilogo {#_riepilogo}

| Passo | Comando | Dove |
|----|----|----|
| 0 | `realign_token_ids.py wip/… ../moduli/KIP/tsv/… --write` | lemmatization-project |
| 1 | `apply_patch.py wip/… ../moduli/KIP/tsv/… --dry-run` (opz. `--recap` / `--review`) | lemmatization-project |
| 2 | revisione di `*.review.csv`, riporto con `--pull-review` se usato | lemmatization-project |
| 3 | `apply_patch.py … --mode transcription` + commit | lemmatization-project → moduli/KIP (`dev`) |
| 4 | `apply_patch.py … --mode pos` + commit *(oppure passo 3+4 insieme con `--mode both`)* | lemmatization-project → moduli/KIP (`dev`) |
| 5 | `sync.py --from-vert … --audio-ext mp3` + commit + push | tools → moduli/KIP |
| 6 | commit di `wip/` (ed eventuali recap/review), aggiornare `TODO.md` | lemmatization-project |
