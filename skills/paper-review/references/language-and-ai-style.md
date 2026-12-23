# Language and AI-style check

Run this check in the review stage on the whole manuscript, the abstract, highlights and cover letter, after the content is stable and again on the final submission files. The aim is prose that carries this paper's own content in the target journal's register, with any AI assistance disclosed. It is not a way to hide AI use and it is not a detector score.

Origin. The author gave a textbook on writing English papers with ChatGPT (Kwak, Choi, Kim, Nam, Ma and Kim, 2025, *챗GPT를 활용한 영어과학논문작성법*, revised edition, Geobooks) and asked for its advice on writing that does not read as AI-generated to become a review-stage skill. The book's points were checked against the studies below; where the data disagreed with the book, the data were followed.

## Stance

- Disclose, do not conceal. The publisher's policy decides what must be declared (step 6). A paper was retracted from *Physica Scripta* in 2023 because ChatGPT had been used without disclosure, which the "Regenerate response" label left in the text revealed (book, pp. 11–14).
- Do not rewrite to pass an AI detector. Seven GPT detectors labelled 61.3% of essays by non-native English writers as AI-written while classifying essays by US students almost perfectly, and asking ChatGPT to "elevate" a text with literary language brought detection close to zero (Liang et al., 2023). A detector score therefore penalises a Korean author's plain English and rewards ornate vocabulary, which is itself the most visible sign of LLM editing (step 2). The checks below look at the text, not at a score.
- Vagueness is the main tell, more than any single word. Blinded reviewers identified 68% of ChatGPT-generated abstracts, and they described the ones they suspected as "vaguer and more formulaic" (Gao et al., 2023).

## Steps

Run `scripts/ai_style_check.py` first. It covers steps 1–3 by code and writes a report; read and rewrite by hand for steps 2–5.

```
python scripts/ai_style_check.py --manuscript <files> --benchmark <folder> --out ai_style_report.md
```

The benchmark folder holds five to ten articles of the target journal published before 2023 (before ChatGPT), ideally the key papers already chosen in the writing stage. The script accepts .tex, .md, .txt, .docx and .pdf.

1. Chat residue: zero tolerance. Strings that only a pasted chatbot answer leaves ("Regenerate response", "As an AI language model", "Certainly!", "Here is the revised …", "I hope this helps", "Let me know if", "Key Improvements:", "[insert …]", "[Your Name]", markdown bold) fail the check with exit status 1; put the script in the package build so that the build stops. The *PLOS ONE* retraction in the book (pp. 15–17) combined such a label with references that did not exist. Tool names (ChatGPT, GPT-4, Claude, DeepL, Grammarly …) are listed separately: they belong in the AI-use declaration and, if a tool was part of the method, in Methods; anywhere else they need a reason.

2. Excess style words, judged against the target journal. The word list (`references/ai-style-words.csv`) is built by `scripts/build_style_words.py` from the public data of Kobak et al. (2025), who found that at least 13.5% of 2024 PubMed abstracts were processed with LLMs and that the words that rose were style words (66% verbs, 14% adjectives), not content words: rare ones such as *delves* (28 times the expected 2024 frequency), *underscores* (13.8), *showcasing* (10.7), *meticulously*, *intricate*, *realm*, *pivotal*, and common ones such as *crucial*, *potential*, *findings*, *additionally*, *comprehensive*, *insights*, *notably*. Liang et al. (2025) found the same pattern in 1.1 million arXiv, bioRxiv and Nature-portfolio papers (*realm*, *intricate*, *showcasing*, *pivotal*). The book's own list of 18 words (p. 67) was checked against the same data: 15 rose in 2024; *certain* (ratio 1.00), *establish* (1.02) and the base form *aim* (0.88) did not, so they are not in the list.
   Do not ban words: *findings* and *within* are ordinary in any journal. A word is flagged for reading when it occurs at least twice, its rate per 1,000 words exceeds the highest rate in any benchmark article, and is more than twice the benchmark mean. For a flagged word, replace the general verb with what actually happened ("underscores the crucial role of X" → "X lowered the cost by 4%"), or keep it if it is the precise term. Words not flagged are left alone.

3. Sentence-final present-participle clauses. The book asks for no present-participle clauses (pp. 25, 67–68), and the excess words above are dominated by -ing forms (*showcasing*, *underscoring*, *enhancing*, *offering*, *leveraging*). The script counts clauses of the form ", V-ing …" per 1,000 words and compares the rate with the benchmark range. When the rate is above the range, rewrite the clauses that hide the subject or the logical link: "We pool the series, enabling cross-learning" → "We pool the series so that the model can learn across products." Keep a participle that is the clearest form. Stacked nominalisations ("the implementation of the evaluation of …") are rewritten with a verb in the same pass.

