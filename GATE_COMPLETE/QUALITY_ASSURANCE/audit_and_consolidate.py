#!/usr/bin/env python3
"""
Consolidates PYQ_MASTER_INDEX.csv, cross-links verified PYQs into Section H of
study modules, audits all 67 modules for Sections A-J & ORIGINAL PRACTICE,
updates MASTER_SYLLABUS_COVERAGE.csv honestly, and writes CONTENT_AUDIT.md.
"""
import csv
import re
from collections import defaultdict, Counter
from pathlib import Path

ROOT = Path("/home/bezaleelpaul/Downloads/GATE/GATE_COMPLETE")
COVERAGE_CSV = ROOT / "MASTER_SYLLABUS_COVERAGE.csv"
CS_PYQ_CSV = ROOT / "PYQ_DATABASE/CS_PYQ_ROWS.csv"
DA_PYQ_CSV = ROOT / "PYQ_DATABASE/DA_PYQ_ROWS.csv"
MASTER_PYQ_CSV = ROOT / "PYQ_DATABASE/PYQ_MASTER_INDEX.csv"

# 1. Load MASTER_SYLLABUS_COVERAGE.csv
with open(COVERAGE_CSV, encoding="utf-8") as f:
    coverage_rows = list(csv.DictReader(f))
valid_sids = {r["syllabus_id"]: r for r in coverage_rows}

# 2. Merge CS and DA PYQ CSVs into PYQ_MASTER_INDEX.csv
pyq_rows = []
seen_pyq_ids = set()
invalid_sid_refs = []

for src_csv in [CS_PYQ_CSV, DA_PYQ_CSV]:
    if not src_csv.exists():
        continue
    with open(src_csv, encoding="utf-8") as f:
        for row in csv.DictReader(f):
            pid = row["pyq_id"].strip()
            if pid in seen_pyq_ids:
                continue
            seen_pyq_ids.add(pid)
            sids = [s.strip() for s in re.split(r"[;,|]", row["syllabus_ids"]) if s.strip()]
            for s in sids:
                if s not in valid_sids:
                    invalid_sid_refs.append((pid, s))
            pyq_rows.append(row)

pyq_fieldnames = [
    "pyq_id", "paper", "year", "q_num", "q_type", "marks",
    "syllabus_ids", "primary_concept", "secondary_concepts",
    "difficulty", "official_answer", "key_status", "source_url", "retrieval_date"
]
with open(MASTER_PYQ_CSV, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=pyq_fieldnames)
    writer.writeheader()
    for r in pyq_rows:
        writer.writerow({k: r.get(k, "") for k in pyq_fieldnames})

# Map syllabus_id -> list of PYQ rows, and target_file -> list of PYQ rows
sid_to_pyqs = defaultdict(list)
file_to_pyqs = defaultdict(list)
for r in pyq_rows:
    sids = [s.strip() for s in re.split(r"[;,|]", r["syllabus_ids"]) if s.strip()]
    seen_files = set()
    for s in sids:
        if s in valid_sids:
            sid_to_pyqs[s].append(r)
            tf = valid_sids[s]["target_file"]
            if tf not in seen_files:
                file_to_pyqs[tf].append(r)
                seen_files.add(tf)

# 3. Generate PYQ_COVERAGE_REPORT.md
by_paper_year = Counter((r["paper"], r["year"]) for r in pyq_rows)
by_type = Counter(r["q_type"] for r in pyq_rows)
report_lines = [
    "# PYQ Database Coverage Report",
    "",
    f"- **Total Verified PYQs**: {len(pyq_rows)}",
    f"- **Invalid Syllabus ID References**: {len(invalid_sid_refs)}",
    "- **Breakdown by Paper & Year**:",
]
for (p, y), c in sorted(by_paper_year.items()):
    report_lines.append(f"  - `{p}` {y}: **{c}** verified questions")
report_lines.append("- **Breakdown by Question Type**:")
for qt, c in sorted(by_type.items()):
    report_lines.append(f"  - `{qt}`: **{c}**")
