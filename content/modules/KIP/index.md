---
title: KIP
order: 0
---

{{ module_summary }}

## About the data {#about}

The KIP corpus consists of spoken data collected at the Universities of Bologna and Turin between 2016
and 2019: lessons, exams, office hours, semi-structured interviews and free conversations among students,
involving university students and professors from various regions of Italy.

It was compiled within the LEAdhoC project (*Linguistic Expression of Ad Hoc Categories*), funded by the
Italian Ministry of Education, University and Research (MIUR) under the SIR 2016 call.

## Balance {#balance}

How the data of this module are distributed over its metadata.

{{ module_balance }}

## Metadata {#metadata}

Besides the [core fields](../../core/metadata/index.md), this module uses:

{{ module_metadata }}

* All participants with occupation `2-Professionals` are university professors (ISTAT category 2.6.1).
* `study-level` is derived from `occupation`: `phd` for `2-Professionals`, `university-degree-ongoing` for `0-Students` (`N/A` when `occupation` is `N/A`).

## Data checks {#checks}

{{ module_checks }}

## How to cite {#cite}

{{ module_citation }}

In your data statement or appendix, please also reference the version (release tag) of the
repository you used.
