#!/usr/bin/env python3
"""
Compiles the entire GATE_COMPLETE library into a production-grade,
print-ready textbook:
  1. GATE_CS_DA_COMPLETE_BOOK.md
  2. GATE_CS_DA_COMPLETE_BOOK.html (with local offline KaTeX math rendering)
  3. GATE_CS_DA_COMPLETE_BOOK.pdf  (via headless google-chrome with @page headers/footers)
"""
import fitz  # PyMuPDF
import html
import json
import re
import subprocess
import tempfile
from pathlib import Path
import markdown

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "ALL_IN_ONE_BOOK"
REPO_URL = "https://github.com/BezaleelPaul/GATE"
OUT_DIR.mkdir(parents=True, exist_ok=True)

PARTS = [
    ("Front Matter: Roadmap & Study System", "How to use this library, dual-paper CS + DA strategy, and the official GATE 2027 baseline register.", [
        "README.md",
        "START_HERE.md",
        "STUDY_METHOD.md",
        "OFFICIAL_SOURCES/SYLLABUS_SOURCE_REGISTER.md",
    ]),
    ("Part I: Formula Books & High-Yield Revision", "Consolidated exam-day formula sheets with validity conditions, traps, and complexity matrices.", [
        "FORMULA_BOOK/GATE_CS_FORMULA_BOOK.md",
        "FORMULA_BOOK/GATE_DA_FORMULA_BOOK.md",
        "REVISION_NOTES/GATE_CS_HIGH_YIELD_REVISION.md",
        "REVISION_NOTES/GATE_DA_HIGH_YIELD_REVISION.md",
    ]),
    ("Part II: Shared Foundations (GATE CS + GATE DA)", "Core mathematics, data structures, graphs, and database theory shared across both GATE CS and GATE DA.", [
        "SHARED_CONCEPTS/Probability_and_Statistics/01_Probability_Axioms_and_Bayes.md",
        "SHARED_CONCEPTS/Probability_and_Statistics/02_Random_Variables_and_Expectation.md",
        "SHARED_CONCEPTS/Probability_and_Statistics/03_Standard_Distributions.md",
        "SHARED_CONCEPTS/Linear_Algebra/01_Matrices_Determinants_Rank.md",
        "SHARED_CONCEPTS/Linear_Algebra/02_Systems_of_Linear_Equations.md",
        "SHARED_CONCEPTS/Linear_Algebra/03_Eigenvalues_and_Eigenvectors.md",
        "SHARED_CONCEPTS/Linear_Algebra/04_Matrix_Decompositions_LU_SVD.md",
        "SHARED_CONCEPTS/Calculus/01_Limits_Continuity_Differentiability.md",
        "SHARED_CONCEPTS/Calculus/02_Mean_Value_Theorem_and_Taylor_Series.md",
        "SHARED_CONCEPTS/Calculus/03_Maxima_Minima_and_Optimization.md",
        "SHARED_CONCEPTS/Algorithms_and_DS/01_Linear_Data_Structures.md",
        "SHARED_CONCEPTS/Algorithms_and_DS/02_Trees_BST_and_Heaps.md",
        "SHARED_CONCEPTS/Algorithms_and_DS/03_Graphs_and_Traversals.md",
        "SHARED_CONCEPTS/Algorithms_and_DS/04_Hashing.md",
        "SHARED_CONCEPTS/Databases/01_ER_Model_and_Relational_Model.md",
        "SHARED_CONCEPTS/Databases/02_Relational_Algebra_TRC_SQL.md",
        "SHARED_CONCEPTS/Databases/03_Normalization_and_Normal_Forms.md",
        "SHARED_CONCEPTS/Databases/04_Indexing_B_and_BPlus_Trees.md",
    ]),
    ("Part III: GATE CS Core Subjects", "Discrete Mathematics, Digital Logic, COA, C Programming, Algorithms, TOC, Compiler Design, OS, Transactions, and Networks.", [
        "GATE_CS/Engineering_Mathematics/Discrete_Mathematics/01_Propositional_and_First_Order_Logic.md",
        "GATE_CS/Engineering_Mathematics/Discrete_Mathematics/02_Sets_Relations_Functions.md",
        "GATE_CS/Engineering_Mathematics/Discrete_Mathematics/03_Partial_Orders_and_Lattices.md",
        "GATE_CS/Engineering_Mathematics/Discrete_Mathematics/04_Monoids_and_Groups.md",
        "GATE_CS/Engineering_Mathematics/Discrete_Mathematics/05_Graph_Theory.md",
        "GATE_CS/Engineering_Mathematics/Discrete_Mathematics/06_Combinatorics_and_Recurrences.md",
        "GATE_CS/Engineering_Mathematics/Calculus/01_Integration.md",
        "GATE_CS/Digital_Logic/01_Boolean_Algebra_and_Minimization.md",
        "GATE_CS/Digital_Logic/02_Combinational_Circuits.md",
        "GATE_CS/Digital_Logic/03_Sequential_Circuits.md",
        "GATE_CS/Digital_Logic/04_Number_Representation_and_Arithmetic.md",
        "GATE_CS/COA/01_Instruction_Set_and_Addressing_Modes.md",
        "GATE_CS/COA/02_ALU_and_Control_Unit.md",
        "GATE_CS/COA/03_Memory_Hierarchy_and_Cache.md",
        "GATE_CS/COA/04_IO_Interface_and_Pipelining.md",
        "GATE_CS/Programming_and_Data_Structures/01_C_Programming_and_Pointers.md",
        "GATE_CS/Programming_and_Data_Structures/02_Recursion.md",
        "GATE_CS/Programming_and_Data_Structures/03_Arrays_Stacks_Queues_LinkedLists.md",
        "GATE_CS/Algorithms/01_Asymptotic_Analysis_and_Sorting.md",
        "GATE_CS/Algorithms/02_Divide_Conquer_Greedy_DP.md",
        "GATE_CS/Algorithms/03_Graph_Algorithms_MST_Shortest_Paths.md",
        "GATE_CS/Theory_of_Computation/01_Finite_Automata_and_Regular_Languages.md",
        "GATE_CS/Theory_of_Computation/02_CFG_PDA_and_CFL.md",
        "GATE_CS/Theory_of_Computation/03_Turing_Machines_and_Undecidability.md",
        "GATE_CS/Compiler_Design/01_Lexical_Analysis_and_Parsing.md",
        "GATE_CS/Compiler_Design/02_SDT_Runtime_and_ICG.md",
        "GATE_CS/Compiler_Design/03_Optimization_and_Data_Flow.md",
        "GATE_CS/Operating_Systems/01_Processes_Threads_and_Scheduling.md",
        "GATE_CS/Operating_Systems/02_Synchronization_and_Deadlock.md",
        "GATE_CS/Operating_Systems/03_Memory_Management_and_Virtual_Memory.md",
        "GATE_CS/Operating_Systems/04_File_Systems.md",
        "GATE_CS/Databases/01_Transactions_and_Concurrency_Control.md",
        "GATE_CS/Computer_Networks/01_Layering_Switching_and_DLL.md",
        "GATE_CS/Computer_Networks/02_Network_Layer_IPv4_and_Routing.md",
        "GATE_CS/Computer_Networks/03_Transport_TCP_and_Application_DNS_HTTP.md",
    ]),
    ("Part IV: GATE DA Core Subjects", "Inferential Statistics, Vector Spaces, Python, Data Warehousing, Machine Learning, and Artificial Intelligence.", [
        "GATE_DA/Probability_and_Statistics/01_CLT_Confidence_Intervals_and_Hypothesis_Testing.md",
        "GATE_DA/Linear_Algebra/01_Vector_Spaces_and_Subspaces.md",
        "GATE_DA/Programming_and_Algorithms/01_Python_Programming.md",
        "GATE_DA/Programming_and_Algorithms/02_Searching_Sorting_and_Graphs.md",
        "GATE_DA/Database_Management/01_Data_Transformation_and_Warehousing.md",
        "GATE_DA/Machine_Learning/01_Linear_and_Logistic_Regression.md",
        "GATE_DA/Machine_Learning/02_KNN_NaiveBayes_LDA_and_SVM.md",
        "GATE_DA/Machine_Learning/03_Decision_Trees_Model_Eval_and_NN.md",
        "GATE_DA/Machine_Learning/04_Clustering_and_PCA.md",
        "GATE_DA/Artificial_Intelligence/01_Search_and_Logic.md",
        "GATE_DA/Artificial_Intelligence/02_Reasoning_Under_Uncertainty.md",
    ]),
    ("Part V: General Aptitude (Common to CS & DA)", "Verbal, Quantitative, Analytical, and 2D/3D Spatial Aptitude (15 marks in both papers).", [
        "GENERAL_APTITUDE/01_Verbal_Aptitude.md",
        "GENERAL_APTITUDE/02_Quantitative_and_Analytical_Aptitude.md",
        "GENERAL_APTITUDE/03_Spatial_Aptitude.md",
    ]),
    ("Part VI: Verified Official PYQ Compendium (285 Questions)", "Verified official GATE DA (2024–2026) and GATE CS (2020–2026) questions with keys and solutions.", [
        "PYQ_DATABASE/DA/GATE_DA_2024.md",
        "PYQ_DATABASE/DA/GATE_DA_2025.md",
        "PYQ_DATABASE/DA/GATE_DA_2026.md",
        "PYQ_DATABASE/CS/CS_2024.md",
        "PYQ_DATABASE/CS/CS_2025.md",
        "PYQ_DATABASE/CS/CS_2026.md",
        "PYQ_DATABASE/CS/CS_LANDMARK_2020_2022.md",
    ]),
    ("Part VII: Mixed Practice, Subject Tests & Full-Length Mocks", "High-difficulty cross-topic ORIGINAL PRACTICE sets, timed subject tests, full-length 100-mark mocks, and error analysis.", [
        "ORIGINAL_PRACTICE/CS/CS_MIXED_CONCEPT_PRACTICE.md",
        "ORIGINAL_PRACTICE/DA/DA_MIXED_CONCEPT_PRACTICE.md",
        "ASSESSMENT/TOPIC_TESTS/01_CS_Pointers_Recursion_Memory_Test.md",
        "ASSESSMENT/TOPIC_TESTS/02_DA_Linear_Algebra_and_ML_Math_Test.md",
        "ASSESSMENT/TOPIC_TESTS/03_Shared_SQL_Indexing_and_Transactions_Test.md",
        "ASSESSMENT/SUBJECT_TESTS/CS_SYSTEMS_AND_THEORY_TEST.md",
        "ASSESSMENT/SUBJECT_TESTS/DA_ML_AND_MATH_TEST.md",
        "ASSESSMENT/FULL_LENGTH_MOCKS/GATE_CS_ORIGINAL_MOCK_01.md",
        "ASSESSMENT/FULL_LENGTH_MOCKS/GATE_DA_ORIGINAL_MOCK_01.md",
        "ASSESSMENT/ERROR_ANALYSIS_TEMPLATE.md",
    ]),
]

def slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def rewrite_outbound_links(raw: str, source_rel: str) -> str:
    """Point chapter-relative links at the GitHub repo, since the compiled book
    lives in a different directory than its sources and would otherwise resolve
    `../GATE_CS/...`-style paths against ALL_IN_ONE_BOOK/."""
    source_dir = (ROOT / source_rel).parent

    def repl(match: re.Match) -> str:
        target = match.group(1)
        if (not target) or target.startswith(("#", "http://", "https://", "mailto:")):
            return match.group(0)
        path_part, _, anchor = target.partition("#")
        if not path_part:
            return match.group(0)
        resolved = (source_dir / path_part).resolve()
        try:
            rel = resolved.relative_to(ROOT.parent)
        except ValueError:
            return match.group(0)
        kind = "tree" if path_part.endswith("/") else "blob"
        url = f"{REPO_URL}/{kind}/main/{rel.as_posix()}"
        if path_part.endswith("/") and not url.endswith("/"):
            url += "/"
        if anchor:
            url += f"#{anchor}"
        return f"]({url})"

    return re.sub(r"\]\(([^)]+)\)", repl, raw)


def convert_md_preserving_math(
    raw_text: str,
    md_conv: markdown.Markdown,
    math_registry: dict[tuple[bool, str], str],
) -> str:
    """Protect fenced code, inline code, and LaTeX math ($...$, $$...$$) from markdown emphasis mangling."""
    placeholders = {}
    counter = [0]

    def store(val: str) -> str:
        key = f"ZZPLACEHOLDERZZ{counter[0]}ZZ"
        counter[0] += 1
        placeholders[key] = val
        return key

    def store_math(is_display: bool, tex: str) -> str:
        pair = (is_display, tex)
        if pair not in math_registry:
            math_registry[pair] = f"ZZMATHKEYZZ{len(math_registry)}ZZ"
        return store(math_registry[pair])

    # 1. Protect fenced code blocks first so $ inside code isn't treated as math
    text = re.sub(r"```[\s\S]*?```", lambda m: store(m.group(0)), raw_text)
    # 2. Protect inline code
    text = re.sub(r"`[^`\n]+`", lambda m: store(m.group(0)), text)
    # 3. Protect display math $$...$$
    text = re.sub(r"\$\$([\s\S]*?)\$\$", lambda m: store_math(True, m.group(1)), text)
    # 4. Protect inline math $...$ (avoid matching currency like $5 and $10 on same line if followed by space)
    text = re.sub(r"(?<!\\)\$(?!\s)([^\$\n]+?)(?<!\s)\$", lambda m: store_math(False, m.group(1)), text)

    # Restore code blocks before markdown conversion so fenced_code works, keep math protected
    math_only = {}
    for k, v in list(placeholders.items()):
        if v.startswith("```") or v.startswith("`"):
            text = text.replace(k, v)
        else:
            math_only[k] = v

    md_conv.reset()
    rendered = md_conv.convert(text)

    for k, v in math_only.items():
        rendered = rendered.replace(k, v)
    return rendered


