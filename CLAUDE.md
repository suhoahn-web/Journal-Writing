# Journal-Writing: stage order

This repository is the "Journal-Writing skill": six stage skills that take an empirical journal paper from idea to submission, and a workbench page that guides the author through them. When the user asks for paper work "with the Journal-Writing skill", or names one of the stages below, follow this file. Ignore it for work that is not about a paper.

The skills are plain files under `skills/`, so they may not appear in the list of installed skills. Open the `SKILL.md` of the current stage and follow it, and read [PRINCIPLES.md](PRINCIPLES.md) before the first stage.

## Order

| Stage | The user may call it | Skill to open | Done when the user has confirmed |
|---|---|---|---|
| 1 | Ideation, topic selection, 아이디에이션, 주제 선정 | [paper-ideation](skills/paper-ideation/SKILL.md) | one topic, its research question and its data plan |
| 2 | Literature review, 리터러처 리뷰, 선행연구 검토 | [paper-literature-review](skills/paper-literature-review/SKILL.md) | the gap statement, anchor-paper candidates and design revisions |
| 3 | Data collection, 데이터 수집 | [paper-data-collection](skills/paper-data-collection/SKILL.md) | the processed tables and the data note |
| 4 | Analysis, 데이터 분석 | [paper-data-analysis](skills/paper-data-analysis/SKILL.md) | the results document and the main claims |
| 5 | Writing, 라이팅, 원고 작성 | [paper-writing](skills/paper-writing/SKILL.md) | the assembled manuscript |
| 6 | Review, 리뷰, 투고 전 검토 | [paper-review](skills/paper-review/SKILL.md) | the submission package, after reading it through |

"Review" alone can mean stage 2 or stage 6. Decide from where the paper stands: before there is a manuscript it means the literature review.

## Workbench

Each paper has one workbench (논문 작업대), a page that shows the author the next thing to do and the manuscript paragraph by paragraph. When the user starts or resumes a paper and has none for it, set one up with [paper-workbench](skills/paper-workbench/SKILL.md) before the first step; when there is one, read what the author marked, answered and noted there first, and keep it up to date as steps start and finish. A line that begins "논문 작업대" with a step number asks for that step.

## Moving through the stages

1. For a new paper, start at stage 1. If the user names a stage, start there, but first check that the results of the earlier stages exist. If one is missing, say which one and recommend doing it first; the user decides.
2. Work on one stage at a time. At the end, show the deliverable, ask for confirmation and name the next stage. Do not start the next stage before the user confirms.
3. After each confirmation, record the finished stage, where its deliverable is and the next stage in the project's memory or notes, so that a later session continues from there.
4. Going back is allowed when a later stage shows a problem in an earlier one (for example, the data contradict the design). Say so, get the user's agreement, redo that stage and then bring the later stages up to date. Never redo an earlier stage silently.
5. The literature review comes before the design is frozen. Where `paper-data-analysis` describes a second round after the literature review, that round is for design changes that come from papers read after the first round.