4. Specific content in every sentence. Read the abstract, introduction and conclusion sentence by sentence. Each sentence carries this paper's number, data, method, comparison or a citation; a sentence that could stand in any paper on the topic ("With the rapid development of …", "plays a crucial role in …", "making it a promising approach for …") is cut or rewritten from the results. Length is never added by asking a model to "make it longer" or for "twenty synonyms" (book, pp. 57–66): the book's own outputs from those prompts are made of exactly these sentences, and paragraph length follows the key papers (principle 14).

5. Intensifiers and novelty claims. *crucial*, *pivotal*, *groundbreaking*, *revolutionize*, *remarkable*, *novel*, "first" and "to the best of our knowledge" are kept only where a number or the literature record supports them; a "first" claim cites the search that established it (principles 2 and 26) and the ledger records it.

6. AI-use declaration from a log. The writing stage keeps a log of AI assistance (tool, version, section, purpose, what the author changed). The review stage writes the declaration from the log, in the publisher's form, read from the publisher's policy page on the day of the check. For Elsevier journals (policy updated December 2026): a separate section titled "Declaration of generative AI and AI-assisted technologies in the manuscript preparation process" that starts "During the preparation of this work, the author(s) used [NAME OF TOOL / SERVICE] in order to [REASON]"; basic grammar, spelling and punctuation checks need no declaration, substantive changes to sentence structure or organisation do; AI used in the research itself is described in Methods with name, version and developer; general-purpose generative AI is not used for graphical abstracts. The declaration must match the log; a declaration narrower than the use is the failure that led to retraction.

7. Overlap and self-overlap. Run the publisher's similarity check if the author has access (iThenticate, Turnitin). The book's rule of thumb is below 20% overall and at most 3% from any single source (pp. 136, 140); it is a rule of thumb, not a journal standard, and the journal's own threshold governs where one is stated. Check separately that Methods, data and background paragraphs do not repeat the author's own earlier papers verbatim; rewrite and cite instead.

## What not to adopt from the book

- Expanding text with "make a longer abstract" or "expand within 250 words", or choosing from lists of model-generated synonyms (pp. 57–66): this produces the excess vocabulary of step 2 and conflicts with principle 14.
- Deleting references to lower the similarity score (p. 137): conflicts with principle 30; the book gives no evidence for it.
- Citing likely reviewers, or citing three recent papers of the target journal for that reason (pp. 112, 168): citations carry evidence only; the target-journal share is managed through the reference profile of principle 30.
- Adding DOIs or choosing journals with ChatGPT (pp. 46, 143): in the book's own example only six of ten references received a valid DOI. References are built by code from reading records, journals from official pages.

## Report

Add to the review report: the script output, the flagged words and clauses with the change made or the reason for keeping them, the sentences rewritten in step 4, the claims checked in step 5, the declaration text and the log it came from, and the overlap result. On the first IJF manuscript (7,277 words) the script found no residue, 1.0 excess style words per 1,000 words against 0.5–5.8 in eight IJF articles from 1992–2022, one flagged word (*dependable*, twice) and 1.24 participle clauses per 1,000 words against a benchmark maximum of 3.23.

## Sources

- Gao, C. A., Howard, F. M., Markov, N. S., Dyer, E. C., Ramesh, S., Luo, Y., & Pearson, A. T. (2023). [Comparing scientific abstracts generated by ChatGPT to real abstracts with detectors and blinded human reviewers](https://doi.org/10.1038/s41746-023-00819-6). *npj Digital Medicine*, 6, 75.
- Kobak, D., González-Márquez, R., Horvát, E.-Á., & Lause, J. (2025). [Delving into LLM-assisted writing in biomedical publications through excess vocabulary](https://doi.org/10.1126/sciadv.adt3813). *Science Advances*, 11(27), eadt3813. Data and code: [berenslab/llm-excess-vocab](https://github.com/berenslab/llm-excess-vocab).
- Liang, W., Yuksekgonul, M., Mao, Y., Wu, E., & Zou, J. (2023). [GPT detectors are biased against non-native English writers](https://doi.org/10.1016/j.patter.2023.100779). *Patterns*, 4(7), 100779.
- Liang, W., Zhang, Y., Wu, Z., Lepp, H., Ji, W., Zhao, X., Cao, H., Liu, S., He, S., Huang, Z., Yang, D., Potts, C., Manning, C. D., & Zou, J. (2025). [Quantifying large language model usage in scientific papers](https://doi.org/10.1038/s41562-025-02273-8). *Nature Human Behaviour*.
- Elsevier. [Generative AI policies for journals](https://www.elsevier.com/about/policies-and-standards/generative-ai-policies-for-journals), read 18 December 2026.
- Kwak, S., Choi, Y., Kim, H., Nam, Y., Ma, J., & Kim, J. (2025). *챗GPT를 활용한 영어과학논문작성법* [Writing English scientific papers with ChatGPT, revised edition, in Korean]. Geobooks.
