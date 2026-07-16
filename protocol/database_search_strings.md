# Database Search Strings

## Search design

The search is **education-centered**. A record must match an explicit cybersecurity/security education, curriculum, or teaching phrase and a computer-engineering program or CE-relevant systems domain. Broad technical terms such as `hardware`, `IoT`, or `cyber-physical` never stand alone as the education concept.

Two complementary searches are used where the platform permits:

- **A — named CE/ECE programs:** cybersecurity education or curriculum combined with computer engineering or electrical and computer engineering.
- **B — CE-relevant security education:** cybersecurity/security education, curriculum, or teaching combined with a security-specific systems phrase: hardware security, embedded security, IoT security, CPS security, cyber-physical systems security, or firmware security. Plain `engineering education`, `embedded systems`, `IoT`, `cyber-physical systems`, and `firmware` are excluded because calibration searches showed that they retrieve large volumes of non-security engineering-education records.

No date restriction is applied. Limit to English-language journal articles and conference papers where the interface supports those filters. Record every actual date, result count, query modification, and export filename in `data/search_log.csv`.

## IEEE Xplore

Use Advanced Search with **two separate rows**. Put the education phrase block in row 1 and the program/domain block in row 2, select **Abstract** for both rows, and retain `AND` between the rows. Do not paste the complete parenthesized expression into one field: IEEE automatically injects field labels before every OR term and the resulting nested syntax can return zero records.

### IEEE-A

```text
("cybersecurity education" OR "cyber security education" OR "security education" OR "cybersecurity curriculum" OR "security curriculum") AND ("computer engineering" OR "electrical and computer engineering" OR "electrical engineering")
```

### IEEE-B

```text
("cybersecurity education" OR "cyber security education" OR "security education" OR "cybersecurity curriculum" OR "security curriculum" OR "cybersecurity teaching" OR "security teaching") AND ("hardware security" OR "embedded security" OR "IoT security" OR "cyber-physical systems security" OR "CPS security" OR "firmware security")
```

## ACM Digital Library

Use the same two plain Boolean expressions as IEEE-A and IEEE-B in the ACM Digital Library search. The public Basic Edition searches the **ACM Full-Text Collection**, and ACM article full text can be read without a subscription. However, Advanced Search, search-within, binder, and complete bulk-export functions may remain Premium features. Record Basic Edition result counts as full-text-search counts, not title/abstract index counts. If a complete reproducible export is unavailable, do not reconstruct the full result set manually.

## Scopus

### Scopus-A

```text
TITLE-ABS-KEY(("cybersecurity education" OR "cyber security education" OR "security education" OR "cybersecurity curriculum" OR "security curriculum") AND ("computer engineering" OR "electrical and computer engineering" OR "electrical engineering"))
```

### Scopus-B

```text
TITLE-ABS-KEY(("cybersecurity education" OR "cyber security education" OR "security education" OR "cybersecurity curriculum" OR "security curriculum" OR "cybersecurity teaching" OR "security teaching") AND ("hardware security" OR "embedded security" OR "IoT security" OR "cyber-physical systems security" OR "CPS security" OR "firmware security"))
```

## Web of Science Core Collection

### WoS-A

```text
TS=(("cybersecurity education" OR "cyber security education" OR "security education" OR "cybersecurity curriculum" OR "security curriculum") AND ("computer engineering" OR "electrical and computer engineering" OR "electrical engineering"))
```

### WoS-B

```text
TS=(("cybersecurity education" OR "cyber security education" OR "security education" OR "cybersecurity curriculum" OR "security curriculum" OR "cybersecurity teaching" OR "security teaching") AND ("hardware security" OR "embedded security" OR "IoT security" OR "cyber-physical systems security" OR "CPS security" OR "firmware security"))
```

## ERIC

Use Advanced Search and apply Postsecondary Education and Peer Reviewed filters.

### ERIC-A

```text
("cybersecurity education" OR "cyber security education" OR "security education" OR "cybersecurity curriculum" OR "security curriculum") AND ("computer engineering" OR "electrical and computer engineering" OR "electrical engineering")
```

### ERIC-B

```text
("cybersecurity education" OR "cyber security education" OR "security education" OR "cybersecurity curriculum" OR "security curriculum" OR "cybersecurity teaching" OR "security teaching") AND ("hardware security" OR "embedded security" OR "IoT security" OR "cyber-physical systems security" OR "CPS security" OR "firmware security")
```

## Engineering Village / Compendex

Select Compendex and use Expert Search. `WN KY` searches subject, title, abstract, controlled terms, and uncontrolled terms.

### Compendex-A

```text
(("cybersecurity education" OR "cyber security education" OR "security education" OR "cybersecurity curriculum" OR "security curriculum") WN KY) AND (("computer engineering" OR "electrical and computer engineering" OR "electrical engineering") WN KY)
```

### Compendex-B

```text
(({cybersecurity education} OR {cyber security education} OR {security education} OR {cybersecurity curriculum} OR {security curriculum} OR {cybersecurity teaching} OR {security teaching}) WN KY) AND (({hardware security} OR {embedded security} OR {IoT security} OR {cyber-physical systems security} OR {CPS security} OR {firmware security}) WN KY)
```

## ScienceDirect

ScienceDirect is a publisher platform and is supplementary rather than a substitute for Scopus or Compendex. Search title, abstract, and author keywords where possible.

### ScienceDirect-A

```text
("cybersecurity education" OR "cyber security education" OR "security education" OR "cybersecurity curriculum" OR "security curriculum") AND ("computer engineering" OR "electrical and computer engineering" OR "electrical engineering")
```

ScienceDirect permits at most eight Boolean connectors in a single field. Run ScienceDirect-B as the following four subsearches in **Title, abstract or author-specified keywords**, export each separately, combine them, and deduplicate before screening.

### ScienceDirect-B1

```text
("cybersecurity education" OR "cyber security education") AND ("hardware security" OR "embedded security" OR "IoT security" OR "cyber-physical systems security" OR "CPS security" OR "firmware security")
```

### ScienceDirect-B2

```text
("security education" OR "cybersecurity curriculum") AND ("hardware security" OR "embedded security" OR "IoT security" OR "cyber-physical systems security" OR "CPS security" OR "firmware security")
```

### ScienceDirect-B3

```text
("security curriculum" OR "cybersecurity teaching") AND ("hardware security" OR "embedded security" OR "IoT security" OR "cyber-physical systems security" OR "CPS security" OR "firmware security")
```

### ScienceDirect-B4

```text
"security teaching" AND ("hardware security" OR "embedded security" OR "IoT security" OR "cyber-physical systems security" OR "CPS security" OR "firmware security")
```

## Google Scholar

Google Scholar remains supplementary discovery only. The 2026-07-10 search is already archived and should not be rerun merely to create a coverage count.
