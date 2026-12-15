---
name: paper-literature-review
description: Collect, archive and read about one hundred full-text SCI/SCIE/SSCI journal papers (plus conference papers and preprints as the target journal allows) on a confirmed topic, record each in structured notes with a documented search trail and a method-performance evidence table, and synthesise the streams into a gap statement, anchor-paper candidates and design revisions. Use after the topic is confirmed and before the research design is frozen or any section is drafted. Do not use for abstract-level prior-work tables or for writing the literature section itself.
---

# Paper Literature Review

The review exists to make the study's difference visible and to test the design against what has been done. It is based only on papers whose full text was obtained, archived and read.

Apply the repository's [working principles](../../PRINCIPLES.md) throughout.

## Workflow

1. Define the streams of literature the topic sits between (typically three to five) and the questions the review must answer: where the gap is, which methods are standard, which papers are closest, which journal and anchor paper fit. Write the protocol before searching: databases, search strings, period, inclusion and exclusion rules, and whether conference papers and preprints are in scope for the target journal ([principle 4](../../PRINCIPLES.md)).
2. Collect candidates in parallel, one agent per stream, from Crossref, publisher sites and reference lists of key papers. Keep a bibliography file with DOI, journal, indexing status, stream, priority and status. SCI, SCIE or SSCI journal articles are the core of the review; conference papers [C] and preprints [P] count as [principle 4](../../PRINCIPLES.md) sets for the target journal, and reports are read for context only. Log every search (date, database, string, hits) and every screening decision with its reason, so the trail from hits to included papers can be counted. After the keyword searches, run backward (reference lists) and forward (citing papers) searches from the core papers of each stream (Webster & Watson, 2002), so the review does not stay inside the few papers a keyword search keeps returning.
3. Obtain full texts in this order: open-access or publisher HTML reachable from the environment, author manuscripts and arXiv versions, then the user's institutional access (the user's own browser session or a download list). Never bypass robot checks or change browser settings; ask the user once, with the list.
4. Archive every PDF under the project's literature folder with a DOI-to-file index, and record the version read (published, accepted manuscript, arXiv, working paper). A number quoted from a non-published version carries a verify flag until the published version is checked.
5. Apply the stop rule: a paper that cannot be obtained after reasonable attempts is skipped. Collect only the must-have ones (DOI, title, reason) and hand them to the user in one list; do not ask paper by paper.
6. Read each obtained paper in full and write a structured record: question, method, data, matching or settlement rule where relevant, key findings with numbers, limitations and stated future work, relation to this study, and uncertainty about the record itself.
7. Synthesise: an evidence table by stream; a method-performance evidence table (which method beat which baseline, on what data, by how much, and why, in the authors' words) with a note on which method wins under which data conditions ([principle 26](../../PRINCIPLES.md)); a count of papers that name this study's gap as future work; the closest papers and any competing preprints; anchor-paper candidates from the target journal; and a numbered list of design revisions, each tied to the papers that motivate it.
8. Check reference depth before delivering ([principle 27](../../PRINCIPLES.md)): from five to ten recent articles of the target journal, record the reference count, the share from the last five years, and the share from the target journal; compare the review's read-and-usable papers per stream against that profile and keep searching where a stream is thin.
9. Deliver the review document with the plain-language framing paragraph first, then the recommendations. The user decides which revisions to adopt; record the decision, the archive status and the verify list in memory.

## References to read when needed

- Protocol, search log, collection, archiving and the stop rule: [references/collection-and-archiving.md](references/collection-and-archiving.md)
- Reading records, evidence tables and synthesis: [references/reading-records-and-synthesis.md](references/reading-records-and-synthesis.md)

## Boundary

The review ends with the gap statement, anchor candidates and design revisions. Changing the model, rerunning experiments and drafting the literature section belong to paper-data-analysis and paper-writing. Papers not obtained are never cited; papers not read are never summarised as if read.
