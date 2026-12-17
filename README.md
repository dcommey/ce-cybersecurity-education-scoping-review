# Cybersecurity Education for Computer Engineering: Data and Protocol

This repository stores the review protocol, screening decisions, extracted study data, second-coder audit logs, summary tables, and validation code for *Cybersecurity Education for Computer Engineering: A Scoping Review of Hardware, Embedded, IoT, and Cyber-Physical Systems Teaching*.

## Review counts

- 168 unique records after deduplication.
- 60 full texts sought (1 unavailable under institutional access; 59 retrieved and assessed).
- 4 full texts excluded after assessment.
- 55 included studies with full-text page or section locators.
- 14 stratified included studies (25.5%) coded blindly by the second author, with all 43 discrepancies resolved by consensus.

The first author screened title/abstract records and full-text exclusions with OpenAI Codex assistance and verified every machine-generated label and passage against source records. The second author independently coded 14 stratified full texts across S0--S4, and both authors adjudicated all 43 discrepancies.

## Repository contents

- `protocol/`: Review protocol v1.0, eligibility criteria, database search strings, charting and synthesis plans, independent verification status, and protocol deviations.
- `data/public_corpus.csv`: Public bibliographic list without licensed abstracts or local file paths.
- `data/title_abstract_decisions.csv`: Final title and abstract screening decisions.
- `data/final_included_set_single_reviewer_2026-07-16.csv`: Final list of 55 included studies.
- `data/excluded_full_texts.csv`: Five full-text records not included (1 not retrieved and 4 excluded after assessment), with exclusion reasons.
- `data/data_extraction_form.csv`: Verified 55-study extraction table with S0--S4 levels, assessment categories, explicit frameworks, and learning-spine stages.
- `data/coder2_agreement_summary.csv`: Pre-adjudication agreement, Cohen's kappa, quadratic weighted kappa, and Jaccard similarity across 14 studies.
- `data/coder2_adjudication_worksheet.csv`: Consensus codes and reasons for all 43 pre-adjudication discrepancies.
- `data/synthesis_*.csv`: Summary tables for CE domains, pedagogy, assessment, evaluation design, framework alignment, explicit vs. reviewer-applied frameworks, and learning-spine coverage.
- `data/explicit_ce_sensitivity_table.csv`: Sensitivity comparison across all studies (55), explicit CE/ECE studies (35), and transfer studies (20).
- `data/search_log.csv` and `data/database_completion_status.csv`: Search strings, dates, hit counts, and export status by database.
- `data/learning_spine_traceability_2026-07-16.csv`: Representative page-located examples for the four learning-spine stages.
- `data/csec2017_knowledge_unit_visibility_2026-07-16.csv`: CSEC2017 knowledge-unit counts across the 55 studies.
- `data/venue_sensitivity_check_2026-07-16.csv`: Unexecuted venue-check template (`executed=no`).
- `supplementary/learning_spine_traceability.pdf`: Supplementary Table S1 with full 55-study spine coding and 32 page-located examples.
- `scripts/validate_release.py`: Validation script for record counts, identifiers, and public-only columns.

## Validate the release

Run the validation script from the repository root:

```bash
python3 scripts/validate_release.py
```

## Redistribution boundary

This repository excludes copyrighted full texts, raw licensed exports, licensed abstracts, local file paths, and credentials. Retrieve primary studies through the DOI and publisher links in `data/public_corpus.csv`.

## Citation

Use `CITATION.cff` to cite this dataset and the associated paper.
