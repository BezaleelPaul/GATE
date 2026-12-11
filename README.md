# GATE COMPLETE — CS + DA

> **Copyright notice.** GATE question papers and official material are the property of IIT, IISc and the organising institutes. They are reproduced here for personal study and reference; all rights remain with their respective owners. Solutions, notes and structure are original work.


A self-contained, first-principles preparation library for **GATE Computer Science & Information Technology (CS)** and **GATE Data Science & Artificial Intelligence (DA)**, including General Aptitude.

Everything lives in [`GATE_COMPLETE/`](GATE_COMPLETE/).

## Start here

| I want to… | Go to |
|---|---|
| Know the roadmap | [START_HERE.md](GATE_COMPLETE/START_HERE.md) |
| Learn the 5-step study loop | [STUDY_METHOD.md](GATE_COMPLETE/STUDY_METHOD.md) |
| Jump to any concept, syllabus ID, or PYQ | [MASTER_INDEX.md](GATE_COMPLETE/MASTER_INDEX.md) |
| Read the whole thing as one book | [GATE_CS_DA_COMPLETE_BOOK.pdf](GATE_COMPLETE/ALL_IN_ONE_BOOK/GATE_CS_DA_COMPLETE_BOOK.pdf) |
| Check audit status / maintain it | [CONTENT_AUDIT.md](GATE_COMPLETE/QUALITY_ASSURANCE/CONTENT_AUDIT.md) · [MAINTENANCE_GUIDE.md](GATE_COMPLETE/MAINTENANCE_GUIDE.md) |
| See the full package summary | [GATE_COMPLETE/README.md](GATE_COMPLETE/README.md) |

## What's inside

| Folder | Contents |
|---|---|
| [`GATE_CS/`](GATE_COMPLETE/GATE_CS/) | CS subject modules (Algorithms, COA, Compilers, Networks, DBMS, Digital Logic, OS, PDS, TOC, Maths) |
| [`GATE_DA/`](GATE_COMPLETE/GATE_DA/) | DA subject modules (ML, AI, Linear Algebra, Probability, DBMS, Calculus, Python) |
| [`SHARED_CONCEPTS/`](GATE_COMPLETE/SHARED_CONCEPTS/) | Foundations common to both papers |
| [`GENERAL_APTITUDE/`](GATE_COMPLETE/GENERAL_APTITUDE/) | Verbal, quantitative, spatial aptitude |
| [`PYQ_DATABASE/`](GATE_COMPLETE/PYQ_DATABASE/) | Verified previous-year questions + coverage reports |
| [`ASSESSMENT/`](GATE_COMPLETE/ASSESSMENT/) | Topic tests, subject tests, full-length mocks |
| [`FORMULA_BOOK/`](GATE_COMPLETE/FORMULA_BOOK/) · [`REVISION_NOTES/`](GATE_COMPLETE/REVISION_NOTES/) | Exam-day formula sheets and high-yield revision |
| [`ORIGINAL_PRACTICE/`](GATE_COMPLETE/ORIGINAL_PRACTICE/) | Original mixed-concept practice sets |
| [`OFFICIAL_SOURCES/`](GATE_COMPLETE/OFFICIAL_SOURCES/) | Official syllabi (GATE 2027 baseline) with SHA-256 hashes |
| [`ALL_IN_ONE_BOOK/`](GATE_COMPLETE/ALL_IN_ONE_BOOK/) | Generated `.md` / `.html` / `.pdf` book plus its build script |
| [`QUALITY_ASSURANCE/`](GATE_COMPLETE/QUALITY_ASSURANCE/) | Audit, coverage, and consistency tooling |

## Rebuilding the book

The single-file book is generated, not hand-edited:

```sh
python3 GATE_COMPLETE/ALL_IN_ONE_BOOK/build_book.py
```

Requires `markdown`, `PyMuPDF` (`fitz`), and headless Google Chrome for the PDF step. It resolves paths relative to its own location, so it works from any checkout.

## Notes

- **Syllabus baseline:** GATE 2028 syllabi are not yet published; content is mapped to the official **GATE 2027** CS, DA, and GA syllabi from IIT Madras. See [`OFFICIAL_SOURCES/`](GATE_COMPLETE/OFFICIAL_SOURCES/) for hashes and source register.
- Counts and coverage claims in [GATE_COMPLETE/README.md](GATE_COMPLETE/README.md) are tracked against [`MASTER_SYLLABUS_COVERAGE.csv`](GATE_COMPLETE/MASTER_SYLLABUS_COVERAGE.csv) and [`PYQ_MASTER_INDEX.csv`](GATE_COMPLETE/PYQ_DATABASE/PYQ_MASTER_INDEX.csv).