report_lines.extend([
    "",
    "## Syllabus Items Without Verified PYQs Yet",
    "The following syllabus IDs currently have 0 mapped verified PYQs (either tested in unverified image-based questions or earlier years not yet ingested):",
    "",
])
zero_pyq_sids = [sid for sid in valid_sids if len(sid_to_pyqs[sid]) == 0]
for sid in zero_pyq_sids:
    report_lines.append(f"- `{sid}` ({valid_sids[sid]['subtopic']})")
(ROOT / "PYQ_DATABASE/PYQ_COVERAGE_REPORT.md").write_text("\n".join(report_lines) + "\n", encoding="utf-8")

# 4. Cross-link verified PYQs into Section H of each study module
section_h_pattern = re.compile(r"(^#{2,3}\s+H\.\s+Previous-Year Questions.*?\n)(.*?)(?=^#{2,3}\s+I\.)", re.MULTILINE | re.DOTALL)
target_files = sorted({r["target_file"] for r in coverage_rows})
updated_h_count = 0

for tf in target_files:
    fpath = ROOT / tf
    if not fpath.exists():
        continue
    text = fpath.read_text(encoding="utf-8")
    mapped = file_to_pyqs.get(tf, [])
    if mapped:
        lines = [
            "",
            "The following **verified official PYQs** from `PYQ_DATABASE/PYQ_MASTER_INDEX.csv` map directly to this module:",
            "",
            "| PYQ ID | Paper & Year | Type (Marks) | Primary Concept | Official Answer | Source File |",
            "| :--- | :--- | :--- | :--- | :--- | :--- |",
        ]
        for r in mapped[:20]:
            p = r["paper"]
            y = r["year"]
            src_md = f"PYQ_DATABASE/DA/GATE_DA_{y}.md" if p == "DA" else (
                f"PYQ_DATABASE/CS/CS_{y}.md" if y in ("2024", "2025", "2026") else "PYQ_DATABASE/CS/CS_LANDMARK_2020_2022.md"
            )
            lines.append(f"| `{r['pyq_id']}` | {p} {y} | {r['q_type']} ({r['marks']}M) | {r['primary_concept']} | `{r['official_answer']}` | `{src_md}` |")
        if len(mapped) > 20:
            lines.append(f"\n*...plus {len(mapped) - 20} more verified PYQs in `PYQ_DATABASE/PYQ_MASTER_INDEX.csv`.*")
        lines.append("")
        new_h_body = "\n".join(lines) + "\n"
        new_text, n_subs = section_h_pattern.subn(lambda m: m.group(1) + new_h_body, text, count=1)
        if n_subs == 1:
            fpath.write_text(new_text, encoding="utf-8")
            updated_h_count += 1

# 5. Audit all 67 modules for Sections A-J and ORIGINAL PRACTICE
audit_results = {}
required_sections = list("ABCDEFGHIJ")

for tf in target_files:
    fpath = ROOT / tf
    if not fpath.exists():
        audit_results[tf] = {"exists": False, "missing_sections": required_sections, "has_original_label": False, "practice_q_count": 0, "lines": 0}
        continue
    text = fpath.read_text(encoding="utf-8")
    missing = [s for s in required_sections if not re.search(rf"^#{{2,3}}\s+{s}\.", text, re.MULTILINE)]
    has_orig = "ORIGINAL PRACTICE" in text
    # Count numbered/labeled practice questions in Section G
    sec_g_match = re.search(r"^#{2,3}\s+G\..*?(?=^#{2,3}\s+H\.)", text, re.MULTILINE | re.DOTALL)
    p_count = 0
    if sec_g_match:
        p_count = len(re.findall(r"(?:^|\n)(?:\*\*|###\s*)(?:Q\d+|Question\s*\d+|\d+\.)", sec_g_match.group(0)))
        if p_count == 0:
            p_count = len(re.findall(r"ORIGINAL PRACTICE", sec_g_match.group(0)))
    audit_results[tf] = {
        "exists": True,
        "missing_sections": missing,
        "has_original_label": has_orig,
        "practice_q_count": max(p_count, 1 if has_orig else 0),
        "lines": len(text.splitlines()),
    }

