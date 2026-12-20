# docs

The training plan, as markdown, inside the repo. Two generated files:

- [`PLAN.md`](PLAN.md) — the plan in full: 11 stages, 63 blocks, 11 checkpoints and the questions to answer before each one.
- [`PLAN.md#prior-credit`](PLAN.md#prior-credit) — the DataCamp courses finished before day 1 and the blocks they cover.

63 blocks, 11 stages, 675 hours, 423 of them code.

## Where these come from

The plan itself is a File: <https://files.instinct.com/hzs8wra7f2ve-your-free-data-science-and-ml/training-plan>.
These pages are generated from `data/curriculum.json`, which is this repo's copy of that plan, by
`scripts/docs.py`, and committed by the daily workflow. Nothing here is edited by hand, and nothing here
is a second plan: if the two ever disagree, the File wins and this is the bug.

The tracker is separate: [`ROADMAP.md`](../ROADMAP.md) is the same plan with the tick boxes and the
progress, [`projects/`](../projects/) holds one project per block, and `daily/` holds the entries.
