#!/usr/bin/env python3
"""Build the Python library notebook with LuaLaTeX."""

import argparse
import ast
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
PARTIAL_CLASSES = {
    "data_structure/TupleSegtree.py": ("TupleSegtree", {"__init__", "add"}),
    "data_structure/TupleLazySegtree.py": (
        "TupleLazySegtree", {"__init__", "_push", "apply"}
    ),
}


def notebook_code(path, relative):
    code = path.read_text(encoding="utf-8")
    if relative.as_posix() not in PARTIAL_CLASSES:
        return code

    class_name, method_names = PARTIAL_CLASSES[relative.as_posix()]
    cls = next(
        node for node in ast.parse(code).body
        if isinstance(node, ast.ClassDef) and node.name == class_name
    )
    lines = code.splitlines(keepends=True)
    # Keep the instructions, Columns classes, and target class declaration.
    parts = ["".join(lines[:cls.lineno]).rstrip()]
    found = set()
    for method in cls.body:
        if not isinstance(method, ast.FunctionDef) or method.name not in method_names:
            continue
        start = method.lineno - 1
        # Include comments immediately above the selected method.
        while start > cls.lineno and lines[start - 1].lstrip().startswith("#"):
            start -= 1
        parts.append("".join(lines[start:method.end_lineno]).rstrip())
        found.add(method.name)
    if found != method_names:
        raise ValueError(f"Missing notebook methods in {relative}: {method_names - found}")
    return "\n\n".join(parts) + "\n"


