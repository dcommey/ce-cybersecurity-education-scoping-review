# Screening Procedure

Deduplicate records by DOI first, then by normalized title, year, and first author, recording removed duplicates in `deduplication_log.csv`. The initial protocol planned duplicate screening across the full corpus, but the 2026-07-16 deviation used one reviewer (the first author) for title/abstract screening and full-text exclusions. Every exclusion carries one exclusion reason, and every included full text retains a page or section locator.

Machine-generated preliminary labels serve as triage aids only. Under the single-reviewer deviation, preliminary labels become screening decisions only after verification by the first author, with both labels preserved in the data files. Title/abstract screening and full-text exclusions remain single-reviewer; blinded duplicate coding and consensus adjudication cover 14 stratified included full texts (25.5%), as documented in `independent_verification_status.md`.
