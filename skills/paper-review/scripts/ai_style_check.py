"""Language and AI-style check for a manuscript (paper-review skill).

What it does
  1. Chat residue: strings that only a pasted chatbot answer leaves behind
     ("Regenerate response", "As an AI language model", "[insert ...]").
     Any hit makes the script exit with status 1, so a build can stop on it.
  2. Excess style words: rate per 1,000 words of each word in
     ../references/ai-style-words.csv, compared with benchmark articles of
     the target journal (published before 2023, before ChatGPT).
  3. Sentence-final present-participle clauses (", enabling ...",
     ", highlighting ..."), per 1,000 words, against the same benchmark.

It does not decide whether a text was written by a model, and it is not a
detector score. It lists places for the author to read and rewrite.

Usage
  python ai_style_check.py --manuscript sections/*.tex \
      --benchmark benchmark_dir [--out report.md]

Inputs may be .tex, .md, .txt, .docx or .pdf (pdf needs pdftotext).
For benchmark PDFs, the reference list is cut at the last "References"
heading so that cited titles do not count.
"""
import argparse
import csv
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
WORDS_CSV = HERE.parent / "references" / "ai-style-words.csv"

RESIDUE = [
    r"regenerate response", r"as an ai language model", r"as a language model",
    r"\bcertainly!", r"here is (?:the|a|your) (?:revised|rewritten|improved|corrected|updated)",
    r"i hope this helps", r"let me know if", r"key improvements:", r"feel free to",
    r"\[insert[^\]]*\]", r"\[your [^\]]*\]", r"\[author[^\]]*\]", r"\[citation needed\]",
    r"\*\*[^*\n]+\*\*",
]
# Tool names are allowed in the AI-use declaration and in Methods; elsewhere they need a reason.
TOOLS = [r"chatgpt", r"openai", r"\bgpt-?[345]", r"\bclaude\b", r"\bgemini\b",
         r"\bcopilot\b", r"\bdeepl\b", r"grammarly", r"\bllama\b"]
# -ing words that usually act as prepositions or fixed connectives after a comma
NOT_PARTICIPLE = {
    "including", "according", "during", "regarding", "concerning", "excluding",
    "following", "notwithstanding", "depending", "considering", "assuming", "beginning",
    "starting", "something", "nothing", "anything", "everything", "morning",
    "evening", "spring", "string", "thing", "king", "ring", "bring", "sing",
}
PARTICIPLE = re.compile(r",\s+(?:thus\s+|thereby\s+|therefore\s+)?([a-z]+ing)\b")
WORD = re.compile(r"[a-z]+(?:-[a-z]+)*")


def read_text(path: Path) -> str:
    suf = path.suffix.lower()
    if suf == ".docx":
        with zipfile.ZipFile(path) as z:
            xml = z.read("word/document.xml").decode("utf-8", "ignore")
        xml = re.sub(r"</w:p>", "\n", xml)
        return re.sub(r"<[^>]+>", "", xml)
    if suf == ".pdf":
        if not shutil.which("pdftotext"):
            sys.exit("pdftotext not found; convert PDFs to .txt first")
        txt = subprocess.run(["pdftotext", str(path), "-"], capture_output=True,
                             text=True).stdout
        cut = [m.start() for m in re.finditer(r"\n\s*References\s*\n", txt)]
        return txt[: cut[-1]] if cut else txt
    txt = path.read_text(encoding="utf-8", errors="ignore")
    if suf == ".tex":
        txt = re.sub(r"(?<!\\)%.*", "", txt)
        txt = re.sub(r"\\(?:cite[tp]?|ref|label|eqref|includegraphics|input|begin|end)\*?(\[[^\]]*\])?\{[^}]*\}", " ", txt)
        txt = re.sub(r"\$[^$]*\$", " ", txt)
        txt = re.sub(r"\\[a-zA-Z]+\*?", " ", txt)
        txt = txt.replace("{", " ").replace("}", " ")
    return txt


def load_words() -> dict:
    with open(WORDS_CSV, newline="", encoding="utf-8") as f:
        return {r["word"]: r for r in csv.DictReader(f)}


def profile(text: str, words: dict) -> dict:
    low = text.lower()
    tokens = WORD.findall(low)
    n = max(len(tokens), 1)
    counts = {}
    for t in tokens:
        if t in words:
            counts[t] = counts.get(t, 0) + 1
    parts = [m.group(1) for m in PARTICIPLE.finditer(low) if m.group(1) not in NOT_PARTICIPLE]
    return {"n": n, "counts": counts, "participles": parts,
            "style_rate": 1000 * sum(counts.values()) / n,
            "part_rate": 1000 * len(parts) / n}


