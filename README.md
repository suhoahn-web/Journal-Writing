# Academic Paper Workflow Skills

Reusable Codex skills for an empirical journal-paper workflow.

Read [PRINCIPLES.md](PRINCIPLES.md) first: the author's working criteria that every skill follows.

## Available skills

In the order of a paper's life ([CLAUDE.md](CLAUDE.md) gives the same order with the rules for moving from one stage to the next, and Claude Code project threads load it when they start):

1. `paper-ideation`: propose, verify and rank candidate topics; confirm one topic with its research question and data plan.
2. `paper-literature-review`: collect, archive and read about one hundred full-text SCI/SCIE/SSCI papers; derive the gap statement, anchor-paper candidates and design revisions.
3. `paper-data-collection`: inventory, clean and document the datasets; check the design's premises with exploratory analysis.
4. `paper-data-analysis`: write the research design, implement the model, run the experiments in rounds and report results with the decisions the user must make.
5. `paper-writing`: key-paper-guided, paragraph- and sentence-level manuscript writing and assembly.
6. `paper-review`: section-by-section, minor-revision-scale submission review.

`journal-writing` is the entry point: it holds the stage order above and hands over to the skill of the current stage. Its order and rules are the same as in [CLAUDE.md](CLAUDE.md); change both together.

`paper-workbench` gives each paper its own page (논문 작업대): it names the author's next task across the six stages, collects answers and requested papers, and shows the manuscript in English and Korean beside the key paper. In a paper's project, ask "논문 작업대 만들어줘". The page file is a template without any paper's content.

## Use it everywhere in Claude

The repository is also a Claude plugin, so an account can load the skills in every chat and project and follow this repository's updates:

1. Open [Customize > Plugins](https://claude.ai/customize/plugins), select **Add > Add marketplace** and enter `suhoahn-web/Journal-Writing`.
2. Add the **Journal Writing** plugin from that marketplace.
3. Turn on **Sync automatically** for the marketplace.

The manifests in `.claude-plugin/` leave out `version` on purpose, so that every merged change counts as an update.

## Stage boundaries

Each skill ends with a deliverable the user confirms before the next skill starts, so writing and review do not silently redesign the study, recollect data or rerun analyses. Two lessons from use: the literature review of full texts comes before the design is frozen (an abstract-level prior-work table is not enough), and a draft written before the review is set aside and redone.
