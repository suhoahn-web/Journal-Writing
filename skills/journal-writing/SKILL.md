---
name: journal-writing
description: Entry point and stage order for writing an empirical journal paper (논문 작성), from ideation through literature review, data collection, analysis and writing to pre-submission review. Use when the user starts or resumes a paper, mentions the Journal-Writing skill, or asks what to do next on a paper, including in Korean (논문, 논문 작업대, 아이디에이션, 주제 선정, 선행연구 검토, 리터러처 리뷰, 데이터 수집, 분석, 라이팅, 투고 전 검토). It picks the stage and hands over to that stage's skill. Do not use for writing that is not a research paper.
---

# Journal Writing: stage order

Find the stage the paper is in, then load that stage's skill and follow it. Apply the [working principles](../../PRINCIPLES.md) throughout.

| Stage | The user may call it | Skill | Done when the user has confirmed |
|---|---|---|---|
| 1 | Ideation, topic selection, 아이디에이션, 주제 선정 | `paper-ideation` | one topic, its research question and its data plan |
| 2 | Literature review, 리터러처 리뷰, 선행연구 검토 | `paper-literature-review` | the gap statement, anchor-paper candidates and design revisions |
| 3 | Data collection, 데이터 수집 | `paper-data-collection` | the processed tables and the data note |
| 4 | Analysis, 데이터 분석 | `paper-data-analysis` | the results document and the main claims |
| 5 | Writing, 라이팅, 원고 작성 | `paper-writing` | the assembled manuscript |
| 6 | Review, 리뷰, 투고 전 검토 | `paper-review` | the submission package, after reading it through |

"Review" alone means the literature review while there is no manuscript, and stage 6 once there is one.

## Workbench

Each paper has one workbench (논문 작업대), a page that shows the author the next thing to do and the manuscript paragraph by paragraph. When the user starts or resumes a paper and has none for it, set one up with `paper-workbench` before the first step; when there is one, read what the author marked, answered and noted there first, and keep it up to date as steps start and finish. A line that begins "논문 작업대" with a step number asks for that step.

## Moving through the stages

1. Start a new paper at stage 1. If the user names a stage, start there, but first check that the results of the earlier stages exist. If one is missing, say which one and recommend doing it first; the user decides.
2. Work on one stage at a time. At the end, show the deliverable, ask for confirmation and name the next stage. Do not start the next stage before the user confirms.
3. After each confirmation, record the finished stage, where its deliverable is and the next stage in the project's memory or notes, so that a later session continues from there.
4. When a later stage shows a problem in an earlier one, say so, get the user's agreement, redo that stage and bring the later stages up to date. Never redo an earlier stage silently.
5. The literature review comes before the design is frozen.
