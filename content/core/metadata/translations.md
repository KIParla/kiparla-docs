---
title: "English and Italian terms"
order: 5
---

KIParla metadata are recorded in English (see [Metadata](index.md)). The Italian terms are used where the metadata are shown in Italian, as in the [NoSketch Engine interface](https://kiparla.it/search/). This page lists the correspondences.

For the NoSketch corpora, the translations of values are defined in [`translations.tsv`](https://github.com/KIParla/KIParla-NoSketch-Data/blob/main/translations.tsv) and applied by `translate_metadata.py`; the Italian field names are the labels in the corpus registry files.

In the tables below, an asterisk (\*) marks a term that is not applied automatically.

## Field names {#fields}

### Conversations {#_conversations}

| English               | Italian                |
|-----------------------|------------------------|
| `code`                | Codice conversazione   |
| `type`                | Tipo di interazione    |
| `year`                | Anno di raccolta       |
| `duration`            | Durata                 |
| `participants`        | Partecipanti           |
| `participants-number` | Numero di partecipanti |
| `languages`           | Lingue                 |
| `collection-point`    | Luogo di raccolta      |
| `collection-region`   | Regione di raccolta    |
| `macro-region`        | Macroregione           |
| `community`           | Comunità               |

### Participants {#_participants}

| English                | Italian                    |
|------------------------|----------------------------|
| `code`                 | Codice partecipante        |
| `gender`               | Genere                     |
| `age-range`            | Età                        |
| `occupation`           | Occupazione                |
| `study-level`          | Titolo di studio           |
| `conversations`        | Conversazioni \*           |
| `birth-region`         | Regione di nascita         |
| `school-region`        | Regione di scolarizzazione |
| `L1`                   | L1                         |
| `age-of-arrival-italy` | Età di arrivo in Italia    |
| `years-in-italy`       | Anni in Italia             |

## Occupation {#occupation}

The Italian labels are compact forms of the names of the [ISTAT](https://professioni.istat.it/) occupational categories, given in full in the last column. `studenti`, `pensionati` and `disoccupati` correspond to level `0`, added for KIParla.

| English | Italian | ISTAT category |
|----|----|----|
| `0-Students` | studenti | — |
| `0-Retired` | pensionati | — |
| `0-Unemployed` | disoccupati | — |
| `1-Managers` | imprenditori-dirigenti | Legislatori, imprenditori e alta dirigenza |
| `2-Professionals` | professioni-intellettuali | Professioni intellettuali, scientifiche e di elevata specializzazione |
| `3-Technicians` | professioni-tecniche | Professioni tecniche |
| `4-Clerical-Workers` | professioni-esecutive | Professioni esecutive nel lavoro d’ufficio |
| `5-Service-Workers` | commercio-servizi | Professioni qualificate nelle attività commerciali e nei servizi |
| `6-Craft-Workers` | artigianato-agricoltura | Artigiani, operai specializzati e agricoltori |
| `7-Plant-Operators` | operai | Conduttori di impianti, operai di macchinari fissi e mobili e conducenti di veicoli |
| `8-Elementary` | professioni-non-qualificate | Professioni non qualificate |
| `9-Armed-Forces` | forze-armate | Forze armate |

## Study level {#study-level}

| English                        | Italian                       |
|--------------------------------|-------------------------------|
| `primary-school`               | licenza-elementare            |
| `middle-school`                | licenza-media                 |
| `liceo-diploma`                | diploma-liceale               |
| `technical-vocational-diploma` | diploma-tecnico-professionale |
| `university-degree-ongoing`    | laurea-in-corso               |
| `university-degree`            | laurea                        |
| `phd`                          | dottorato-di-ricerca          |
| `foreign-diploma`              | titolo-estero                 |

## Conversation type {#type}

| English                           | Italian                    |
|-----------------------------------|----------------------------|
| `exam`                            | esame                      |
| `lecture`                         | lezione                    |
| `office-hours`                    | ricevimento                |
| `free-conversation`               | conversazione-libera       |
| `semistructured-interview`        | intervista-semistrutturata |
| `:meal` (subtype)                 | :pasto                     |
| `:linguistic-biography` (subtype) | :biografia-linguistica     |

## Other values {#_other_values}

| Field | English | Italian |
|----|----|----|
| any | `N/A` | N/A |
| `gender` | `F`, `M` | F, M |
| `languages`, `L1` | `italian` | italiano |
| `languages`, `L1` | `dialect` | dialetto |
| `languages`, `L1` | `other` | altro |
| `macro-region` | `north`, `centre`, `south` | nord, centro, sud |
| `community` | `moroccan` | marocchina |
| `community` | `bengali` | bengalese |
| `community` | `chinese` | cinese |
| `community` | `ukrainian` | ucraina |
| `community` | `romanian` | romena |
| `community` | `peruvian` | peruviana |
| `birth-region`, `school-region` | `estero` | estero |
| `years-in-italy` | `discontinuous` | discontinuo |

Age bands (`21-25`, `over85`, …​) and the names of Italian regions are the same in both languages.

## Languages in `L1` {#l1-languages}

Languages specified after `other:` (see [Qualified values](index.md#qualified-values)). A qualified value is translated part by part: `italian;other:arabic` becomes `italiano;altro:arabo`.

| English                  | Italian          |
|--------------------------|------------------|
| `other:albanian`         | albanese         |
| `other:arabic`           | arabo            |
| `other:bengali`          | bengalese        |
| `other:berber`           | berbero          |
| `other:french`           | francese         |
| `other:hindi`            | hindi            |
| `other:hungarian`        | ungherese        |
| `other:korean`           | coreano          |
| `other:lebanese-arabic`  | arabo-libanese   |
| `other:mandarin-chinese` | cinese-mandarino |
| `other:moldovan`         | moldavo          |
| `other:polish`           | polacco          |
| `other:romanian`         | romeno           |
| `other:russian`          | russo            |
| `other:sinitic`          | lingua-sinitica  |
| `other:spanish`          | spagnolo         |
| `other:ukrainian`        | ucraino          |
| `other:urdu`             | urdu             |
