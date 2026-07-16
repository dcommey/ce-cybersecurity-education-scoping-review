# Cybersecurity Education for Computer Engineering: Data and Protocol

This repository contains the public protocol, screening decisions, extraction data, synthesis tables, and validation materials supporting the scoping review *Cybersecurity Education for Computer Engineering: A Scoping Review of Hardware, Embedded, IoT, and Cyber-Physical Systems Teaching*.

## Frozen review state

- 149 unique records in the reconciled public inventory
- 52 full texts assessed
- 48 included studies
- 4 full-text exclusions with controlled reasons
- 48 extraction rows with page- or section-level evidence locators

The review used a documented single-reviewer, machine-assisted process. OpenAI Codex supported record organization, preliminary candidate labeling, passage identification, consistency checks, and drafting. The author made and accepted all final screening, extraction, coding, synthesis, and interpretive decisions. The protocol deviation and resulting limitations are reported explicitly.

## Repository contents

- `protocol/`: locked protocol v1.0, eligibility criteria, search strategy, charting and synthesis plans, and the dated deviation record
- `data/public_corpus.csv`: bibliographic inventory without licensed abstracts or local paths
- `data/title_abstract_decisions.csv`: final effective title/abstract dispositions
- `data/final_included_set_single_reviewer_2026-07-16.csv`: frozen included set
- `data/excluded_full_texts.csv`: controlled full-text exclusions
- `data/data_extraction_form.csv`: source-clean extraction data and evidence locators
- `data/synthesis_*.csv`: derived competency, pedagogy, assessment, evidence-strength, and framework-alignment tables
- `data/search_log.csv` and `data/database_completion_status.csv`: executed-search and coverage documentation
- `scripts/validate_release.py`: count, identifier, and public-column checks

Run the release validator from the repository root:

```bash
python3 scripts/validate_release.py
```

## Redistribution boundary

Downloaded articles, licensed database exports, abstracts obtained through licensed indexes, local file paths, and access credentials are not included. Bibliographic links and evidence locators are supplied so readers can retrieve sources through lawful channels.

## Citation

See `CITATION.cff`. A versioned archival DOI can be added after manuscript acceptance or when a stable release is deposited with Zenodo.