def render_math_batch(math_registry: dict[tuple[bool, str], str]) -> dict[str, str]:
    """Pre-render all unique math expressions to static KaTeX HTML via Node.js."""
    if not math_registry:
        return {}
    items = [(is_display, tex, token) for (is_display, tex), token in math_registry.items()]
    payload = json.dumps([[is_display, tex] for is_display, tex, _ in items])
    katex_js = OUT_DIR / "assets" / "katex" / "katex.min.js"
    node_script = f"""
const fs = require('fs');
const katex = require({json.dumps(str(katex_js))});
const items = JSON.parse(fs.readFileSync(0, 'utf8'));
const out = items.map(([displayMode, tex]) =>
  katex.renderToString(tex, {{ displayMode, throwOnError: false, output: 'html' }})
);
process.stdout.write(JSON.stringify(out));
"""
    proc = subprocess.run(
        ["node", "-e", node_script],
        input=payload,
        capture_output=True,
        text=True,
        check=True,
    )
    rendered_list = json.loads(proc.stdout)
    return {token: html_str for (_, _, token), html_str in zip(items, rendered_list)}

md_chunks = [
    "# GATE COMPLETE (CS + DA) — All-in-One Preparation Book",
    "",
    "> **Target Exam**: GATE 2028 (Computer Science & IT + Data Science & AI)  ",
    "> **Official Baseline**: GATE 2027 Syllabi (IIT Madras)  ",
    "> **Compiled**: 2026-12-06 | **Chapters**: 92 across 7 parts  ",
    "",
    "---",
    "",
    "## Table of Contents",
    "",
]