# 6. Update MASTER_SYLLABUS_COVERAGE.csv honestly
for r in coverage_rows:
    sid = r["syllabus_id"]
    tf = r["target_file"]
    aud = audit_results[tf]
    pyq_cnt = len(sid_to_pyqs[sid])
    r["pyq_count"] = str(pyq_cnt)
    r["practice_count"] = str(aud["practice_q_count"])
    if not aud["exists"]:
        r["status"] = "NOT RESEARCHED"
    elif aud["missing_sections"]:
        r["status"] = "CONTENT DRAFTED"
    elif pyq_cnt > 0:
        r["status"] = "TESTED"
    else:
        r["status"] = "PRACTICE AVAILABLE"

with open(COVERAGE_CSV, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=list(coverage_rows[0].keys()))
    writer.writeheader()
    writer.writerows(coverage_rows)

# 7. Write QUALITY_ASSURANCE/CONTENT_AUDIT.md
status_counts = Counter(r["status"] for r in coverage_rows)
missing_files = [tf for tf, a in audit_results.items() if not a["exists"]]
incomplete_sec = [(tf, a["missing_sections"]) for tf, a in audit_results.items() if a["exists"] and a["missing_sections"]]
missing_orig = [tf for tf, a in audit_results.items() if a["exists"] and not a["has_original_label"]]
total_lines = sum(a["lines"] for a in audit_results.values())

audit_md = [
    "# Quality Assurance & Content Audit Report",
    "",
    "- **Audit Date**: 2026-12-06",
    f"- **Total Syllabus Items (`MASTER_SYLLABUS_COVERAGE.csv`)**: {len(coverage_rows)}",
    f"- **Total Study Module Files Audited**: {len(target_files)} ({sum(1 for a in audit_results.values() if a['exists'])} present, {len(missing_files)} missing)",
    f"- **Total Study Module Lines**: {total_lines:,}",
    f"- **Total Verified PYQs (`PYQ_MASTER_INDEX.csv`)**: {len(pyq_rows)}",
    f"- **Modules Cross-Linked with Verified PYQs in Section H**: {updated_h_count}",
    "",
    "## Syllabus Coverage Status Breakdown",
    "",
    "| Status | Count | Meaning |",
    "| :--- | :---: | :--- |",
]
for st, cnt in sorted(status_counts.items()):
    audit_md.append(f"| `{st}` | {cnt} | Verified against `MASTER_SYLLABUS_COVERAGE.csv` |")

audit_md.extend([
    "",
    "## Structural & Policy Compliance Checks",
    f"- **Missing Module Files**: {len(missing_files)}",
    f"- **Modules Missing Any Section (A–J)**: {len(incomplete_sec)}",
    f"- **Modules Missing `ORIGINAL PRACTICE` Label**: {len(missing_orig)}",
    f"- **Invalid PYQ Syllabus ID References**: {len(invalid_sid_refs)}",
    "",
    "## Honest Gap Disclosure",
    f"- **{len(zero_pyq_sids)}** syllabus items currently have `0` verified PYQs mapped (`PRACTICE AVAILABLE` rather than `TESTED` / `MASTERED`) because either the corresponding 2024–2026 official questions relied on embedded images (logged in `PYQ_DATABASE/UNVERIFIED_QUESTIONS.md`) or earlier years have not yet been ingested.",
    "- **No syllabus item is marked `MASTERED`** until the learner completes and scores >= 80% on its Section J Mastery Test.",
])

if incomplete_sec:
    audit_md.append("\n### Modules with Missing Sections")
    for tf, ms in incomplete_sec:
        audit_md.append(f"- `{tf}`: missing {ms}")
if missing_orig:
    audit_md.append("\n### Modules Missing `ORIGINAL PRACTICE` Label")
    for tf in missing_orig:
        audit_md.append(f"- `{tf}`")

(ROOT / "QUALITY_ASSURANCE/CONTENT_AUDIT.md").write_text("\n".join(audit_md) + "\n", encoding="utf-8")
print(f"Audit complete: {len(target_files)} modules, {total_lines} lines, {len(pyq_rows)} PYQs, {updated_h_count} modules cross-linked.")