def residue(path: Path, text: str, patterns: list) -> list:
    hits = []
    for i, line in enumerate(text.splitlines(), 1):
        for pat in patterns:
            if path.suffix.lower() == ".md" and pat.startswith(r"\*\*"):
                continue  # markdown drafts use bold on purpose; the .tex/.docx build is checked
            m = re.search(pat, line, flags=re.I)
            if m:
                hits.append((path.name, i, m.group(0)[:60]))
    return hits


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--manuscript", nargs="+", required=True)
    ap.add_argument("--benchmark", help="folder of target-journal articles published before 2023")
    ap.add_argument("--out")
    a = ap.parse_args()
    words = load_words()

    files = [Path(p) for p in a.manuscript]
    texts = {p: read_text(p) for p in files}
    hits = [h for p, t in texts.items() for h in residue(p, t, RESIDUE)]
    tools = [h for p, t in texts.items() for h in residue(p, t, TOOLS)]
    man = profile("\n".join(texts.values()), words)
    lines = ["# Language and AI-style check", "",
             f"Manuscript: {len(files)} file(s), {man['n']} words.", ""]

    lines += ["## 1. Chat residue (must be zero)", ""]
    lines += [f"- {f}:{i}: `{s}`" for f, i, s in hits] or ["- none"]
    lines += ["", "Tool names (fine in the AI-use declaration and Methods; check every other place):", ""]
    lines += [f"- {f}:{i}: `{s}`" for f, i, s in tools] or ["- none"]

    bench = []
    if a.benchmark:
        for p in sorted(Path(a.benchmark).iterdir()):
            if p.suffix.lower() in {".pdf", ".txt", ".md", ".docx", ".tex"}:
                bench.append((p.name, profile(read_text(p), words)))
    lines += ["", "## 2. Overall rates per 1,000 words", "",
              "| text | words | excess style words | sentence-final -ing clauses |",
              "|---|---:|---:|---:|",
              f"| manuscript | {man['n']} | {man['style_rate']:.1f} | {man['part_rate']:.2f} |"]
    for name, b in bench:
        lines.append(f"| {name[:50]} | {b['n']} | {b['style_rate']:.1f} | {b['part_rate']:.2f} |")

    lines += ["", "## 3. Words to read and rewrite", ""]
    if not bench:
        lines.append("No benchmark given: listing the most frequent excess words only, without flags. "
                     "Add five to ten target-journal articles from before 2023 to get flags.")
        lines.append("")
    lines += ["| word | count | per 1,000 | benchmark mean | benchmark max | ratio 2024 (Kobak) | source | flag |",
              "|---|---:|---:|---:|---:|---:|---|---|"]
    rows = []
    for w, c in man["counts"].items():
        rate = 1000 * c / man["n"]
        if bench:
            br = [1000 * b["counts"].get(w, 0) / b["n"] for _, b in bench]
            mean, mx = sum(br) / len(br), max(br)
            flag = c >= 2 and rate > mx and rate > 2 * mean
        else:
            mean = mx = float("nan")
            flag = False
        rows.append((flag, rate, w, c, mean, mx))
    rows.sort(key=lambda t: (not t[0], -t[1]))
    for flag, rate, w, c, mean, mx in rows[:40]:
        lines.append(f"| {w} | {c} | {rate:.2f} | {mean:.2f} | {mx:.2f} | "
                     f"{words[w]['ratio_2024']} | {words[w]['source']} | {'READ' if flag else ''} |")

    lines += ["", "## 4. Sentence-final present-participle clauses", ""]
    if man["participles"]:
        freq = {}
        for p in man["participles"]:
            freq[p] = freq.get(p, 0) + 1
        lines.append(", ".join(f"{k} ({v})" for k, v in sorted(freq.items(), key=lambda t: -t[1])))
    else:
        lines.append("none")
    if bench:
        bmax = max(b["part_rate"] for _, b in bench)
        verdict = "above" if man["part_rate"] > bmax else "within"
        lines.append("")
        lines.append(f"Manuscript {man['part_rate']:.2f} per 1,000 words; benchmark max {bmax:.2f} ({verdict} the benchmark range).")

    report = "\n".join(lines) + "\n"
    if a.out:
        Path(a.out).write_text(report, encoding="utf-8")
    print(report)
    sys.exit(1 if hits else 0)


if __name__ == "__main__":
    main()
