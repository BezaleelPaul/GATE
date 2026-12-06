# Maintenance & Future-Proofing Guide (`GATE_COMPLETE` -> GATE 2028)

This guide ensures `GATE_COMPLETE` stays accurate, synchronized, and audit-clean through **GATE 2028**.

## 1. Updating When the Official GATE 2028 Syllabus Is Released
1. Download the official GATE 2028 CS, DA, and GA PDFs into `OFFICIAL_SOURCES/` (preserving the GATE 2027 baseline in `OFFICIAL_SOURCES/ARCHIVE_2027/`).
2. Extract text with `pdftotext -layout` and diff against the 2027 `.txt` files.
3. Update `OFFICIAL_SOURCES/SYLLABUS_SOURCE_REGISTER.md` and `SOURCE_REGISTER.csv` with the new URLs, retrieval date, and SHA-256 hashes.
4. For any **added** clause: assign a new unique ID (e.g., `DA-ML-010`) in `MASTER_SYLLABUS_COVERAGE.csv` with status `NOT RESEARCHED`, create the module using `QUALITY_ASSURANCE/TOPIC_TEMPLATE.md`, and run the QA audit.
5. For any **removed** clause: mark status `DEPRECATED_2028` in `MASTER_SYLLABUS_COVERAGE.csv` (never delete verified knowledge silently).
6. Record the update in `CHANGELOG.md`.

## 2. Adding Newly Released GATE Papers & PYQs (e.g., GATE 2027 / 2028)
1. Download the official question paper and final answer key PDFs from the organizing institute portal.
2. Add verified entries to `PYQ_DATABASE/CS/GATE_CS_<YEAR>.md` or `PYQ_DATABASE/DA/GATE_DA_<YEAR>.md` using stable IDs (`CS-2027-Q01`, `DA-2027-Q01`).
3. Append rows to `PYQ_DATABASE/PYQ_MASTER_INDEX.csv` and regenerate `PYQ_DATABASE/CS_PYQ_INDEX.md`, `PYQ_DATABASE/DA_PYQ_INDEX.md`, and `PYQ_DATABASE/PYQ_COVERAGE_REPORT.md`.
4. Link the new PYQ IDs in Section H of the corresponding topic modules.

## 3. Correcting Mistakes or Updating Explanations
1. Never overwrite verified content without logging the change in `CHANGELOG.md` (with date, file path, reason, and verification command).
2. Re-run any Python verification scripts or compiler tests (`gcc` / `python3`) for affected code/numerical examples.
3. Re-run `QUALITY_ASSURANCE/audit_library.py` to confirm all 10 sections (A–J), CSV integrity, and cross-links pass.
