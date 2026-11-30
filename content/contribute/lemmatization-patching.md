---
title: "Correzioni alla trascrizione originale: generare e applicare patch"
order: 5
lang: it
---

Durante il lavoro di lemmatizzazione può capitare di individuare errori nella trascrizione originale (forme errate, notazione Jefferson scorretta, tokenizzazione sbagliata). Questa guida descrive il workflow per riportare tali correzioni automaticamente nel file sorgente del corpus, senza interrompere il lavoro di lemmatizzazione.

## Concetto generale {#_concetto_generale}

Il file di lavoro (`.csv` nella cartella `wip/`) è l’unico punto in cui si modificano i dati durante la lemmatizzazione.

Con lo script `apply_patch.py`, le correzioni e le annotazioni vengono applicate **semanticamente e direttamente** sul file `.vert.tsv` nel branch `dev` del modulo corrispondente, invece di passare da file `.patch` unificati dipendenti dal formato e dalle 22 colonne esatte del TSV:

- i token sono abbinati tramite `token_id` (lavora su qualsiasi schema TSV, v1 o v2);

- vengono aggiornate solo le colonne di competenza (`span`, `form`, `lemma`, `upos`, righe `syntactic`, `NormForm=`) e, sulle sole unità modificate, ricalcolate le feature posizionali (`prolongations`, `pace`, `guesses`, `overlaps`);

- l’operazione è idempotente: rilanciare `apply_patch.py` sullo stesso TSV aggiornato non produce altre modifiche;

- chi lavora su `wip/` prosegue in autonomia senza bloccarsi su conflitti di contesto o aggiornamenti di formato del corpus.

Se serve comunque generare una vista di revisione o un recap testuale, `apply_patch.py` supporta `--dry-run`, `--recap` e `--review` / `--pull-review` (e resta disponibile `make_patch.py` per ispezionare un diff statico).

## Struttura delle cartelle {#_struttura_delle_cartelle}

``` highlight
tools/
└── apply_patch.py               ← script principale (applica CSV → .vert.tsv)
lemmatization-project/
├── wip/
│   └── KIP/
│       └── BOA1007.csv          ← file di lavoro con lemma/upos + correzioni
└── patches/                     ← (opzionale) recap/review o diff di ispezione
```

## Cosa si può correggere nel CSV {#_cosa_si_può_correggere_nel_csv}

Nel file di lavoro `.csv` le seguenti colonne vengono propagate nel `.vert.tsv`:

