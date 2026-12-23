# Reading records and synthesis

## One record per paper

- Question and setting (country, market, decision-maker).
- Method and data, including the matching, settlement or evaluation rule when the topic depends on it.
- Key findings as numbers with units, copied from the text, tables or figures; say which.
- Limitations and future work in the authors' own terms; mark explicitly whether they name this study's gap.
- Relation to this study: same data, same method, same question, or a result the design must accommodate.
- Uncertainty about the record: truncated reading, figures read from an image, non-published version.

Records are what every later stage cites from. If a sentence in the manuscript cannot be traced to a record, it is rewritten or dropped.

## Concept matrix

Group papers by concept, not by author: rows are papers, columns are the concepts the review is organised around, so the streams and their overlaps are visible at a glance (Webster & Watson, 2002).

## Method-performance evidence table

The most important table for the design ([principle 29](../../../PRINCIPLES.md)). One row per paper that reports a method comparison:

| Paper (flag) | Object and data | Proposed method | Baselines | Metric | Difference (number) | Why it did better (authors' explanation) | Statistical test | Limitation |
|---|---|---|---|---|---|---|---|---|

Below it, a short note on which method wins under which data conditions (length, frequency, intermittency, covariates, scale) and why. Every method choice in the research design cites rows of this table; a choice with no row is labelled as the author's judgement. Keep the table as CSV generated from the reading records ([principle 6](../../../PRINCIPLES.md)), not as a hand-edited spreadsheet.

## Reference-depth profile

Before synthesis, build a profile from five to ten recent articles in the target journal on related topics: number of references, share from the last five years, share from the target journal, and the main streams cited. It sets the target for the manuscript's reference list and tells the review where more reading is needed. Keep it as a small table generated from the counted lists.

## Synthesis

1. Evidence table by stream with one line per paper and the finding that matters for this study, plus the method-performance table above.
2. Gap count: how many authors state the gap as future work, and which papers are closest; a competing preprint is named, with what it lacks.
3. Anchor candidates: papers in the target journal whose data-to-results structure matches this study (see paper-writing).
4. Design revisions: each one a sentence of what changes, why, and which papers motivate it. In practice a review of about one hundred papers produced four revisions (a second decision rule as baseline, error characterised on several axes instead of one, two storage operating modes, and a price sensitivity with a break-even), and the first-round results were recomputed under the revised design.
5. Gap sentences: each one tied to the limitations in the evidence table or to the future work named in review papers, with the papers cited.
6. Verify list: non-published versions quoted, journals pending indexing checks, primary sources (rules, notices, prices) still to be cited.

## Sources

- Webster, J., & Watson, R. T. (2002). Analyzing the past to prepare for the future: Writing a literature review. *MIS Quarterly*, 26(2), xiii–xxiii.
