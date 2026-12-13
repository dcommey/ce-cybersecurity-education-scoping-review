# Independent verification status — stratified full-text duplicate audit completed

Status date: 2026-12-13

The locked protocol (v1.0, July 10, 2026) originally planned independent duplicate screening and extraction verification across the full corpus. During initial execution, the first author documented a single-reviewer deviation (`protocol/protocol_deviations_log.md`) for title/abstract screening and full-text exclusions.

During journal revision (November–December 2026), an independent second coder (Dr. Wei Wei, CSULB) completed a blinded full-text coding audit on a stratified random sample of 14 included studies (25.5% of $N = 55$, spanning `S0`–`S4`: 2 `S0`, 3 `S1`, 5 `S2`, 3 `S3`, 1 `S4`, excluding the worked calibration example `toe-frontera-rodriguez-2021`). Pre-adjudication agreement metrics are archived in `data/coder2_agreement_summary.csv`, and item-level adjudication resolutions across all 43 discrepancies are archived in `data/coder2_adjudication_worksheet.csv`.

Consensus adjudication adopted three substantive Coder 2 corrections into the 55-study extraction dataset:

1. `wos-001191023500047` (`C11`): reclassified `ce_relevance` from `hardware_oriented_transferable` to `explicit_ce_ece` (50%–62% CE majors reported in Sec. V, p. 3).
2. `cisse-hardware-hacking-2015` (`C06`): revised `assessment_categories` to `qualitative_feedback;self_report` (removing direct score codes because Sec. 4 reports focus groups and perceived-difficulty problem ranking without graded score data) and added reviewer-mapped `CE2016;CSEC2017` alongside explicit `ABET`.
3. `wos-000345757100028` (`C14`): upgraded `evidence_strength_level` from `S2` to `S3` (multi-institution project and survey outcomes across graduate courses at Virginia Tech and NYU Poly, Secs. V–VI, pp. 129–131).

Title/abstract screening and full-text exclusion decisions remain single-reviewer with logged verification of machine-assisted preliminary labels, and are disclosed as a partial duplicate-verification limitation.