def escape(text):
    replacements = {
        "\\": r"\textbackslash{}",
        "&": r"\&",
        "%": r"\%",
        "$": r"\$",
        "#": r"\#",
        "_": r"\_",
        "{": r"\{",
        "}": r"\}",
        "~": r"\textasciitilde{}",
        "^": r"\textasciicircum{}",
    }
    return "".join(replacements.get(c, c) for c in text)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output", type=Path, default=ROOT / "algorithm_library/python/notebook.pdf"
    )
    parser.add_argument("--force", action="store_true", help="rebuild even if unchanged")
    parser.add_argument("--stage", action="store_true", help="stage the PDF for commit")
    args = parser.parse_args()
    output = args.output.resolve()
    source = ROOT / "algorithm_library/python"
    exclude_file = ROOT / "tools/notebook-exclude.txt"
    excluded = {
        line.strip()
        for line in exclude_file.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.lstrip().startswith("#")
    }

    def file_order(path):
        relative = path.relative_to(source)
        priority = (
            0
            if relative.parent == Path(".")
            else 1
            if relative.parts[0] == "gen"
            else 2
        )
        return priority, relative.as_posix()

    python_files = sorted(
        (
            path
            for path in source.rglob("*.py")
            if path.relative_to(source).as_posix() not in excluded
        ),
        key=file_order,
    )
    runners = [source.parent / name for name in ("stress", "stress-spj", "stress-judge")]
    files = [
        path
        for path in [*runners, *python_files]
        if path.relative_to(ROOT).as_posix() not in excluded
    ]
    if not files:
        parser.error("No notebook sources found")

    # Check contents rather than mtimes: pre-commit temporarily restores files.
    digest = hashlib.sha256()
    for path in [Path(__file__).resolve(), exclude_file, *files]:
        digest.update(path.relative_to(ROOT).as_posix().encode())
        digest.update(b"\0")
        digest.update(path.read_bytes())
        digest.update(b"\0")
    source_hash = digest.hexdigest()
    cache_key = hashlib.sha256(str(output).encode()).hexdigest()
    cache_path = ROOT / "build/notebook" / f"{cache_key}.json"
    try:
        cache = json.loads(cache_path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        cache = {}
    if (
        not args.force
        and isinstance(cache, dict)
        and cache.get("source") == source_hash
        and output.is_file()
        and cache.get("pdf") == hashlib.sha256(output.read_bytes()).hexdigest()
    ):
        if args.stage:
            subprocess.run(["git", "-C", str(ROOT), "add", "--", str(output)], check=True)
        print(f"Up to date: {output}")
        return

    if not shutil.which("lualatex"):
        parser.error("lualatex is required (see README.md)")
    from pygments import highlight
    from pygments.formatters import LatexFormatter
    from pygments.lexers import BashLexer, PythonLexer

    # Suppress volatile PDF metadata, including the trailer ID derived from
    # the randomly named temporary build directory.
    preamble = r"""\pdfvariable suppressoptionalinfo 767\relax
\documentclass[a4paper,9pt,twocolumn]{extarticle}
\usepackage[left=10mm,right=6mm,top=7mm,bottom=8mm,footskip=5mm]{geometry}
\usepackage{luatexja-fontspec}
\setmainjfont{IPAexGothic}
\setsansjfont{IPAexGothic}
\setmonojfont{IPAexGothic}
\usepackage{fvextra}
\makeatletter
% Give empty source lines a 4 pt box and keep their line numbers.
\let\NotebookCodeLine\FV@ListProcessLine@Break
\def\FV@ListProcessLine@Break#1{%
  \if\relax\detokenize{#1}\relax
    \hbox to \hsize{\kern\leftmargin\FV@LeftListNumber
      \vrule width 0pt height 3pt depth 1pt\hfil}%
    \baselineskip\z@\lineskip\z@
  \else
    \NotebookCodeLine{#1}%
  \fi
}
\makeatother

\usepackage{xcolor}
\usepackage{fancyhdr}
\usepackage[hidelinks,unicode]{hyperref}
\pagestyle{fancy}
\fancyhf{}
\renewcommand{\headrulewidth}{0pt}
\fancyfoot[R]{\fontsize{11}{13}\selectfont\thepage}
\setlength{\columnsep}{5mm}

\makeatletter
\renewcommand\section{\@startsection{section}{1}{\z@}
  {-2.1ex plus -.5ex minus -.2ex}{1.1ex plus .2ex}{\normalfont\Large\bfseries}}
\renewcommand\subsection{\@startsection{subsection}{2}{\z@}
  {-1.7ex plus -.4ex minus -.2ex}{.65ex plus .15ex}{\normalfont\large\bfseries}}
\makeatother
\setcounter{tocdepth}{2}
\begin{document}
\pdfbookmark[0]{Python Algorithm Library}{title}
\makeatletter
\@starttoc{toc}
\makeatother
"""
    with tempfile.TemporaryDirectory(prefix="python-notebook-") as directory:
        work = Path(directory)
        formatter = LatexFormatter(
            style="friendly",
            verboptions=r"fontsize=\fontsize{9.5}{9.5}\selectfont,numbers=left,numbersep=3pt,breaklines=true,breakanywhere=true,tabsize=4",
        )
        parts = [
            preamble.replace(
                r"\begin{document}",
                formatter.get_style_defs() + "\n" + r"\begin{document}",
            )
        ]
        category = None
        template_group = "Templates, gen, ランテス"
        for path in files:
            if path.parent == source.parent:
                relative = Path(path.name)
                group = template_group
                lexer = BashLexer()
            else:
                relative = path.relative_to(source)
                group = relative.parent.as_posix()
                if group in {".", "gen"}:
                    group = template_group
                lexer = PythonLexer()
            if group != category:
                category = group
                parts.append(
                    r"\section{"
                    + escape(group)
                    + "}\n"
                )
            title = path.name
            if relative.as_posix() in PARTIAL_CLASSES:
                title += "（差分）"
            parts.append(r"\subsection{" + escape(title) + "}\n")
            # Pygments escapes TeX characters; source code is never executed.
            parts.append(
                highlight(notebook_code(path, relative), lexer, formatter)
            )
        parts.append(r"\end{document}")
        (work / "notebook.tex").write_text("".join(parts), encoding="utf-8")
        # Lay out the table of contents before reading its updated page numbers.
        for _ in range(3):
            result = subprocess.run(
                [
                    "lualatex",
                    "-interaction=nonstopmode",
                    "-halt-on-error",
                    "notebook.tex",
                ],
                cwd=work,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                env={**os.environ, "SOURCE_DATE_EPOCH": "0", "FORCE_SOURCE_DATE": "1"},
            )
            if result.returncode:
                raise SystemExit(result.stdout)
        output.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(work / "notebook.pdf", output)
    cache_path.parent.mkdir(parents=True, exist_ok=True)
    cache_path.write_text(
        json.dumps({"source": source_hash, "pdf": hashlib.sha256(output.read_bytes()).hexdigest()}),
        encoding="utf-8",
    )
    if args.stage:
        subprocess.run(["git", "-C", str(ROOT), "add", "--", str(output)], check=True)
    print(f"Created {output} ({len(files)} files)")


if __name__ == "__main__":
    main()
