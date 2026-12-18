"""Build the excess-style-word list used by ai_style_check.py.

Source: Kobak, Gonzalez-Marquez, Horvat and Lause (2025), "Delving into
LLM-assisted writing in biomedical publications through excess vocabulary",
Science Advances 11(27), eadt3813, https://doi.org/10.1126/sciadv.adt3813.
Data: https://github.com/berenslab/llm-excess-vocab (results/excess_words.csv
and results/yearly-counts.csv.gz; the last row of the counts file holds the
number of abstracts per year).

The 2024 excess of each word is computed as in the paper: the expected 2024
frequency q extrapolates the 2021-2022 trend over two years,
q = p2022 + 2 * max(p2022 - p2021, 0); ratio r = p2024 / q and gap
delta = p2024 - q. Check: this reproduces r = 28.0 for "delves", 13.8 for
"underscores" and 10.7 for "showcasing" reported in the paper.

A word is kept when the authors classified it as a style word (not a content
word), it is not a pronoun, preposition, determiner or conjunction, and either
r >= 2 with a 2024 frequency of at least 0.02% of abstracts, or delta >= 1
percentage point with r >= 1.5. Words from the book list (Kwak et al. 2025,
p. 67) are kept when the data show any excess (r > 1.2) for a style word,
and marked "book".

Usage:
    git clone --depth 1 https://github.com/berenslab/llm-excess-vocab ev
    python build_style_words.py ev ../references/ai-style-words.csv
"""
import csv
import gzip
import sys
from pathlib import Path

DROP_POS = {"pronoun", "preposition", "determiner", "conjunction"}
BOOK = {
    "additionally", "establish", "establishes", "subsequently", "leveraging",
    "leverage", "leverages", "address", "addresses", "addressing",
    "maintaining", "aim", "aims", "mitigate", "mitigating", "certain", "offer",
    "offers", "offering", "crucial", "realm", "employ", "employs", "employed",
    "employing", "showcase", "showcases", "showcasing", "enhance", "enhances",
    "enhancing", "underscore", "underscores", "underscoring", "ensure",
    "ensures", "ensuring", "utilize", "utilizes", "utilizing", "utilized",
}


def main(data_dir: str, out_path: str) -> None:
    data = Path(data_dir) / "results"
    style = {}
    with open(data / "excess_words.csv", newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if row["type"] == "style" and row["part_of_speech"] not in DROP_POS:
                style[row["word"]] = row["part_of_speech"]
    with gzip.open(data / "yearly-counts.csv.gz", "rt", encoding="utf-8") as f:
        rows = list(csv.reader(f))
    header, body, totals = rows[0], rows[1:-1], rows[-1]
    col = {y: header.index(y) for y in ("2021", "2022", "2024")}
    tot = {y: float(totals[i]) for y, i in col.items()}
    out = []
    for r in body:
        word = r[0]
        if word not in style:
            continue
        p = {y: float(r[i]) / tot[y] for y, i in col.items()}
        q = p["2022"] + 2 * max(p["2022"] - p["2021"], 0.0)
        if q <= 0:
            continue
        ratio, gap = p["2024"] / q, (p["2024"] - q) * 100
        kobak = (ratio >= 2 and p["2024"] * 100 >= 0.02) or (gap >= 1 and ratio >= 1.5)
        book = word in BOOK and ratio > 1.2
        if kobak or book:
            src = "kobak+book" if kobak and word in BOOK else ("kobak" if kobak else "book")
            out.append((word, round(ratio, 2), round(gap, 3), style[word], src))
    out.sort(key=lambda t: -t[1])
    with open(out_path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["word", "ratio_2024", "gap_pp_2024", "pos", "source"])
        w.writerows(out)
    print(f"{len(out)} words written to {out_path}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
