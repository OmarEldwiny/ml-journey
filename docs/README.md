# docs

The training plan, as markdown, inside the repo. Two generated files:

- [`PLAN.md`](PLAN.md) — the plan in full: 81 blocks, 14 stages, 14 checkpoints and the questions to answer before each one.
- [`PLAN.md#prior-credit`](PLAN.md#prior-credit) — the DataCamp courses finished before day 1 and the blocks they cover.

81 blocks, 14 stages, 771 hours, 558 of them code.

## Where these come from

The plan itself is a File: <https://files.instinct.com/trzn85qcc2k8-your-data-science-path-rebuilt>.
These pages are generated from `data/curriculum.json`, which is this repo's copy of that plan, by
`scripts/docs.py`, and committed by the daily workflow. Nothing here is edited by hand, and nothing here
is a second plan: if the two ever disagree, the File wins and this is the bug.

The tracker is separate: [`ROADMAP.md`](../ROADMAP.md) is the same plan with the tick boxes and the
progress, [`projects/`](../projects/) holds one project per block, and `daily/` holds the entries.