toc_html_items = []
body_md_parts = []
body_html_parts = []
# Track per-part/chapter HTML fragments for fast chunked PDF rendering
chunk_items = []  # list of (kind, title, html_fragment)
missing_files = []
chapter_num = 0

md_converter = markdown.Markdown(extensions=["tables", "fenced_code", "sane_lists"])
math_registry: dict[tuple[bool, str], str] = {}

for part_idx, (part_title, part_desc, rel_paths) in enumerate(PARTS, 1):
    part_slug = slugify(part_title)
    md_chunks.append(f"- **[{part_title}](#{part_slug})**")
    toc_html_items.append(f'<div class="toc-part-block"><div class="toc-part-title"><a href="#{part_slug}">{html.escape(part_title)}</a></div><ul class="toc-list">')
    body_md_parts.append(f"\n---\n\n# {part_title} {{#{part_slug}}}\n")
    part_html = (
        f'<section class="part-page" id="{part_slug}">'
        f'<div class="part-eyebrow">PART {part_idx}</div>'
        f'<h1 class="part-title">{html.escape(part_title.split(": ", 1)[-1])}</h1>'
        f'<p class="part-desc">{html.escape(part_desc)}</p>'
        f'</section>'
    )
    body_html_parts.append(part_html)
    chunk_items.append(("part", part_title, part_html))

    for rel in rel_paths:
        p = ROOT / rel
        if not p.exists():
            missing_files.append(rel)
            continue
        chapter_num += 1
        raw = p.read_text(encoding="utf-8")
        raw = rewrite_outbound_links(raw, rel)
        first_h1 = next((line.lstrip("# ").strip() for line in raw.splitlines() if line.startswith("# ")), p.stem)
        # Strip duplicate leading H1 from body so our styled chapter opener displays it cleanly
        body_without_first_h1 = re.sub(r"^#\s+.*?\n+", "", raw, count=1)
        ch_label = f"{chapter_num:02d}. {first_h1}"
        ch_slug = f"ch-{chapter_num:03d}"

        md_chunks.append(f"  - [{ch_label}](#{ch_slug}) (`{rel}`)")
        toc_html_items.append(f'<li><a href="#{ch_slug}"><span class="toc-num">{chapter_num:02d}</span> {html.escape(first_h1)}</a></li>')

        body_md_parts.append(f"\n---\n\n<a id=\"{ch_slug}\"></a>\n\n<!-- Source: {rel} -->\n\n{raw}\n")

        rendered_html = convert_md_preserving_math(body_without_first_h1, md_converter, math_registry)
        ch_html = (
            f'<article class="chapter" id="{ch_slug}">'
            f'<header class="chapter-header">'
            f'<div class="chapter-eyebrow">CHAPTER {chapter_num:02d} &bull; <code>{html.escape(rel)}</code></div>'
            f'<h1 class="chapter-title">{html.escape(first_h1)}</h1>'
            f'</header>'
            f'<div class="chapter-body">{rendered_html}</div>'
            f'</article>'
        )
        body_html_parts.append(ch_html)
        chunk_items.append(("chapter", ch_label, ch_html))
    toc_html_items.append("</ul></div>")

