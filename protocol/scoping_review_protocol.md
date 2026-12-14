# Operational Scoping Review Protocol

**Version:** 1.0 (locked 2026-07-10) · **Status:** locked for the documented interim execution

## Objective and PCC

This review maps how cybersecurity is integrated into computer engineering education and how published teaching practices align with curriculum and workforce expectations. **Population:** postsecondary CE students and defensibly adjacent ECE/CS/cybersecurity learners. **Concept:** cybersecurity competencies, topics, and teaching/assessment practices. **Context:** undergraduate CE and closely related programs, with explicit attention to embedded, firmware, hardware, IoT, CPS, and secure-system design.

The four questions appear in [research_questions_and_scope.md](research_questions_and_scope.md). The review is a mapping exercise, not an effectiveness review or an audit of every university curriculum.

## Design and reporting

Methods follow JBI scoping-review guidance (Peters et al., 2020, DOI: 10.11124/JBIES-20-00167) and reporting will use PRISMA-ScR (Tricco et al., 2018, DOI: 10.7326/M18-0850). Archive this protocol (e.g., OSF/Zenodo) before executing searches; record any change in `protocol_deviations_log.md`. PROSPERO is not assumed to accept this scoping-review protocol.

## Sources and discovery

Planned databases and syntax are operationalized in `database_search_strings.md`. Search results, exports, and dates will be recorded in `data/search_log.csv`. Backward/forward citation chasing is supplementary and logged. Authoritative frameworks are identified separately and never contribute to primary-study counts.

## Eligibility, selection, and charting

Eligibility criteria, controlled exclusions, selection process, and charting fields are in the companion protocol files. The locked protocol originally planned independent assessment by a second reviewer across the full corpus. A dated protocol deviation adopted single-reviewer title/abstract screening and full-text exclusions with machine-assisted verification, later supplemented by a blinded, adjudicated 14-study (25.5%) second-coder full-text audit (see `protocol_deviations_log.md` and `independent_verification_status.md`). Full-text extraction retains a source locator for substantive claims. No raw human-subject data are collected or re-analyzed; published reports and public documents are the only data.

## Synthesis and limitations

The planned outputs are a CE-topic map, competency map, instructional-practice matrix, framework-alignment matrix, evidence-characterization table, and PRISMA-style flow. The final operational flow reconciles retained Web of Science, IEEE Xplore, ACM Digital Library, ERIC, Compendex, and nonzero ScienceDirect exports with the pre-protocol inventory and supplementary discovery. It remains a reconciliation flow rather than a claim of exhaustive conventional database capture because the legacy inventory lacks full query-level provenance, Scopus was unavailable, and the final strings favored precision. Limitations cover database access, language, indexing, publication bias, variable reporting, and the distinction between CE-specific and adjacent evidence.

## Locked operational rules

The date range is unrestricted through 2026-07-10; English-language records are eligible. Primary evidence is peer-reviewed postsecondary teaching/curriculum evidence. Frameworks remain a distinct comparison corpus. Public artifacts are separately labeled and never pooled with primary studies. A conference paper and later journal extension are linked and the most complete peer-reviewed report is extracted; preprint-to-published duplicates are collapsed. Abstract-only records can be retained as `uncertain_retrieve_full_text` but cannot support detailed extraction or final inclusion. Inaccessible full texts are retained in the retrieval log and excluded from the final primary synthesis as `full_text_unavailable`.