| Colonna | Descrizione |
|----|----|
| `span` | La forma trascritta in notazione Jefferson (es. `[s:ì].` al posto di `[ssì].`) |
| `form` | La forma ortografica normalizzata (es. `sostituire` al posto di `sostiuire`) |
| `lemma`, `upos`, `norm_form` / `jefferson_feats` | Annotazione morfosintattica, forme normalizzate (`NormForm=`) e righe sintattiche (`syntactic`): vedi [Modalità di applicazione](#lemma-upos). |

### Modifiche strutturali: unire token {#_modifiche_strutturali_unire_token}

Se durante la lemmatizzazione si stabilisce che due token vanno uniti (es. `elle` + `due.` → `elledue.`), è sufficiente:

1.  Nel CSV, eliminare la riga del secondo token e aggiornare `span` e `form` del primo.

2.  Lo script rileva automaticamente l’assenza del secondo token nel CSV e lo elimina dal TSV di destinazione.

3.  Il timestamp `End=` del token eliminato viene trasferito automaticamente al token risultante, e le colonne posizionali (`prolongations`, `pace`, `guesses`, `overlaps`) dell’unità vengono ricalcolate in automatico (salvo `--no-refresh-positions`).

> **Tip.**
>
> Passando `--recap <file.recap.md>`, lo script produce un riepilogo dettagliato con eventuali avvisi `⚠️` su `overlaps` o `prolongations` dei token rimossi da verificare manualmente.

## Anteprima e report di controllo (`--dry-run` e `--report`) {#_generare_la_patch}

Lo script `apply_patch.py` si trova nella cartella `tools/` del progetto KIParla (usa l’ambiente virtuale `tools/.venv`).

Il ciclo standard consiste nel generare prima un **report di controllo in `--dry-run`**, correggere le anomalie nei file `wip/*.csv`, e ripetere finché restano **solo modifiche applicabili automaticamente** (`0` voci da verificare):

``` highlight
# Su tutto un modulo (es. KIPasti), con recap per singolo file e log completo
../tools/.venv/bin/python ../tools/apply_patch.py \
  --batch wip/KIPasti ../moduli --dry-run \
  --report patches/KIPasti/check-recap.md --per-file \
  --report-tsv patches/KIPasti/check-items.tsv \
  --applied-report patches/KIPasti/applied-recap.md

# Oppure su una singola conversazione
../tools/.venv/bin/python ../tools/apply_patch.py \
  wip/KIP/BOA1007.csv ../moduli/KIP/tsv/BOA1007.vert.tsv \
  --dry-run --report patches/KIP/BOA1007.md
```

I link interni a `lemmatization-project` sono relativi (es. `../../wip/<modulo>/<CODICE>.csv#L…`), mentre quelli ai `.vert.tsv` esterni puntano al permalink GitHub del commit corrente su `moduli/<modulo>`:

- il report raggruppa in cima **solo ciò che richiede controllo** per tipo di azione (`Errors`, `Positional & Jefferson syntax warnings`, `Timestamp conflicts`, `Deleted token features`, `Form not derivable from span` — ignorando automaticamente le anonimizzazioni `@nome*` → `[TOWN_NAME]`/`[PLACE_NAME]`), con il contesto prima/dopo dell’unità e il link diretto alla riga `[<CODICE>.csv#L…]` da modificare;
- con `--per-file` (o `--per-file-dir`) viene creato anche un file `<CODICE>.md` dedicato a ciascuna conversazione (con i suoi eventuali controlli e tutte le modifiche automatiche di quel file), utile per rivedere e applicare **un file alla volta**;
- le voci marcate `[wip_csv]` (`form` non derivabile dallo `span`, parentesi `<>` o `[]` non bilanciate nello `span`, errori di `token_id`/unità) si correggono **in `wip/<modulo>/<codice>.csv`**, poi si rilancia `--dry-run --report` finché scompaiono;
- eventuali voci marcate `[tsv_after_apply]` (es. rari conflitti `❌ Begin/End` o indici `overlaps` tra turni) si controllano nel `.vert.tsv` **dopo** l’applicazione su `dev`;
- in fondo a `check-recap.md` compare la sezione **Spot-check sample of auto-applied edits** (`--sample N`, default `5` esempi stratificati per categoria, più i pattern più frequenti) e, con `--applied-report`, il riepilogo completo (`applied-recap.md`).

*(Restano disponibili anche `--recap` e `--review` / `--pull-review` per generare il vecchio riepilogo per singolo file e il foglio `.review.csv`.)*

## Modalità di applicazione: `both`, `transcription`, `pos` {#lemma-upos}

Oltre a `span` e `form`, lo script trasferisce `lemma`, `upos`, `NormForm=` (da `norm_form` o `jefferson_feats`) e le righe sintattiche dei token composti (`5-7a`, `5-7b`, con `type` `syntactic`), usando `--mode`:

| Modalità | Cosa fa sul TSV di destinazione |
|---|---|
| `--mode both` *(predefinito)* | Applica le correzioni alla trascrizione, ricalcola `prolongations`/`pace`/`guesses`/`overlaps` sulle unità toccate e scrive `lemma`, `upos`, `NormForm=` e righe sintattiche in un solo passaggio. |
| `--mode transcription` | Applica solo le modifiche alla trascrizione e ricalcola le colonne posizionali (utile per fare un primo commit separato su `dev`). |
| `--mode pos` | Scrive solo `lemma`, `upos`, `NormForm=` e righe sintattiche (equivalente a `wip2tsv.py`, utile per il secondo commit separato su `dev`). |

> **Note.**
>
> `apply_patch.py` verifica l’allineamento dei `token_id` e delle unità con il TSV prima di scrivere (per unità diverse si può usare `--allow-unit-mismatch`, per forzare le PoS `--force-pos`; `--no-refresh-positions` salta il ricalcolo posizionale).

## Leggere il recap {#_leggere_il_recap}

Se viene generato un file `.recap.md` (con `--recap` o con `make_patch.py`), ogni voce indica cosa è successo ai token eliminati o aggiunti:

| Marcatore | Significato |
|----|----|
| ✅ auto-transferred | Il timestamp `Begin=` o `End=` del token rimosso è stato trasferito automaticamente al token adiacente. |
| ⚠️ manual check needed | Una colonna come `overlaps` o `prolongations` del token rimosso conteneva un valore non vuoto. Va verificato manualmente dopo l’applicazione. |
| ❌ conflict | Si è verificato un conflitto nel trasferimento dei timestamp. Richiede intervento manuale. |
| **ADD** | Un token presente nel CSV non esisteva nel TSV. `apply_patch.py` inserisce il token direttamente nel TSV con nuovo `token_id` e allinea `Begin`/`End` se disponibili; con `make_patch.py` invece l’inserimento va fatto a mano. |

## Verificare e applicare su `dev` {#_applicare_la_patch}

Controllare prima in `--dry-run`, poi applicare sul branch `dev` del modulo (in un solo passaggio o in due commit separati `transcription` + `pos`):

``` highlight
git -C ../moduli/KIP checkout dev && git -C ../moduli/KIP pull

# Opzione A: due commit separati (trascrizione, poi lemma/upos)
../tools/.venv/bin/python ../tools/apply_patch.py \
  wip/KIP/BOA1007.csv ../moduli/KIP/tsv/BOA1007.vert.tsv --mode transcription
git -C ../moduli/KIP commit -am "fix(tsv): lemmatization-project review of BOA1007 (transcription, spans and features)"

../tools/.venv/bin/python ../tools/apply_patch.py \
  wip/KIP/BOA1007.csv ../moduli/KIP/tsv/BOA1007.vert.tsv --mode pos
git -C ../moduli/KIP commit -am "feat(tsv): lemma, upos and syntactic rows for BOA1007"

# Opzione B: un solo passaggio (--mode both, default)
../tools/.venv/bin/python ../tools/apply_patch.py \
  wip/KIP/BOA1007.csv ../moduli/KIP/tsv/BOA1007.vert.tsv
```

Se c’erano voci con `⚠️` nel recap o `WARN` sul terminale (es. parentesi `<>` non bilanciate che bloccano il ricalcolo di `pace`), controlla e sistema nel TSV prima del commit. Per l’integrazione completa con `sync.py --from-vert`, vedi [Lemmatization pipeline](lemmatization-pipeline.md).
