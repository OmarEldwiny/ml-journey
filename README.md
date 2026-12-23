# ml-journey

I'm Omar. I finished a production engineering degree at Ain Shams University in 2025, and I'm in Cairo. This repo is where I'm moving from that background into data science and machine learning: the work, the notes, and the things I get wrong on the way.

It's a working repo, not a tutorial. Nothing here is polished before it lands.

## Where I am

<!-- dashboard:start -->

`░░░░░░░░░░░░░░░░░░░░░░░░` **0.0%** — 0 of 771 hours

`░░░░░░░░░░░░░░░░░░░░░░░░` **1.3%** — 10.4 of 771 hours counting the 7 DataCamp courses finished before day 1

| | |
|---|---|
| **Blocks** | 0 of 81 ticked |
| **Today** | 0 of 1 blocks ticked · 0.1 · [the entry](daily/2026-12-23.md) |
| **Stages** | 0 of 14 finished |
| **Gates** | 14 stage gates · [what each one asks](CHECKPOINTS.md) |
| **Projects** | 0 of 81 built · 14 stage pieces · [all of them](projects/) |
| **Prior credit** | 10.4 h of DataCamp already done — 7 courses, the DataCamp line of 13 blocks |
| **Hours left** | 771 — about 220 days at 3-4 hours a day |
| **With the gates** | 813 h in total — about 232 days at 3.5 hours a day |
| **Now** | **0. Setup and tools** — 0 of 3 blocks |
| **Next** | **0.1 Python and an editor that runs your file** — 3.4 h |
| **Days** | 4 entries written · 0 with a tick · streak 0 |

| # | Stage | Blocks | Hours | Progress |
|---|---|---|---|---|
| 0 | [Setup and tools](01-setup-and-tools) | 0 of 3 | 0 of 10 | `░░░░░░░░░░` 0% |
| 1 | [Python and the tools around it](02-python) | 0 of 6 | 0 of 19 | `░░░░░░░░░░` 0% |
| 2 | [Data preparation, first pass](03-data-preparation) | 0 of 9 | 0 of 32 | `░░░░░░░░░░` 0% |
| 3 | [SQL](04-sql) | 0 of 7 | 0 of 55 | `░░░░░░░░░░` 0% |
| 4 | [Statistics](05-statistics) | 0 of 6 | 0 of 77 | `░░░░░░░░░░` 0% |
| 5 | [Linear algebra](06-linear-algebra) | 0 of 2 | 0 of 23 | `░░░░░░░░░░` 0% |
| 6 | [pandas and exploratory analysis](07-pandas-and-exploration) | 0 of 6 | 0 of 45 | `░░░░░░░░░░` 0% |
| 7 | [Classical machine learning](08-classical-machine-learning) | 0 of 9 | 0 of 135 | `░░░░░░░░░░` 0% |
| 8 | [Evaluation and experiments](09-evaluation-and-experiments) | 0 of 5 | 0 of 35 | `░░░░░░░░░░` 0% |
| 9 | [Deep learning](10-deep-learning) | 0 of 6 | 0 of 110 | `░░░░░░░░░░` 0% |
| 10 | [Shipping and engineering](11-shipping-and-engineering) | 0 of 5 | 0 of 50 | `░░░░░░░░░░` 0% |
| 11 | [LLMs and applications](12-llms-and-applications) | 0 of 6 | 0 of 70 | `░░░░░░░░░░` 0% |
| 12 | [Python from the ground up](13-python-from-the-ground-up) | 0 of 6 | 0 of 70 | `░░░░░░░░░░` 0% |
| 13 | [Portfolio and the job](14-portfolio-and-the-job) | 0 of 5 | 0 of 40 | `░░░░░░░░░░` 0% |

Last seven days: Dec 17 – · Dec 18 – · Dec 19 – · Dec 20 · · Dec 21 · · Dec 22 · · Dec 23 ·

<!-- dashboard:end -->

## The daily entry

One file per day in [`daily/`](daily/), written by a workflow at 05:17 Cairo time before I wake up. Each one is a day's work, not a status update:

