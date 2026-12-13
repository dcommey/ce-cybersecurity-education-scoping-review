# Cybersecurity Education for Computer Engineering: Data and Protocol

This repository archives the public protocol, screening decisions, extraction data, second-coder audit logs, synthesis tables, and validation code for *Cybersecurity Education for Computer Engineering: A Scoping Review of Hardware, Embedded, IoT, and Cyber-Physical Systems Teaching*.

## Review counts

- 168 unique records in the reconciled public inventory.
- 60 full texts sought (59 retrieved and assessed; 1 unavailable).
- 55 included studies with page-level or section-level evidence locators.
- 5 full-text exclusions with controlled exclusion reasons.
- 14 stratified included studies (25.5%) audited blindly by a second coder and resolved through consensus adjudication.

One reviewer screened title/abstract records and full-text exclusions using disclosed OpenAI Codex assistance. The first author verified every machine-generated label and passage against source records. The second author independently coded 14 stratified full texts across S0--S4, and both authors adjudicated all 43 discrepancies.

## Repository contents

- `protocol/`: Locked protocol v1.0, eligibility criteria, search strings, charting and synthesis plans, independent verification status, and the deviations log.
- `data/public_corpus.csv`: Bibliographic inventory without licensed abstracts or local file paths.
- `data/title_abstract_decisions.csv`: Final effective title and abstract screening decisions.
- `data/final_included_set_single_reviewer_2026-07-16.csv`: Frozen set of 55 included studies.
- `data/excluded_full_texts.csv`: Five excluded full texts with controlled exclusion reasons.
- `data/data_extraction_form.csv`: Audited 55-study extraction table with S0--S4 levels, assessment categories, explicit frameworks, and spine stages.
- `data/coder2_agreement_summary.csv`: Pre-adjudication agreement rates, Cohen's kappa, quadratic weighted kappa, and Jaccard similarity across 14 studies.
- `data/coder2_adjudication_worksheet.csv`: Consensus codes and rationales for all 43 pre-adjudication discrepancies.
- `data/synthesis_*.csv`: Derived competency, pedagogy, assessment, evidence-strength, framework-alignment, framework-split, and spine-coverage tables.
- `data/explicit_ce_sensitivity_table.csv`: Sensitivity comparison across all studies (55), explicit CE/ECE studies (36), and transfer studies (19).
- `data/search_log.csv` and `data/database_completion_status.csv`: Executed search strings, dates, hit counts, and platform export coverage.
- `data/learning_spine_traceability_2026-07-16.csv`: Representative page-located examples for the four learning-spine stages.
- `data/csec2017_knowledge_unit_visibility_2026-07-16.csv`: Post hoc CSEC2017 knowledge-unit visibility map.
- `data/venue_sensitivity_check_2026-07-16.csv`: Unexecuted venue-check template (`executed=no`).
- `supplementary/learning_spine_traceability.pdf`: Supplementary Table S1 with the full 55-study spine matrix and 32 representative examples.
- `scripts/validate_release.py`: Automated checks for record counts, identifiers, and public-only columns.

## Validate the release

Run the validation script from the repository root:

```bash
python3 scripts/validate_release.py
```

## Redistribution boundary

This release excludes copyrighted full texts, raw licensed database exports, licensed abstracts, local file paths, and access credentials. Readers can retrieve primary sources through the DOI and publisher links in `data/public_corpus.csv`.

## Citation

Use `CITATION.cff` to cite this dataset and the associated manuscript.