md_out = OUT_DIR / "GATE_CS_DA_COMPLETE_BOOK.md"
full_md = "\n".join(md_chunks + body_md_parts)
md_out.write_text(full_md, encoding="utf-8")

html_out = OUT_DIR / "GATE_CS_DA_COMPLETE_BOOK.html"
html_doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>GATE COMPLETE (CS + DA) — Preparation Textbook</title>
<link rel="stylesheet" href="assets/katex/katex.min.css">
<style>
  @page {{
    size: A4;
    margin: 22mm 19mm 23mm 19mm;
    @top-left {{
      content: "GATE COMPLETE (CS + DA)";
      font-family: "Inter", sans-serif;
      font-size: 8pt;
      font-weight: 600;
      color: #64748b;
      letter-spacing: 0.06em;
    }}
    @top-right {{
      content: "GATE 2028 Preparation Textbook";
      font-family: "Inter", sans-serif;
      font-size: 8pt;
      color: #64748b;
    }}
    @bottom-center {{
      content: "Page " counter(page);
      font-family: "Inter", sans-serif;
      font-size: 8.5pt;
      color: #475569;
    }}
  }}
  @page :first {{
    @top-left {{ content: none; }}
    @top-right {{ content: none; }}
    @bottom-center {{ content: none; }}
  }}

  :root {{
    --navy: #0f172a;
    --accent: #1d4ed8;
    --accent-soft: #eff6ff;
    --text: #1e293b;
    --muted: #64748b;
    --border: #cbd5e1;
    --code-bg: #f8fafc;
  }}

  * {{ box-sizing: border-box; }}

  body {{
    font-family: "DejaVu Serif", "Liberation Serif", Georgia, serif;
    color: var(--text);
    background: #ffffff;
    line-height: 1.68;
    max-width: 900px;
    margin: 0 auto;
    padding: 2rem 1.5rem;
    font-size: 15px;
  }}

  /* Cover Page */
  .cover-page {{
    page-break-after: always;
    min-height: 90vh;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    border-top: 10px solid var(--navy);
    border-bottom: 4px solid var(--accent);
    padding: 3rem 2rem;
    background: linear-gradient(180deg, #f8fafc 0%, #ffffff 45%);
  }}
  .cover-badge {{
    font-family: "Inter", sans-serif;
    display: inline-block;
    background: var(--accent);
    color: #fff;
    font-size: 0.78rem;
    font-weight: 700;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    padding: 0.35rem 0.85rem;
    border-radius: 3px;
  }}
  .cover-title {{
    font-family: "Inter", sans-serif;
    font-size: 3rem;
    line-height: 1.12;
    font-weight: 800;
    color: var(--navy);
    margin: 1.2rem 0 0.6rem 0;
    letter-spacing: -0.02em;
  }}
  .cover-subtitle {{
    font-family: "Inter", sans-serif;
    font-size: 1.3rem;
    font-weight: 500;
    color: var(--accent);
    margin: 0 0 1.5rem 0;
  }}
  .cover-desc {{
    font-size: 1.05rem;
    color: #334155;
    max-width: 640px;
  }}
  .cover-meta-grid {{
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 0.9rem 1.5rem;
    border-top: 1px solid var(--border);
    padding-top: 1.5rem;
    font-family: "Inter", sans-serif;
    font-size: 0.88rem;
  }}
  .cover-meta-grid div strong {{
    display: block;
    color: var(--muted);
    font-size: 0.72rem;
    text-transform: uppercase;
    letter-spacing: 0.08em;
  }}

  /* Table of Contents */
  .toc-page {{ page-break-after: always; }}
  .toc-heading {{
    font-family: "Inter", sans-serif;
    font-size: 1.8rem;
    color: var(--navy);
    border-bottom: 2px solid var(--navy);
    padding-bottom: 0.4rem;
    margin-bottom: 1.2rem;
  }}
  .toc-columns {{
    column-count: 2;
    column-gap: 2rem;
  }}
  .toc-part-block {{ break-inside: avoid; margin-bottom: 1rem; }}
  .toc-part-title a {{
    font-family: "Inter", sans-serif;
    font-weight: 700;
    font-size: 0.92rem;
    color: var(--accent);
    text-decoration: none;
    display: block;
    border-bottom: 1px solid #e2e8f0;
    padding-bottom: 0.2rem;
    margin-bottom: 0.35rem;
  }}
  .toc-list {{ list-style: none; padding: 0; margin: 0; }}
  .toc-list li {{
    font-family: "Inter", sans-serif;
    font-size: 0.78rem;
    line-height: 1.45;
    margin-bottom: 0.2rem;
  }}
  .toc-list a {{ color: #334155; text-decoration: none; }}
  .toc-num {{ color: var(--muted); font-weight: 600; margin-right: 0.25rem; }}

  /* Part Divider Page */
  .part-page {{
    page-break-before: always;
    page-break-after: always;
    padding: 5rem 2rem;
    border-left: 8px solid var(--accent);
    background: var(--accent-soft);
    margin: 2rem 0;
  }}
  .part-eyebrow {{
    font-family: "Inter", sans-serif;
    font-size: 0.9rem;
    font-weight: 700;
    letter-spacing: 0.14em;
    color: var(--accent);
    text-transform: uppercase;
  }}
  .part-title {{
    font-family: "Inter", sans-serif;
    font-size: 2.3rem;
    font-weight: 800;
    color: var(--navy);
    margin: 0.5rem 0 1rem 0;
    line-height: 1.18;
  }}
  .part-desc {{ font-size: 1.05rem; color: #334155; max-width: 600px; }}

  /* Chapter Header & Body */
  .chapter {{ page-break-before: always; }}
  .chapter-header {{
    border-bottom: 2px solid var(--navy);
    padding-bottom: 0.75rem;
    margin-bottom: 1.5rem;
  }}
  .chapter-eyebrow {{
    font-family: "Inter", sans-serif;
    font-size: 0.76rem;
    font-weight: 700;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: var(--accent);
    margin-bottom: 0.3rem;
  }}
  .chapter-title {{
    font-family: "Inter", sans-serif;
    font-size: 1.75rem;
    font-weight: 800;
    color: var(--navy);
    margin: 0;
    line-height: 1.22;
  }}

  h1, h2, h3, h4 {{
    font-family: "Inter", sans-serif;
    color: var(--navy);
    page-break-after: avoid;
    margin-top: 1.6em;
    margin-bottom: 0.5em;
  }}
  h2 {{
    font-size: 1.24rem;
    border-bottom: 1px solid #e2e8f0;
    padding-bottom: 0.25rem;
    color: #0f172a;
  }}
  h3 {{ font-size: 1.06rem; color: #1e3a8a; }}
  h4 {{ font-size: 0.96rem; color: #334155; }}

  p {{ margin: 0.65em 0; text-align: left; }}
  ul, ol {{ margin: 0.5em 0 0.8em 0; padding-left: 1.5rem; }}
  li {{ margin-bottom: 0.25em; }}

  /* Booktabs-style Tables */
  table {{
    border-collapse: collapse;
    width: 100%;
    margin: 1.1rem 0;
    font-family: "Inter", sans-serif;
    font-size: 0.86rem;
    page-break-inside: avoid;
  }}
  thead tr {{
    border-top: 2px solid var(--navy);
    border-bottom: 1.5px solid var(--navy);
    background: #f1f5f9;
  }}
  th, td {{
    padding: 0.48rem 0.65rem;
    text-align: left;
    vertical-align: top;
    border-bottom: 1px solid #e2e8f0;
  }}
  tbody tr:nth-child(even) {{ background: #f8fafc; }}
  tbody tr:last-child {{ border-bottom: 2px solid var(--navy); }}

  /* Code Blocks */
  pre {{
    font-family: "DejaVu Sans Mono", Consolas, monospace;
    background: var(--code-bg);
    border: 1px solid #e2e8f0;
    border-left: 4px solid var(--accent);
    border-radius: 4px;
    padding: 0.8rem 1rem;
    font-size: 0.82rem;
    line-height: 1.45;
    white-space: pre-wrap;
    word-break: break-word;
    page-break-inside: avoid;
  }}
  code {{
    font-family: "DejaVu Sans Mono", Consolas, monospace;
    background: #f1f5f9;
    padding: 0.1rem 0.3rem;
    border-radius: 3px;
    font-size: 0.86em;
  }}
  pre code {{ background: none; padding: 0; font-size: inherit; }}

  /* Callouts */
  blockquote {{
    border-left: 4px solid var(--accent);
    background: var(--accent-soft);
    margin: 1rem 0;
    padding: 0.7rem 1rem;
    border-radius: 0 4px 4px 0;
    color: #1e293b;
    page-break-inside: avoid;
  }}
  blockquote p {{ margin: 0.25em 0; }}

  .katex-display {{ overflow-x: auto; overflow-y: hidden; padding: 0.35rem 0; page-break-inside: avoid; }}

  @media print {{
    body {{ max-width: none; padding: 0; font-size: 10pt; line-height: 1.6; }}
    .cover-page {{ min-height: 245mm; }}
    a {{ color: inherit; text-decoration: none; }}
    .toc-columns {{ column-count: 2; }}
  }}
</style>
</head>
<body>

<section class="cover-page">
  <div>
    <span class="cover-badge">First-Principles Edition &bull; GATE 2028</span>
    <h1 class="cover-title">GATE COMPLETE<br>CS + DA</h1>
    <div class="cover-subtitle">Comprehensive Preparation Textbook &amp; Problem Compendium</div>
    <p class="cover-desc">
      A unified, self-contained academic textbook covering the complete <strong>Computer Science &amp; Information Technology (CS)</strong>,
      <strong>Data Science &amp; Artificial Intelligence (DA)</strong>, and <strong>General Aptitude (GA)</strong> syllabi from first principles through GATE-level mastery.
    </p>
  </div>
  <div class="cover-meta-grid">
    <div><strong>Syllabus Baseline</strong>Official GATE 2027 (IIT Madras)</div>
    <div><strong>Scope</strong>{chapter_num} Chapters &bull; 7 Parts &bull; 124 Syllabus IDs</div>
    <div><strong>Verified PYQs</strong>285 Official Questions (153 CS + 132 DA)</div>
    <div><strong>Assessments</strong>Original Practice, Subject Tests &amp; Full Mocks</div>
  </div>
</section>

<section class="toc-page">
  <h2 class="toc-heading">Table of Contents</h2>
  <div class="toc-columns">
    {''.join(toc_html_items)}
  </div>
</section>

{''.join(body_html_parts)}

</body>
</html>
"""
math_rendered_map = render_math_batch(math_registry)
if math_rendered_map:
    math_pattern = re.compile("|".join(re.escape(k) for k in math_rendered_map))
    html_doc = math_pattern.sub(lambda m: math_rendered_map[m.group(0)], html_doc)
print(f"Pre-rendered {len(math_rendered_map)} unique KaTeX expressions.")
html_out.write_text(html_doc, encoding="utf-8")
print(f"Built {md_out.name}: {len(full_md.splitlines())} lines, {chapter_num} chapters, {len(missing_files)} missing.")

pdf_out = OUT_DIR / "GATE_CS_DA_COMPLETE_BOOK.pdf"

# Extract the <head>...</head> CSS template for chunked PDF rendering (suppress CSS page counter; PyMuPDF stamps "Page X of Y")
head_end_idx = html_doc.index("</head>") + len("</head>")
html_head = html_doc[:head_end_idx]
katex_css_abs = f"file://{OUT_DIR}/assets/katex/katex.min.css"
pdf_head = html_head.replace('href="assets/katex/katex.min.css"', f'href="{katex_css_abs}"').replace(
    'content: "Page " counter(page);', "content: none;"
)
pdf_head_body = re.sub(r"@page\s*:first\s*\{[\s\S]*?\n  \}", "", pdf_head)

cover_toc_html = html_doc[html_doc.index("<body>") + len("<body>"):html_doc.index('<section class="part-page"')]

def apply_math(fragment: str) -> str:
    if not math_rendered_map:
        return fragment
    return math_pattern.sub(lambda m: math_rendered_map[m.group(0)], fragment)

def render_chunk_pdf(chunk_html_path: Path, chunk_pdf_path: Path) -> None:
    cmd = [
        "google-chrome",
        "--headless",
        "--disable-gpu",
        "--no-sandbox",
        "--no-pdf-header-footer",
        f"--print-to-pdf={chunk_pdf_path}",
        f"file://{chunk_html_path}",
    ]
    subprocess.run(cmd, capture_output=True, text=True, timeout=120, check=True)

# Batch chunk_items into groups of ~10 items so each Chrome render finishes in a few seconds
BATCH_SIZE = 10
batches = [chunk_items[i:i + BATCH_SIZE] for i in range(0, len(chunk_items), BATCH_SIZE)]

merged_pdf = fitz.open()
toc_entries = []  # [level, title, page_1_based]

with tempfile.TemporaryDirectory(dir=OUT_DIR) as tmp_dir_str:
    tmp_dir = Path(tmp_dir_str)

    # 1. Cover + TOC chunk
    cover_html_path = tmp_dir / "chunk_000.html"
    cover_pdf_path = tmp_dir / "chunk_000.pdf"
    cover_html_path.write_text(f"{pdf_head}\n<body>\n{cover_toc_html}\n</body>\n</html>", encoding="utf-8")
    render_chunk_pdf(cover_html_path, cover_pdf_path)
    with fitz.open(cover_pdf_path) as cdoc:
        merged_pdf.insert_pdf(cdoc)
    print(f"Rendered Cover + TOC ({len(merged_pdf)} pages).")

    # 2. Content batches
    for b_idx, batch in enumerate(batches, 1):
        batch_body = apply_math("\n".join(frag for _, _, frag in batch))
        b_html_path = tmp_dir / f"chunk_{b_idx:03d}.html"
        b_pdf_path = tmp_dir / f"chunk_{b_idx:03d}.pdf"
        b_html_path.write_text(f"{pdf_head_body}\n<body>\n{batch_body}\n</body>\n</html>", encoding="utf-8")
        render_chunk_pdf(b_html_path, b_pdf_path)

        start_page_0 = len(merged_pdf)
        with fitz.open(b_pdf_path) as bdoc:
            # Locate each part/chapter start page within this batch for PDF outline bookmarks
            for kind, title, _ in batch:
                if kind == "part":
                    part_num_str = title.split(":", 1)[0].strip() if ":" in title else title
                    search_key = title.split(": ", 1)[-1]
                    level = 1
                else:
                    ch_prefix = title.split(".", 1)[0].strip()
                    search_key = f"CHAPTER {ch_prefix}"
                    level = 2
                found_page = start_page_0 + 1
                for p_i in range(len(bdoc)):
                    txt = bdoc[p_i].get_text("text")
                    if search_key in txt:
                        found_page = start_page_0 + p_i + 1
                        break
                toc_entries.append([level, title, found_page])
            merged_pdf.insert_pdf(bdoc)
        print(f"Rendered batch {b_idx}/{len(batches)} (total pages: {len(merged_pdf)}).")

# Stamp "Page X of Y" footer on all pages after the cover page
total_pages = len(merged_pdf)
for p_idx in range(1, total_pages):
    page = merged_pdf[p_idx]
    rect = page.rect
    footer_text = f"Page {p_idx + 1} of {total_pages}"
    tw = fitz.get_text_length(footer_text, fontname="helv", fontsize=8.5)
    x = (rect.width - tw) / 2.0
    y = rect.height - 28  # ~10mm from bottom
    page.insert_text((x, y), footer_text, fontname="helv", fontsize=8.5, color=(0.278, 0.333, 0.412))

if toc_entries:
    merged_pdf.set_toc(toc_entries)

merged_pdf.save(pdf_out, garbage=3, deflate=True)
merged_pdf.close()

size_mb = pdf_out.stat().st_size / (1024 * 1024)
print(f"Built {pdf_out.name}: {total_pages} pages, {size_mb:.2f} MB, {len(toc_entries)} bookmarks.")