- **the blocks the day carries** — usually two or three while the pace is high, each with its stage, its hours and how many days I have spent on it;
- **what to read or watch** — the exact chapter, lecture or week, not "read some linear algebra";
- **the DataCamp chapter** that covers the same ground, for the days I only have a browser;
- **the thing to code** — one task, specific enough to start without deciding anything;
- **"you got it when"** — the test that ends the block: a number that matches, a run that does not crash, someone else who can follow it;
- **what to add to the repo** — the folder, the files, and the commit message to copy;
- **one tick box per block** at the bottom, so a night that clears three blocks has three boxes to tick.

Ticking a box is the only input to the dashboard above. The next entry hands out whatever is still unticked, and a block I have already ticked is never handed out again. Nothing else needs editing, and nothing is marked done on my behalf.

## How the green squares work

The workflow commits the day's entry under my name, so the graph gets a square whether or not I opened the laptop. A square means the day was scheduled. The ticks at the bottom of the entry mean I did the work, and the numbers above count ticks, not squares.

## What this is for

- Working through a structured self-study path, one stage at a time: [`ROADMAP.md`](ROADMAP.md) has all 63 blocks.
- Keeping notes and code in the same place, so a notebook still makes sense to me three months later.
- Building up a few projects that are worth showing to someone else.

## How it's organised

One folder per stage, numbered in the order I'm working through them. Inside a stage, one folder per block, named for the block, holding the code and the notes that go with it.

`projects/` is separate. That's where work worth showing ends up, one folder per project with its own README: the question, the data, what I did, what it got wrong, how to run it.

`daily/` is the day-by-day record. `data/curriculum.json` is the path itself, 63 blocks and their hours. `scripts/` regenerates the dashboard and writes the daily entry; the workflow in `.github/workflows/daily.yml` runs it every morning.

## The path

Eleven stages, 63 blocks, 675 hours. At an hour a day that is about 22 months; at two hours a day, about 11. The full breakdown is in [`ROADMAP.md`](ROADMAP.md).

1. **Setup and tools** ([`01-setup-and-tools`](01-setup-and-tools)) — Python, an editor, git, and enough command line to not fight the machine.
2. **Python** ([`02-python`](02-python)) — the language itself, up to a 200-line script with tests.
3. **SQL** ([`03-sql`](03-sql)) — selecting, joining, grouping, windows, CTEs.
4. **Maths and statistics** ([`04-maths-and-statistics`](04-maths-and-statistics)) — linear algebra, calculus, probability, and the statistics I actually use.
5. **Cleaning and exploring data** ([`05-cleaning-and-exploring-data`](05-cleaning-and-exploring-data)) — pandas, missing data, types, and the first honest look at a dataset.
6. **Classical machine learning** ([`06-classical-machine-learning`](06-classical-machine-learning)) — regression, trees, and the scikit-learn workflow.
7. **Evaluation and experiments** ([`07-evaluation-and-experiments`](07-evaluation-and-experiments)) — splitting data honestly, picking a metric, cross-validation, keeping track of what I tried.
8. **Deep learning** ([`08-deep-learning`](08-deep-learning)) — tensors, gradients, and a training loop written by hand before leaning on a framework.
9. **Shipping and engineering** ([`09-shipping-and-engineering`](09-shipping-and-engineering)) — turning a notebook into a script, a service, and something that still runs next week.
10. **LLMs and applications** ([`10-llms-and-applications`](10-llms-and-applications)) — prompting, retrieval, tool use, and evaluating the output instead of trusting it.
11. **Portfolio and the job** ([`11-portfolio-and-the-job`](11-portfolio-and-the-job)) — writing the projects up, the CV, and the interviews.

## How I work

- One folder per stage, one folder per block inside it. Nothing gets filed outside its stage.
- Files are named for what they do: `groupby-and-window-functions.ipynb`, not `lesson-4.ipynb`.
- Notes and code live together. If I learned something the hard way, it goes in the same folder, not in a separate notes repo.
- Anything worth showing gets pulled into `projects/` and written up there. The stage folder keeps the messy original.
- A block is done when its test passes, not when the chapter ends.

Started December 2026.
