# The training plan

Mirror of the plan File: <https://files.instinct.com/trzn85qcc2k8-your-data-science-path-rebuilt>. Generated from `data/curriculum.json` by `scripts/docs.py`.
Do not edit this page by hand.

**81 blocks · 14 stages · 771 hours.** 126 h of reading, 87 h of DataCamp and 558 h of code, with 14 stage checkpoints that close a stage without hours of their own.

## How the plan works

Every block is one line of reading, one DataCamp chapter, one thing to build, and one test for
whether you got it. The block is not the unit of finishing: the stage checkpoint is. A stage is done
when its blocks are ticked and its checkpoint is built and defended.

Each block also has its own project in [`projects/`](../projects/), with a brief and acceptance
criteria. The projects compound: the stage checkpoint gathers that stage's block projects into one
piece that belongs in the portfolio.

| Stage | Title | Hours | Days | Reading | DataCamp | Code | Blocks |
|---|---|---|---|---|---|---|---|
| 0 | Setup and tools | 10 | 3 | 2 | 1 | 7 | 3 |
| 1 | Python and the tools around it | 19 | 5 | 0 | 17 | 2 | 6 |
| 2 | Data preparation, first pass | 32 | 9 | 0 | 24 | 8 | 9 |
| 3 | SQL | 55 | 16 | 8 | 10 | 37 | 7 |
| 4 | Statistics | 77 | 22 | 12 | 20 | 45 | 6 |
| 5 | Linear algebra | 23 | 7 | 22 | 0 | 1 | 2 |
| 6 | pandas and exploratory analysis | 45 | 13 | 4 | 0 | 41 | 6 |
| 7 | Classical machine learning | 135 | 39 | 20 | 15 | 100 | 9 |
| 8 | Evaluation and experiments | 35 | 10 | 6 | 0 | 29 | 5 |
| 9 | Deep learning | 110 | 31 | 20 | 0 | 90 | 6 |
| 10 | Shipping and engineering | 50 | 14 | 8 | 0 | 42 | 5 |
| 11 | LLMs and applications | 70 | 20 | 12 | 0 | 58 | 6 |
| 12 | Python from the ground up | 70 | 20 | 10 | 0 | 60 | 6 |
| 13 | Portfolio and the job | 40 | 11 | 2 | 0 | 38 | 5 |

## 0. Setup and tools — 10 h · 3 days

**Python, an editor, a notebook and a repo, with something of yours running on the internet.**

read 2 h · DataCamp 1 h · code 7 h · checkpoint closes the stage · 3 blocks

| Block | Title | Hours | What you build |
|---|---|---|---|
| 0.1 | Python and an editor that runs your file | 3.4 | Write mean.py: read a CSV with the csv module, print the mean of one numeric column, no pandas. |
| 0.2 | A notebook that opens someone else's data | 3.3 | New Colab notebook, load a Kaggle CSV straight from its URL, draw 3 charts with matplotlib. |
| 0.3 | Git as a habit, not a ceremony | 3.3 | Push mean.py: 5 commits with real messages, one branch, one merge, and one git revert you can explain. |

### 0.1 Python and an editor that runs your file · 3.4 h

- **Read or watch:** No reading. Install Python from python.org, then VS Code and its Python extension.
- **DataCamp:** Introduction to Python, ch. 1 Python Basics (2 videos, 8 exercises)
- **Build:** Write mean.py: read a CSV with the csv module, print the mean of one numeric column, no pandas.
- **You got it when:** It runs on a file you did not write, and the number matches what Excel gives you.
- **Project:** [`projects/01-setup-and-tools/0.1-python-editor-runs`](../projects/01-setup-and-tools/0.1-python-editor-runs/)

### 0.2 A notebook that opens someone else's data · 3.3 h

- **Read or watch:** Colab's own Welcome to Colab notebook, cells 1 to 10.
- **DataCamp:** Nothing yet. DataCamp starts in 0.3.
- **Build:** New Colab notebook, load a Kaggle CSV straight from its URL, draw 3 charts with matplotlib.
- **You got it when:** Close the tab, reopen tomorrow, Runtime then Run all: all 3 charts come back with no error.
- **Project:** [`projects/01-setup-and-tools/0.2-notebook-opens-someone`](../projects/01-setup-and-tools/0.2-notebook-opens-someone/)

### 0.3 Git as a habit, not a ceremony · 3.3 h

- **Read or watch:** Pro Git ch. 2 Git Basics and ch. 3 Git Branching: the parts on committing, undoing and merging.
- **DataCamp:** Introduction to Git, both chapters (Introduction to Git, Version history)
- **Build:** Push mean.py: 5 commits with real messages, one branch, one merge, and one git revert you can explain.
- **You got it when:** git log --oneline reads like a list of decisions, and you can undo your last commit without looking it up.
- **Project:** [`projects/01-setup-and-tools/0.3-git-as-habit`](../projects/01-setup-and-tools/0.3-git-as-habit/)

### Checkpoint 0 — A notebook that runs, on GitHub

Done when:

- The notebook runs top to bottom on a fresh runtime with no manual steps
- The repo has a README that says what it does and how to run it
- Three charts, each with one line under it saying what it shows

**Self-check:** Send the repo link to a friend and ask them to run it. If they need you to explain a step, the README is not done.

**Carries forward:** This repo is the one stage 1 commits into, so nothing you write there gets thrown away.

**Project:** [`projects/01-setup-and-tools/checkpoint`](../projects/01-setup-and-tools/checkpoint/)

<details><summary>3 questions to answer before the checkpoint</summary>

1. Colab gives you a free GPU. What breaks if you build a six hour training job on it?
2. You edited a notebook in Colab and closed the tab. What did you lose, and where should it have been?
3. What does git commit record that saving the file does not?

</details>

## 1. Python and the tools around it — 19 h · 5 days

**A tested package you can import from anywhere, and git used as a habit before the repo grows.**

read 0 h · DataCamp 17 h · code 2 h · checkpoint closes the stage · 6 blocks

| Block | Title | Hours | What you build |
|---|---|---|---|
| 1.1 | Functions in Python | 3.2 | Turn your mean.py from section 0 into functions: one per job, a docstring each, no printing inside them. |
| 1.2 | Python Toolbox | 3.2 | Rewrite one loop in your cleaning code as a comprehension, and stream a large CSV with a generator instead of list(). |
| 1.3 | Writing Functions in Python | 3.2 | A clean/ folder with six functions you will reuse in section 2, and ten pytest tests. One test must assert a specific error. |
| 1.4 | Developing Python Packages | 3.2 | Turn clean/ into a package with an __init__.py and a README, importable from any folder with one pip install -e . |
| 1.5 | Introduction to Git | 3.1 | Five commits on the package with real messages, one branch, one merge. |
| 1.6 | Intermediate Git | 3.1 | Push the package to GitHub, work on a branch, open a pull request against your own main, merge it, then revert a commit you regret. |

### 1.1 Functions in Python · 3.2 h

- **Read or watch:** Nothing separate. The course is the reading.
- **DataCamp:** Introduction to Functions in Python, every chapter and every exercise (3 hours).
- **Build:** Turn your mean.py from section 0 into functions: one per job, a docstring each, no printing inside them.
- **You got it when:** You can call the same function on two different files without editing it.
- **Project:** [`projects/02-python/1.1-functions-python`](../projects/02-python/1.1-functions-python/)

### 1.2 Python Toolbox · 3.2 h

- **Read or watch:** Nothing. Bring the messy file from section 0.
- **DataCamp:** Python Toolbox, every chapter and every exercise (4 hours).
- **Build:** Rewrite one loop in your cleaning code as a comprehension, and stream a large CSV with a generator instead of list().
- **You got it when:** The script handles a file bigger than your memory without dying.
- **Project:** [`projects/02-python/1.2-python-toolbox`](../projects/02-python/1.2-python-toolbox/)

### 1.3 Writing Functions in Python · 3.2 h

- **Read or watch:** pytest's getting-started page, the first page only.
- **DataCamp:** Writing Functions in Python, every chapter and every exercise (4 hours).
- **Build:** A clean/ folder with six functions you will reuse in section 2, and ten pytest tests. One test must assert a specific error.
- **You got it when:** pytest runs green from a fresh clone, and the section 2 notebook imports the module instead of copying code.
- **Project:** [`projects/02-python/1.3-writing-functions-python`](../projects/02-python/1.3-writing-functions-python/)

### 1.4 Developing Python Packages · 3.2 h

- **Read or watch:** Nothing separate.
- **DataCamp:** Developing Python Packages, every chapter and every exercise (4 hours).
- **Build:** Turn clean/ into a package with an __init__.py and a README, importable from any folder with one pip install -e .
- **You got it when:** A fresh terminal can import it from anywhere without you touching sys.path.
- **Project:** [`projects/02-python/1.4-developing-python-packages`](../projects/02-python/1.4-developing-python-packages/)

### 1.5 Introduction to Git · 3.1 h

- **Read or watch:** Pro Git chapters 2 and 3, as a reference beside the course.
- **DataCamp:** Introduction to Git, every chapter and every exercise (2 hours).
- **Build:** Five commits on the package with real messages, one branch, one merge.
- **You got it when:** git log --oneline reads like a list of decisions, not a list of saves.
- **Project:** [`projects/02-python/1.5-introduction-git`](../projects/02-python/1.5-introduction-git/)

### 1.6 Intermediate Git · 3.1 h

- **Read or watch:** Pro Git chapter 3, the remote and branching parts.
- **DataCamp:** Intermediate Git, every chapter and every exercise (2 hours).
- **Build:** Push the package to GitHub, work on a branch, open a pull request against your own main, merge it, then revert a commit you regret.
- **You got it when:** You can undo a pushed commit and say what happened to the history.
- **Project:** [`projects/02-python/1.6-intermediate-git`](../projects/02-python/1.6-intermediate-git/)

### Checkpoint 1 — A package with tests, on a branch

Done when:

- Six functions in an installable package
- Ten tests, one of them expecting a specific error
- A branch, a pull request and a merge you did yourself

**Self-check:** Delete the notebook and rerun it. If it still works, the package is real.

**Carries forward:** clean/ becomes the spine of section 2, and every later project imports it.

**Project:** [`projects/02-python/checkpoint`](../projects/02-python/checkpoint/)

<details><summary>3 questions to answer before the checkpoint</summary>

1. Why is def f(acc=[]) a bug?
2. When is a comprehension worse than a loop?
3. What does a generator buy you on a 4 GB CSV?

</details>

## 2. Data preparation, first pass — 32 h · 9 days

**A messy dataset becomes a table you trust, and the preparation a model needs is done inside a pipeline.**

read 0 h · DataCamp 24 h · code 8 h · checkpoint closes the stage · 9 blocks

| Block | Title | Hours | What you build |
|---|---|---|---|
| 2.1 | Introduction to Importing Data in Python | 3.6 | Load the same dataset three ways: a local CSV, an Excel sheet, and a URL. Compare the three frames. |
| 2.2 | Cleaning Data in Python | 3.6 | On a dataset with real problems: diagnose before fixing, and log every fix as a line with its reason. |
| 2.3 | Working with Dates and Times in Python | 3.6 | Parse a column with two date formats and a time zone, then resample one metric by week and by month. |
| 2.4 | Working with Categorical Data in Python | 3.6 | Turn a free-text column into categories: normalise the spellings, merge the rare ones, set an order that exists in the world. |
| 2.5 | Intermediate Importing Data in Python | 3.6 | Pull a dataset from an API and from a web page, and save both to a file so the next run does not need the network. |
| 2.6 | Preprocessing for Machine Learning in Python | 3.5 | Take the cleaned table and prepare it for a model: missing values, encoding, scaling, and a train/test split done before any of it. |
| 2.7 | Introduction to Data Visualization with Matplotlib | 3.5 | Five charts from your cleaned data, each with a title that is a claim and an axis that starts where it should. |
| 2.8 | Data Communication Concepts | 3.5 | Write the five findings of your dataset as five sentences, each with the number and the action it implies. |
| 2.9 | The two preparation projects | 3.5 | Both projects, then your own messy dataset: the cleaning notebook and the cleaning log. |

### 2.1 Introduction to Importing Data in Python · 3.6 h

- **Read or watch:** Nothing separate. The course is the reading.
- **DataCamp:** Introduction to Importing Data in Python, every chapter and every exercise (3 hours).
- **Build:** Load the same dataset three ways: a local CSV, an Excel sheet, and a URL. Compare the three frames.
- **You got it when:** You can say which import lost a column, and why.
- **Project:** [`projects/03-data-preparation/2.1-introduction-importing-data`](../projects/03-data-preparation/2.1-introduction-importing-data/)

### 2.2 Cleaning Data in Python · 3.6 h

- **Read or watch:** pandas user guide, the pages on missing data and duplicates.
- **DataCamp:** Cleaning Data in Python, every chapter and every exercise (4 hours).
- **Build:** On a dataset with real problems: diagnose before fixing, and log every fix as a line with its reason.
- **You got it when:** Every dropped row has a written reason, and the count matches the log.
- **Project:** [`projects/03-data-preparation/2.2-cleaning-data-python`](../projects/03-data-preparation/2.2-cleaning-data-python/)

### 2.3 Working with Dates and Times in Python · 3.6 h

- **Read or watch:** pandas user guide, the time series pages on parsing and resampling.
- **DataCamp:** Working with Dates and Times in Python, every chapter and every exercise (4 hours).
- **Build:** Parse a column with two date formats and a time zone, then resample one metric by week and by month.
- **You got it when:** You can say what happens to the weekly numbers when the clocks change.
- **Project:** [`projects/03-data-preparation/2.3-working-dates-times`](../projects/03-data-preparation/2.3-working-dates-times/)

### 2.4 Working with Categorical Data in Python · 3.6 h

- **Read or watch:** pandas user guide, the categorical data page.
- **DataCamp:** Working with Categorical Data in Python, every chapter and every exercise (4 hours).
- **Build:** Turn a free-text column into categories: normalise the spellings, merge the rare ones, set an order that exists in the world.
- **You got it when:** No category was invented, and every merge is listed with its reason.
- **Project:** [`projects/03-data-preparation/2.4-working-categorical-data`](../projects/03-data-preparation/2.4-working-categorical-data/)

### 2.5 Intermediate Importing Data in Python · 3.6 h

- **Read or watch:** Nothing separate.
- **DataCamp:** Intermediate Importing Data in Python, every chapter and every exercise (2 hours).
- **Build:** Pull a dataset from an API and from a web page, and save both to a file so the next run does not need the network.
- **You got it when:** The notebook runs with the wifi off.
- **Project:** [`projects/03-data-preparation/2.5-intermediate-importing-data`](../projects/03-data-preparation/2.5-intermediate-importing-data/)

### 2.6 Preprocessing for Machine Learning in Python · 3.5 h

- **Read or watch:** scikit-learn user guide, the preprocessing pages.
- **DataCamp:** Preprocessing for Machine Learning in Python, every chapter and every exercise (4 hours).
- **Build:** Take the cleaned table and prepare it for a model: missing values, encoding, scaling, and a train/test split done before any of it.
- **You got it when:** Every transformation happens inside a pipeline that can be fitted on the training rows alone.
- **Project:** [`projects/03-data-preparation/2.6-preprocessing-machine-learning`](../projects/03-data-preparation/2.6-preprocessing-machine-learning/)

### 2.7 Introduction to Data Visualization with Matplotlib · 3.5 h

- **Read or watch:** Nothing separate.
- **DataCamp:** Introduction to Data Visualization with Matplotlib, every chapter and every exercise (4 hours).
- **Build:** Five charts from your cleaned data, each with a title that is a claim and an axis that starts where it should.
- **You got it when:** You can say why each chart is a bar, a line, a histogram or a scatter.
- **Project:** [`projects/03-data-preparation/2.7-introduction-data-visualization`](../projects/03-data-preparation/2.7-introduction-data-visualization/)

### 2.8 Data Communication Concepts · 3.5 h

- **Read or watch:** Nothing separate.
- **DataCamp:** Data Communication Concepts, every chapter and every exercise (3 hours).
- **Build:** Write the five findings of your dataset as five sentences, each with the number and the action it implies.
- **You got it when:** Any sentence with a percentage and no comparison gets deleted.
- **Project:** [`projects/03-data-preparation/2.8-data-communication-concepts`](../projects/03-data-preparation/2.8-data-communication-concepts/)

### 2.9 The two preparation projects · 3.5 h

- **Read or watch:** Nothing. This block is work.
- **DataCamp:** Customer Analytics: Preparing Data for Modeling (2 hours) and Exploring Airbnb Market Trends (2 hours), both in the track.
- **Build:** Both projects, then your own messy dataset: the cleaning notebook and the cleaning log.
- **You got it when:** Someone else can read the log and reproduce the final table without asking you a question.
- **Project:** [`projects/03-data-preparation/2.9-two-preparation-projects`](../projects/03-data-preparation/2.9-two-preparation-projects/)

### Checkpoint 2 — A dataset you can trust

Done when:

- A messy public dataset, chosen because it is messy
- A cleaning log: what was found, what was done, why, and what it would break
- Five questions answered, five charts, each with its conclusion under it

**Self-check:** Rerun the notebook from the raw file. If the final table changes, something was not written down.

**Carries forward:** The cleaned table is the input to section 7's models, and this notebook is the first portfolio project.

**Project:** [`projects/03-data-preparation/checkpoint`](../projects/03-data-preparation/checkpoint/)

<details><summary>4 questions to answer before the checkpoint</summary>

1. When is dropping rows the right call?
2. Why is imputing the mean a decision, not a cleanup?
3. What is the tell that a date column is being read as text?
4. Why does preprocessing belong inside a pipeline?

</details>

## 3. SQL — 55 h · 16 days

**A business question answered with one query you can defend, and the three DataCamp SQL courses behind it.**

read 8 h · DataCamp 10 h · code 37 h · checkpoint closes the stage · 7 blocks

| Block | Title | Hours | What you build |
|---|---|---|---|
| 3.1 | Selecting and filtering | 7.9 | Load any CSV into SQLite, then write 10 SELECT and WHERE queries that answer questions you actually have about it. |
| 3.2 | Aggregates and grouping | 7.9 | Five GROUP BY queries with HAVING: monthly counts, an average per category, the top 3 groups. |
| 3.3 | Joins | 7.9 | Build a two table schema, then write six joins: inner, left, one that drops rows, one that duplicates them on purpose. |
| 3.4 | Subqueries and CTEs | 7.9 | Rewrite the three ugliest queries from 2.3 as CTEs, each CTE doing exactly one thing. |
| 3.5 | Windows | 7.8 | On one table: a running total, a rank per group, and a 7 day moving average. |
| 3.6 | The game | 7.8 | Solve it and commit the query trail, dead ends included. |
| 3.7 | The three DataCamp SQL courses | 7.8 | Redo three of your ten queries in the DataCamp style: CTEs instead of nesting, explicit join types, a window instead of a self join. |

### 3.1 Selecting and filtering · 7.9 h

- **Read or watch:** SQLBolt, every lesson up to and including the joins, in the browser.
- **DataCamp:** Introduction to SQL, both chapters (Relational Databases, Querying)
- **Build:** Load any CSV into SQLite, then write 10 SELECT and WHERE queries that answer questions you actually have about it.
- **You got it when:** You can write a WHERE with three conditions and predict the row count before running it.
- **Project:** [`projects/04-sql/3.1-selecting-filtering`](../projects/04-sql/3.1-selecting-filtering/)

### 3.2 Aggregates and grouping · 7.9 h

- **Read or watch:** Kaggle Intro to SQL, the first two lessons: getting started with SQL and BigQuery, then SELECT, FROM and WHERE.
- **DataCamp:** Intermediate SQL, ch. 3 Aggregate Functions and ch. 4 Sorting and Grouping
- **Build:** Five GROUP BY queries with HAVING: monthly counts, an average per category, the top 3 groups.
- **You got it when:** You can say why WHERE cannot filter a SUM() and HAVING can.
- **Project:** [`projects/04-sql/3.2-aggregates-grouping`](../projects/04-sql/3.2-aggregates-grouping/)

### 3.3 Joins · 7.9 h

- **Read or watch:** pgexercises, the Basic section and the Joins and Subqueries section.
- **DataCamp:** Joining Data in SQL, ch. 1 Introducing Inner Joins and ch. 2 Outer, Cross and Self Joins
- **Build:** Build a two table schema, then write six joins: inner, left, one that drops rows, one that duplicates them on purpose.
- **You got it when:** You can say why the row count went up after a join, without guessing.
- **Project:** [`projects/04-sql/3.3-joins`](../projects/04-sql/3.3-joins/)

### 3.4 Subqueries and CTEs · 7.9 h

- **Read or watch:** pgexercises, the second half of Joins and Subqueries.
- **DataCamp:** Joining Data in SQL, ch. 4 Subqueries
- **Build:** Rewrite the three ugliest queries from 2.3 as CTEs, each CTE doing exactly one thing.
- **You got it when:** Each query now reads top to bottom like a sentence.
- **Project:** [`projects/04-sql/3.4-subqueries-ctes`](../projects/04-sql/3.4-subqueries-ctes/)

### 3.5 Windows · 7.8 h

- **Read or watch:** Kaggle Advanced SQL, the analytic functions lessons.
- **DataCamp:** Nothing new: Kaggle Advanced SQL is the material for this block
- **Build:** On one table: a running total, a rank per group, and a 7 day moving average.
- **You got it when:** You can explain ROW_NUMBER, RANK and DENSE_RANK on a tie you built yourself.
- **Project:** [`projects/04-sql/3.5-windows`](../projects/04-sql/3.5-windows/)

### 3.6 The game · 7.8 h

- **Read or watch:** SQL Murder Mystery, the whole thing.
- **DataCamp:** Nothing new. This is the test.
- **Build:** Solve it and commit the query trail, dead ends included.
- **You got it when:** You got the murderer with queries only, never by eyeballing a table.
- **Project:** [`projects/04-sql/3.6-game`](../projects/04-sql/3.6-game/)

### 3.7 The three DataCamp SQL courses · 7.8 h

- **Read or watch:** Nothing separate.
- **DataCamp:** Introduction to SQL (1 hour), Intermediate SQL (6 hours), Joining Data in SQL (3 hours), plus the track's SQL project.
- **Build:** Redo three of your ten queries in the DataCamp style: CTEs instead of nesting, explicit join types, a window instead of a self join.
- **You got it when:** The rewritten queries give the same numbers, and read better.
- **Project:** [`projects/04-sql/3.7-three-datacamp-sql`](../projects/04-sql/3.7-three-datacamp-sql/)

### Checkpoint 3 — A database and 15 questions

Done when:

- A script that creates the schema and loads the data from scratch
- 15 queries in one .sql file, a comment above each saying the question
- An ERD, and the answers as a table

**Self-check:** Hand the .sql file to someone who has the database. Every query runs without editing.

**Carries forward:** These queries are the reference you check your pandas joins against in stage 4.

**Project:** [`projects/04-sql/checkpoint`](../projects/04-sql/checkpoint/)

<details><summary>3 questions to answer before the checkpoint</summary>

1. Why can WHERE not filter an aggregate?
2. COUNT(*) and COUNT(column): what is the difference on a nullable column?
3. You join orders to items and total revenue doubles. What happened?

</details>

## 4. Statistics — 77 h · 22 days

**You can run an experiment analysis end to end and defend the decision in one paragraph.**

read 12 h · DataCamp 20 h · code 45 h · checkpoint closes the stage · 6 blocks

| Block | Title | Hours | What you build |
|---|---|---|---|
| 4.1 | Describing data | 12.9 | Compute mean, median, trimmed mean, variance and the five number summary by hand, then the same in pandas, then explain each gap. |
| 4.2 | Distributions and the central limit theorem | 12.9 | Draw 10,000 samples of size 30 from an exponential distribution and plot the distribution of their means. |
| 4.3 | Probability you can simulate | 12.8 | Monte Carlo Monty Hall and the birthday problem in 20 lines each, then compare with the formula. |
| 4.4 | Hypothesis tests, by hand then by library | 12.8 | Two sample t-test on a real dataset: compute t and p with the formulas, then check with scipy, then write the conclusion in one sentence. |
| 4.5 | Gradient descent, the engine of everything after | 12.8 | Fit a line to noisy data by gradient descent from scratch, plot the loss per epoch, compare the coefficients with statsmodels. |
| 4.6 | The DataCamp statistics pathway | 12.8 | One model with an interaction and one categorical predictor, interpreted in a sentence a manager would understand. |

### 4.1 Describing data · 12.9 h

- **Read or watch:** PSDS ch. 1 Exploratory Data Analysis; DSFS ch. 5 Statistics.
- **DataCamp:** Introduction to Statistics in Python, ch. 1 Summary Statistics
- **Build:** Compute mean, median, trimmed mean, variance and the five number summary by hand, then the same in pandas, then explain each gap.
- **You got it when:** You can say why the mean of a skewed column misleads, using your own numbers.
- **Project:** [`projects/05-statistics/4.1-describing-data`](../projects/05-statistics/4.1-describing-data/)

### 4.2 Distributions and the central limit theorem · 12.9 h

- **Read or watch:** PSDS ch. 2 Data and Sampling Distributions.
- **DataCamp:** Introduction to Statistics in Python, ch. 3 More Distributions and the Central Limit Theorem; Sampling in Python, ch. 3 Sampling Distributions
- **Build:** Draw 10,000 samples of size 30 from an exponential distribution and plot the distribution of their means.
- **You got it when:** The plot is normal even though the data is not, and you can say what that buys you for a confidence interval.
- **Project:** [`projects/05-statistics/4.2-distributions-central-limit`](../projects/05-statistics/4.2-distributions-central-limit/)

### 4.3 Probability you can simulate · 12.8 h

- **Read or watch:** DSFS ch. 6 Probability.
- **DataCamp:** Introduction to Statistics in Python, ch. 2 Random Numbers and Probability
- **Build:** Monte Carlo Monty Hall and the birthday problem in 20 lines each, then compare with the formula.
- **You got it when:** Your simulation lands within a percent of the theory, and you can win the Monty Hall argument.
- **Project:** [`projects/05-statistics/4.3-probability-you-can`](../projects/05-statistics/4.3-probability-you-can/)

### 4.4 Hypothesis tests, by hand then by library · 12.8 h

- **Read or watch:** PSDS ch. 3 Statistical Experiments and Significance Testing; DSFS ch. 7 Hypothesis and Inference.
- **DataCamp:** Hypothesis Testing in Python, ch. 1 Hypothesis Testing Fundamentals and ch. 2 Two-Sample and ANOVA Tests
- **Build:** Two sample t-test on a real dataset: compute t and p with the formulas, then check with scipy, then write the conclusion in one sentence.
- **You got it when:** Your hand p-value matches scipy to 3 decimals, and your sentence says what the p-value is not.
- **Project:** [`projects/05-statistics/4.4-hypothesis-tests-by`](../projects/05-statistics/4.4-hypothesis-tests-by/)

### 4.5 Gradient descent, the engine of everything after · 12.8 h

- **Read or watch:** DSFS ch. 8 Gradient Descent.
- **DataCamp:** Introduction to Regression with statsmodels in Python, ch. 1 Simple Linear Regression Modeling
- **Build:** Fit a line to noisy data by gradient descent from scratch, plot the loss per epoch, compare the coefficients with statsmodels.
- **You got it when:** Coefficients within 1% of statsmodels, and the loss curve falls and then flattens.
- **Project:** [`projects/05-statistics/4.5-gradient-descent-engine`](../projects/05-statistics/4.5-gradient-descent-engine/)

### 4.6 The DataCamp statistics pathway · 12.8 h

- **Read or watch:** Practical Statistics for Data Scientists, the chapters that match each course.
- **DataCamp:** Introduction to Regression with statsmodels (4 h), Sampling (4 h), Hypothesis Testing (4 h), Experimental Design (4 h), Intermediate Regression with statsmodels (4 h).
- **Build:** One model with an interaction and one categorical predictor, interpreted in a sentence a manager would understand.
- **You got it when:** You can say what the interaction means without pointing at a coefficient table.
- **Project:** [`projects/05-statistics/4.6-datacamp-statistics-pathway`](../projects/05-statistics/4.6-datacamp-statistics-pathway/)

### Checkpoint 4 — A full A/B test analysis

Done when:

- The hypothesis written down before you looked at the result
- p-value, confidence interval and effect size, computed two ways
- A ship or do not ship decision, with the cost of being wrong stated

**Self-check:** Show it to someone and ask what they would do. If they ask so did it work, the decision paragraph is missing.

**Carries forward:** This test machinery is what stage 6 turns on a model's errors.

**Project:** [`projects/05-statistics/checkpoint`](../projects/05-statistics/checkpoint/)

<details><summary>3 questions to answer before the checkpoint</summary>

1. You run 20 tests and one comes back at p = 0.04. What should you think?
2. Why does a 95% confidence interval narrow as n grows, and what does that not tell you?
3. Type I and Type II error, in the language of a smoke alarm.

</details>

## 5. Linear algebra — 23 h · 7 days

**A matrix is a transformation you can see, and a PCA you can compute by hand and explain.**

read 22 h · DataCamp 0 h · code 1 h · checkpoint closes the stage · 2 blocks

| Block | Title | Hours | What you build |
|---|---|---|---|
| 5.1 | Linear algebra, visually first | 11.5 | Write dot, matmul, transpose and a 2x2 inverse in pure Python, then check all four against numpy on random matrices. |
| 5.2 | Linear algebra, properly | 11.5 | Do problem sets 1 and 2 from 18.06 and check against the published solutions after you finish, not before. |

### 5.1 Linear algebra, visually first · 11.5 h

- **Read or watch:** 3Blue1Brown, the Essence of Linear Algebra series, all 16 short videos.
- **DataCamp:** Nothing yet: this section is visual, and DataCamp starts at 3.3
- **Build:** Write dot, matmul, transpose and a 2x2 inverse in pure Python, then check all four against numpy on random matrices.
- **You got it when:** Your matmul matches numpy on a 3x4 times 4x2, and you can draw what a projection does.
- **Project:** [`projects/06-linear-algebra/5.1-linear-algebra-visually`](../projects/06-linear-algebra/5.1-linear-algebra-visually/)

### 5.2 Linear algebra, properly · 11.5 h

- **Read or watch:** MIT 18.06 lectures 1 to 15, with Gilbert Strang. DSFS ch. 4 Linear Algebra alongside for the code.
- **DataCamp:** Nothing new
- **Build:** Do problem sets 1 and 2 from 18.06 and check against the published solutions after you finish, not before.
- **You got it when:** You can explain what a basis is using a matrix you built, not the definition from the book.
- **Project:** [`projects/06-linear-algebra/5.2-linear-algebra-properly`](../projects/06-linear-algebra/5.2-linear-algebra-properly/)

### Checkpoint 5 — PCA twice, same answer

Done when:

- Sixteen videos watched, one sentence each
- Fifteen lectures with the problem sets attempted
- A PCA by hand and by sklearn on the same data, with the plots compared

**Self-check:** Explain why the first principal component is the eigenvector with the largest eigenvalue. If you reach for a metaphor instead of the definition, go back to lecture 15.

**Carries forward:** The PCA notebook is a portfolio candidate, and section 7's dimensionality reduction will look familiar.

**Project:** [`projects/06-linear-algebra/checkpoint`](../projects/06-linear-algebra/checkpoint/)

<details><summary>3 questions to answer before the checkpoint</summary>

1. What does an eigenvector of a transformation keep?
2. Why standardise before PCA?
3. What does SVD give you that eig does not?

</details>

## 6. pandas and exploratory analysis — 45 h · 13 days

**Five questions, five chains, five charts, each with a conclusion under it.**

read 4 h · DataCamp 0 h · code 41 h · checkpoint closes the stage · 6 blocks

| Block | Title | Hours | What you build |
|---|---|---|---|
| 6.1 | NumPy arrays instead of loops | 7.5 | Ten drills: broadcasting, boolean masks, fancy indexing, np.where. Each answer is one line with no loop. |
| 6.2 | pandas: five questions, five chains | 7.5 | Load titanic and answer five questions with five chained operations. No loops, no intermediate variables. |
| 6.3 | Joining tables in pandas | 7.5 | Merge three tables into one summary: one inner join, one left join with a fill, one concat. |
| 6.4 | Cleaning, with a log | 7.5 | Clean a messy file of 2000 rows or more and write data_quality.md: one line per decision and the reason. |
| 6.5 | Charts that say something | 7.5 | Five charts from the cleaned table, each with a one line conclusion written under it. |
| 6.6 | Getting data in | 7.5 | One script that reads the same data from CSV, JSON, Excel and a SQLite table into one DataFrame. |

### 6.1 NumPy arrays instead of loops · 7.5 h

- **Read or watch:** Python for Data Analysis ch. 4 NumPy Basics is the spine. If a section reads too abstract, the Python Data Science Handbook ch. 2 notebooks are the same ideas as cells you can run.
- **DataCamp:** Introduction to Python, ch. 4 NumPy
- **Build:** Ten drills: broadcasting, boolean masks, fancy indexing, np.where. Each answer is one line with no loop.
- **You got it when:** You rewrote a loop over a million rows as one vectorised line and timed the difference.
- **Project:** [`projects/07-pandas-and-exploration/6.1-numpy-arrays-instead`](../projects/07-pandas-and-exploration/6.1-numpy-arrays-instead/)

### 6.2 pandas: five questions, five chains · 7.5 h

- **Read or watch:** Python for Data Analysis ch. 5 Getting Started with pandas and ch. 10 Data Aggregation and Group Operations. The Python Data Science Handbook ch. 3 notebooks cover the same ground as runnable cells.
- **DataCamp:** Data Manipulation with pandas, all four chapters
- **Build:** Load titanic and answer five questions with five chained operations. No loops, no intermediate variables.
- **You got it when:** Each answer is one expression you can read out loud from left to right.
- **Project:** [`projects/07-pandas-and-exploration/6.2-pandas-five-questions`](../projects/07-pandas-and-exploration/6.2-pandas-five-questions/)

### 6.3 Joining tables in pandas · 7.5 h

- **Read or watch:** Python for Data Analysis ch. 8 Data Wrangling: Join, Combine and Reshape, for the merge semantics.
- **DataCamp:** Joining Data with pandas, all four chapters
- **Build:** Merge three tables into one summary: one inner join, one left join with a fill, one concat.
- **You got it when:** You predict the row count before every merge, and you are right.
- **Project:** [`projects/07-pandas-and-exploration/6.3-joining-tables-pandas`](../projects/07-pandas-and-exploration/6.3-joining-tables-pandas/)

### 6.4 Cleaning, with a log · 7.5 h

- **Read or watch:** Nothing to read: this section is the work.
- **DataCamp:** Cleaning Data in Python, all four chapters; Exploratory Data Analysis in Python, ch. 2 Data Cleaning and Imputation
- **Build:** Clean a messy file of 2000 rows or more and write data_quality.md: one line per decision and the reason.
- **You got it when:** Someone else can rerun your cleaning script on next month's file and get a clean table.
- **Project:** [`projects/07-pandas-and-exploration/6.4-cleaning-log`](../projects/07-pandas-and-exploration/6.4-cleaning-log/)

### 6.5 Charts that say something · 7.5 h

- **Read or watch:** Python for Data Analysis ch. 9 Plotting and Visualization; From Data to Viz, the decision tree. The Python Data Science Handbook ch. 4 notebooks are the same plots as cells.
- **DataCamp:** Introduction to Data Visualization with Matplotlib and Introduction to Data Visualization with Seaborn
- **Build:** Five charts from the cleaned table, each with a one line conclusion written under it.
- **You got it when:** Every chart's title is a claim, and the caption says what to do about it.
- **Project:** [`projects/07-pandas-and-exploration/6.5-charts-say-something`](../projects/07-pandas-and-exploration/6.5-charts-say-something/)

### 6.6 Getting data in · 7.5 h

- **Read or watch:** Nothing to read: the DataCamp chapters cover the formats.
- **DataCamp:** Introduction to Importing Data in Python, all three chapters
- **Build:** One script that reads the same data from CSV, JSON, Excel and a SQLite table into one DataFrame.
- **You got it when:** It runs on a machine that has none of your files cached.
- **Project:** [`projects/07-pandas-and-exploration/6.6-getting-data`](../projects/07-pandas-and-exploration/6.6-getting-data/)

### Checkpoint 6 — A data quality report

Done when:

- A script that goes from the raw file to the clean table in one command
- data_quality.md with a reason for every decision
- Five questions answered and five charts, each with a conclusion

**Self-check:** Delete your cleaned file and run the script again. It rebuilds the same table, byte for byte.

**Carries forward:** The cleaned table is the input to stage 5, so this is the last stage where a messy file costs you nothing.

**Project:** [`projects/07-pandas-and-exploration/checkpoint`](../projects/07-pandas-and-exploration/checkpoint/)

<details><summary>3 questions to answer before the checkpoint</summary>

1. A column is 12% missing. Name the three honest options and when each is wrong.
2. Why is drop_duplicates() dangerous without a key?
3. Why does writing to a slice of a DataFrame sometimes silently do nothing?

</details>

## 7. Classical machine learning — 135 h · 39 days

**A model chosen for a reason, validated honestly, and the DataCamp machine learning courses behind it.**

read 20 h · DataCamp 15 h · code 100 h · checkpoint closes the stage · 9 blocks

| Block | Title | Hours | What you build |
|---|---|---|---|
| 7.1 | What a model actually is | 15 | Iris in 12 lines: split, fit, predict, score. Then fit on the test set on purpose and watch the score lie. |
| 7.2 | Nearest neighbours and naive Bayes, by hand | 15 | Write kNN and naive Bayes in numpy, about 60 lines each, then compare accuracy with sklearn on the same split. |
| 7.3 | Regression | 15 | Fit the same regression four ways: by hand, sklearn, statsmodels, and a regularised version. Compare coefficients and standard errors. |
| 7.4 | Logistic regression | 15 | Implement sigmoid plus gradient descent for a binary target, then compare coefficients and AUC with sklearn. |
| 7.5 | Trees and ensembles | 15 | Fit a depth 3 tree, draw it, then a random forest and a boosted model on the same split. Table the three scores. |
| 7.6 | Validation, and the leak that flatters you | 15 | Build a pipeline with a deliberate leak, scale or impute before the split, show the inflated score, fix it, show the honest one. |
| 7.7 | Features and pipelines | 15 | One ColumnTransformer pipeline: numeric impute and scale, categorical impute and one-hot, then a model. Fit and predict in one call. |
| 7.8 | Clustering and dimensionality | 15 | k-means on a real table: pick k with the elbow and the silhouette, then colour the points by cluster and by the truth. |
| 7.9 | The DataCamp machine learning courses | 15 | Run the same split through three of your own models and the four from the courses, and table the scores against the baseline. |

### 7.1 What a model actually is · 15 h

- **Read or watch:** DSFS ch. 11 Machine Learning; HOML3 ch. 1 and ch. 2, notebook 01_the_machine_learning_landscape and the framing part of 02.
- **DataCamp:** Understanding Machine Learning, all three chapters
- **Build:** Iris in 12 lines: split, fit, predict, score. Then fit on the test set on purpose and watch the score lie.
- **You got it when:** You can say what the model learned in one sentence, without using the word algorithm.
- **Project:** [`projects/08-classical-machine-learning/7.1-what-model-actually`](../projects/08-classical-machine-learning/7.1-what-model-actually/)

### 7.2 Nearest neighbours and naive Bayes, by hand · 15 h

- **Read or watch:** DSFS ch. 12 k-Nearest Neighbors and ch. 13 Naive Bayes; HOML3 ch. 3 Classification, notebook 03.
- **DataCamp:** Supervised Learning with scikit-learn, ch. 1 Classification
- **Build:** Write kNN and naive Bayes in numpy, about 60 lines each, then compare accuracy with sklearn on the same split.
- **You got it when:** Your accuracy is within a point of sklearn's, and you know why the gap is not zero.
- **Project:** [`projects/08-classical-machine-learning/7.2-nearest-neighbours-naive`](../projects/08-classical-machine-learning/7.2-nearest-neighbours-naive/)

### 7.3 Regression · 15 h

- **Read or watch:** DSFS ch. 14 Simple Linear Regression and ch. 15 Multiple Regression; HOML3 ch. 4 Training Models, notebook 04.
- **DataCamp:** Supervised Learning with scikit-learn, ch. 2 Regression; Introduction to Regression with statsmodels, ch. 2 and ch. 3
- **Build:** Fit the same regression four ways: by hand, sklearn, statsmodels, and a regularised version. Compare coefficients and standard errors.
- **You got it when:** You can explain why the four differ, not just that they do.
- **Project:** [`projects/08-classical-machine-learning/7.3-regression`](../projects/08-classical-machine-learning/7.3-regression/)

### 7.4 Logistic regression · 15 h

- **Read or watch:** DSFS ch. 16 Logistic Regression.
- **DataCamp:** Introduction to Regression with statsmodels in Python, ch. 4 Simple Logistic Regression Modeling
- **Build:** Implement sigmoid plus gradient descent for a binary target, then compare coefficients and AUC with sklearn.
- **You got it when:** Your loss falls at every step and your AUC is within 0.02 of sklearn's.
- **Project:** [`projects/08-classical-machine-learning/7.4-logistic-regression`](../projects/08-classical-machine-learning/7.4-logistic-regression/)

### 7.5 Trees and ensembles · 15 h

- **Read or watch:** DSFS ch. 17 Decision Trees; HOML3 ch. 6 Decision Trees and ch. 7 Ensemble Learning, notebooks 06 and 07.
- **DataCamp:** Machine Learning with Tree-Based Models in Python, ch. 1, ch. 2 and ch. 3
- **Build:** Fit a depth 3 tree, draw it, then a random forest and a boosted model on the same split. Table the three scores.
- **You got it when:** You can point at the tree's first split and say why the model chose that feature.
- **Project:** [`projects/08-classical-machine-learning/7.5-trees-ensembles`](../projects/08-classical-machine-learning/7.5-trees-ensembles/)

### 7.6 Validation, and the leak that flatters you · 15 h

- **Read or watch:** HOML3 ch. 2 End-to-End Project, notebook 02, and the cross-validation part of ch. 4; Kaggle Intermediate Machine Learning.
- **DataCamp:** Model Validation in Python, ch. 1, ch. 2 and ch. 3
- **Build:** Build a pipeline with a deliberate leak, scale or impute before the split, show the inflated score, fix it, show the honest one.
- **You got it when:** Both numbers are in the notebook, labelled, and you can say which one an interviewer would catch.
- **Project:** [`projects/08-classical-machine-learning/7.6-validation-leak-flatters`](../projects/08-classical-machine-learning/7.6-validation-leak-flatters/)

### 7.7 Features and pipelines · 15 h

- **Read or watch:** HOML3 ch. 2, the feature engineering section, for the reasoning.
- **DataCamp:** Feature Engineering for Machine Learning in Python, ch. 1, ch. 2 and ch. 3; Supervised Learning with scikit-learn, ch. 4 Preprocessing and Pipelines
- **Build:** One ColumnTransformer pipeline: numeric impute and scale, categorical impute and one-hot, then a model. Fit and predict in one call.
- **You got it when:** The pipeline runs on a raw CSV with strings and NaNs, untouched.
- **Project:** [`projects/08-classical-machine-learning/7.7-features-pipelines`](../projects/08-classical-machine-learning/7.7-features-pipelines/)

### 7.8 Clustering and dimensionality · 15 h

- **Read or watch:** HOML3 ch. 8 Dimensionality Reduction and ch. 9 Unsupervised Learning, notebooks 08 and 09.
- **DataCamp:** Unsupervised Learning in Python, all four chapters; Cluster Analysis in Python, ch. 1 to ch. 3
- **Build:** k-means on a real table: pick k with the elbow and the silhouette, then colour the points by cluster and by the truth.
- **You got it when:** You can say what the clusters mean in business words, or say plainly that they mean nothing.
- **Project:** [`projects/08-classical-machine-learning/7.8-clustering-dimensionality`](../projects/08-classical-machine-learning/7.8-clustering-dimensionality/)

### 7.9 The DataCamp machine learning courses · 15 h

- **Read or watch:** scikit-learn user guide, the model selection and ensemble sections.
- **DataCamp:** Supervised Learning with scikit-learn (4 h), Unsupervised Learning in Python (4 h), Machine Learning with Tree-Based Models (5 h), Machine Learning for Business (2 h).
- **Build:** Run the same split through three of your own models and the four from the courses, and table the scores against the baseline.
- **You got it when:** The best score is explained by the model, not by a lucky split.
- **Project:** [`projects/08-classical-machine-learning/7.9-datacamp-machine-learning`](../projects/08-classical-machine-learning/7.9-datacamp-machine-learning/)

### Checkpoint 7 — A Kaggle Playground competition

Done when:

- A validation set fixed on day one and never touched again
- Three models compared in one table, with the metric and the split named
- Error analysis of 20 wrong rows, and a short write-up

**Self-check:** Your leaderboard score and your local score are within noise of each other. If local is much better, you are leaking.

**Carries forward:** This model and its errors are what stage 6 examines and stage 8 ships.

**Project:** [`projects/08-classical-machine-learning/checkpoint`](../projects/08-classical-machine-learning/checkpoint/)

<details><summary>3 questions to answer before the checkpoint</summary>

1. Training accuracy 0.99, test accuracy 0.71. What is happening and what do you change first?
2. Why is accuracy a bad metric on a 2% positive class?
3. Parameter and hyperparameter: what is the difference?

</details>

## 8. Evaluation and experiments — 35 h · 10 days

**You can say how good a model is, for whom, on what, and where it breaks.**

read 6 h · DataCamp 0 h · code 29 h · checkpoint closes the stage · 5 blocks

| Block | Title | Hours | What you build |
|---|---|---|---|
| 8.1 | What makes a model good | 7 | Take your stage 5 model and write the 10 rules of ML that apply to it, one sentence each on how you meet or break it. |
| 8.2 | Metrics you can compute by hand | 7 | From a confusion matrix, compute precision, recall, F1 and the ROC points for three thresholds by hand, then check with sklearn. |
| 8.3 | Calibration and subgroups | 7 | A reliability curve, plus a table of recall per subgroup (city, age band), plus one sentence on which group the model fails. |
| 8.4 | A/B tests, from design to decision | 7 | Analyse a public A/B dataset end to end: power first, then the test, then the decision with the cost of each error. |
| 8.5 | The model card | 7 | One page: intended use, training data, metrics overall and per subgroup, failure modes, who gets hurt. |

### 8.1 What makes a model good · 7 h

- **Read or watch:** DSfB ch. 5 Overfitting and Its Avoidance and ch. 7 What Is a Good Model; Google's Rules of ML, once, end to end.
- **DataCamp:** Nothing new. This section is argument, not syntax
- **Build:** Take your stage 5 model and write the 10 rules of ML that apply to it, one sentence each on how you meet or break it.
- **You got it when:** Each of your ten lines names something in your own code.
- **Project:** [`projects/09-evaluation-and-experiments/8.1-what-makes-model`](../projects/09-evaluation-and-experiments/8.1-what-makes-model/)

### 8.2 Metrics you can compute by hand · 7 h

- **Read or watch:** PSDS ch. 5 Classification; DSfB ch. 8 Visualizing Model Performance.
- **DataCamp:** Supervised Learning with scikit-learn, ch. 3 Fine-Tuning Your Model
- **Build:** From a confusion matrix, compute precision, recall, F1 and the ROC points for three thresholds by hand, then check with sklearn.
- **You got it when:** Your numbers match sklearn's, and you can say which threshold you would ship and why.
- **Project:** [`projects/09-evaluation-and-experiments/8.2-metrics-you-can`](../projects/09-evaluation-and-experiments/8.2-metrics-you-can/)

### 8.3 Calibration and subgroups · 7 h

- **Read or watch:** HOML3 ch. 3, the precision and recall tradeoff section; the permutation importance chapter of Interpretable Machine Learning.
- **DataCamp:** Model Validation in Python, ch. 2 Validation Basics
- **Build:** A reliability curve, plus a table of recall per subgroup (city, age band), plus one sentence on which group the model fails.
- **You got it when:** You found a subgroup where the model is materially worse, or you can show it is not.
- **Project:** [`projects/09-evaluation-and-experiments/8.3-calibration-subgroups`](../projects/09-evaluation-and-experiments/8.3-calibration-subgroups/)

### 8.4 A/B tests, from design to decision · 7 h

- **Read or watch:** PSDS ch. 3, read again now for the design; Experiment Guide, the sections on power and peeking.
- **DataCamp:** Hypothesis Testing in Python, ch. 3 Proportion Tests
- **Build:** Analyse a public A/B dataset end to end: power first, then the test, then the decision with the cost of each error.
- **You got it when:** Your write-up says what you would have done if the result had gone the other way.
- **Project:** [`projects/09-evaluation-and-experiments/8.4-b-tests-from`](../projects/09-evaluation-and-experiments/8.4-b-tests-from/)

### 8.5 The model card · 7 h

- **Read or watch:** DSfB ch. 7 again, for the language of a good model.
- **DataCamp:** Nothing new
- **Build:** One page: intended use, training data, metrics overall and per subgroup, failure modes, who gets hurt.
- **You got it when:** A colleague who did not build it reads the card and can name a case where it should not be used.
- **Project:** [`projects/09-evaluation-and-experiments/8.5-model-card`](../projects/09-evaluation-and-experiments/8.5-model-card/)

### Checkpoint 8 — A model card and a second look

Done when:

- A calibration curve and a subgroup table for the stage 5 model
- A model card with a real failure section
- One concrete change you would make with more data, and why

**Self-check:** Give the card to someone who did not build the model and ask them to name a case it should not be used for.

**Carries forward:** The failure section becomes the monitoring plan in stage 8.

**Project:** [`projects/09-evaluation-and-experiments/checkpoint`](../projects/09-evaluation-and-experiments/checkpoint/)

<details><summary>3 questions to answer before the checkpoint</summary>

1. Your model is 92% accurate and useless. How?
2. Precision or recall for a cancer screen, and why?
3. What does a model that is calibrated but inaccurate look like?

</details>

## 9. Deep learning — 110 h · 31 days

**Backprop by hand, then a small model trained on your own data.**

read 20 h · DataCamp 0 h · code 90 h · checkpoint closes the stage · 6 blocks

| Block | Title | Hours | What you build |
|---|---|---|---|
| 9.1 | The whole picture in a week | 18.4 | Run every lab. In one of them change the architecture and record what the accuracy did. |
| 9.2 | Backprop, by hand | 18.4 | Write a two layer net in numpy with manual gradients, train it on 5,000 MNIST rows, print the loss every epoch. |
| 9.3 | The same net in a framework | 18.3 | Rebuild the 7.2 net in Keras and reach the same accuracy in fewer lines. |
| 9.4 | Vision | 18.3 | Fine-tune a pretrained CNN on a small image set, under 5,000 images: freeze, then unfreeze the last block. |
| 9.5 | Sequences and attention | 18.3 | Train a character level model on Arabic text, sample from it, then implement one attention head yourself. |
| 9.6 | Fine-tune something real | 18.3 | Fine-tune a small pretrained model for Arabic sentiment, holding out a test set you never touch until the end. |

### 9.1 The whole picture in a week · 18.4 h

- **Read or watch:** MIT 6.S191, the lectures, then the labs on GitHub.
- **DataCamp:** Understanding Machine Learning, ch. 3 Deep Learning
- **Build:** Run every lab. In one of them change the architecture and record what the accuracy did.
- **You got it when:** You can explain what a convolution does using the numbers from your own lab.
- **Project:** [`projects/10-deep-learning/9.1-whole-picture-week`](../projects/10-deep-learning/9.1-whole-picture-week/)

### 9.2 Backprop, by hand · 18.4 h

- **Read or watch:** DSFS ch. 18 Neural Networks; Karpathy's spelled-out intro to backpropagation, building micrograd, 2h25m.
- **DataCamp:** Nothing new: this is the section no course can do for you
- **Build:** Write a two layer net in numpy with manual gradients, train it on 5,000 MNIST rows, print the loss every epoch.
- **You got it when:** Your gradients match a numerical check to 1e-6, and the loss falls.
- **Project:** [`projects/10-deep-learning/9.2-backprop-by-hand`](../projects/10-deep-learning/9.2-backprop-by-hand/)

### 9.3 The same net in a framework · 18.3 h

- **Read or watch:** DSFS ch. 19 Deep Learning; HOML3 ch. 10 and ch. 11, notebooks 10 and 11.
- **DataCamp:** Introduction to Deep Learning with Keras, ch. 1, ch. 2 and ch. 3
- **Build:** Rebuild the 7.2 net in Keras and reach the same accuracy in fewer lines.
- **You got it when:** Same accuracy, and you can name the three lines that replaced your entire backward pass.
- **Project:** [`projects/10-deep-learning/9.3-same-net-framework`](../projects/10-deep-learning/9.3-same-net-framework/)

### 9.4 Vision · 18.3 h

- **Read or watch:** HOML3 ch. 14 Deep Computer Vision, notebook 14.
- **DataCamp:** Introduction to Deep Learning with Keras, ch. 4 Advanced Model Architectures
- **Build:** Fine-tune a pretrained CNN on a small image set, under 5,000 images: freeze, then unfreeze the last block.
- **You got it when:** You beat the frozen baseline, and you can say how many images you would need for more.
- **Project:** [`projects/10-deep-learning/9.4-vision`](../projects/10-deep-learning/9.4-vision/)

### 9.5 Sequences and attention · 18.3 h

- **Read or watch:** HOML3 ch. 15 Processing Sequences and ch. 16 NLP with RNNs and Attention, notebooks 15 and 16; Karpathy's Let's build GPT.
- **DataCamp:** Feature Engineering for NLP in Python, ch. 2 Text preprocessing, POS and NER, and ch. 4 TF-IDF and similarity
- **Build:** Train a character level model on Arabic text, sample from it, then implement one attention head yourself.
- **You got it when:** The samples look like the language, and you can draw the shape of every tensor in attention.
- **Project:** [`projects/10-deep-learning/9.5-sequences-attention`](../projects/10-deep-learning/9.5-sequences-attention/)

### 9.6 Fine-tune something real · 18.3 h

- **Read or watch:** Hugging Face Transformers course, ch. 1 to ch. 3.
- **DataCamp:** Feature Engineering for NLP in Python, ch. 3 N-Gram models
- **Build:** Fine-tune a small pretrained model for Arabic sentiment, holding out a test set you never touch until the end.
- **You got it when:** You report a test number, a confusion matrix, and the ten rows it got most wrong.
- **Project:** [`projects/10-deep-learning/9.6-fine-tune-something`](../projects/10-deep-learning/9.6-fine-tune-something/)

### Checkpoint 9 — A small GPT and an Arabic model

Done when:

- Numpy backprop with a numerical gradient check
- A small GPT trained on your own text, with samples you can show
- An Arabic classifier with a held-out test score and its confusion matrix

**Self-check:** Re-run from a clean environment with one command and get the same test score, within a point.

**Carries forward:** The Arabic model and the GPT are two of the three portfolio projects in stage 10.

**Project:** [`projects/10-deep-learning/checkpoint`](../projects/10-deep-learning/checkpoint/)

<details><summary>3 questions to answer before the checkpoint</summary>

1. What is a model card for?
2. Why does a deep network need non-linear activations?
3. What does the learning rate do to the loss curve at 10x too high and 10x too low?

</details>

## 10. Shipping and engineering — 50 h · 14 days

**A model that answers at a URL, with tests, and deploys in one command.**

read 8 h · DataCamp 0 h · code 42 h · checkpoint closes the stage · 5 blocks

| Block | Title | Hours | What you build |
|---|---|---|---|
| 10.1 | An API around the model | 10 | POST /predict with a pydantic input model, a 422 on bad input, and a /health endpoint. |
| 10.2 | Tests that catch the next bug | 10 | Five pytest tests: happy path, bad input, missing field, a known answer case, and the output shape. Then run them in GitHub Actions. |
| 10.3 | Docker | 10 | A Dockerfile for the API. docker run -p 8000:8000 and the same curl works. |
| 10.4 | A link someone can open | 10 | Deploy it, put the URL in the README, and record a 30 second GIF of it working. |
| 10.5 | Tracking and monitoring | 10 | Log three training runs in MLflow, compare them in the UI, then log one row per prediction request. |

### 10.1 An API around the model · 10 h

- **Read or watch:** FastAPI tutorial, the first ten sections, in order.
- **DataCamp:** Software Engineering Principles in Python, ch. 2 Writing a Python Module
- **Build:** POST /predict with a pydantic input model, a 422 on bad input, and a /health endpoint.
- **You got it when:** A curl with a wrong field returns a readable 422, not a 500.
- **Project:** [`projects/11-shipping-and-engineering/10.1-api-around-model`](../projects/11-shipping-and-engineering/10.1-api-around-model/)

### 10.2 Tests that catch the next bug · 10 h

- **Read or watch:** Nothing to read: the DataCamp chapters are the material.
- **DataCamp:** Introduction to Testing in Python, all four chapters
- **Build:** Five pytest tests: happy path, bad input, missing field, a known answer case, and the output shape. Then run them in GitHub Actions.
- **You got it when:** pytest finishes in under 5 seconds and CI runs it on every push.
- **Project:** [`projects/11-shipping-and-engineering/10.2-tests-catch-next`](../projects/11-shipping-and-engineering/10.2-tests-catch-next/)

### 10.3 Docker · 10 h

- **Read or watch:** Docker's Get Started, parts 1 to 3.
- **DataCamp:** Introduction to Docker, ch. 1 Using Docker Containers and ch. 2 Writing Your Own Docker Images
- **Build:** A Dockerfile for the API. docker run -p 8000:8000 and the same curl works.
- **You got it when:** The image builds on a machine that has never seen your virtualenv.
- **Project:** [`projects/11-shipping-and-engineering/10.3-docker`](../projects/11-shipping-and-engineering/10.3-docker/)

### 10.4 A link someone can open · 10 h

- **Read or watch:** Hugging Face Spaces docs, or Streamlit Community Cloud, whichever you use.
- **DataCamp:** Nothing new
- **Build:** Deploy it, put the URL in the README, and record a 30 second GIF of it working.
- **You got it when:** You opened the link from your phone on mobile data, signed out of everything, and it worked.
- **Project:** [`projects/11-shipping-and-engineering/10.4-link-someone-can`](../projects/11-shipping-and-engineering/10.4-link-someone-can/)

### 10.5 Tracking and monitoring · 10 h

- **Read or watch:** Made With ML, the monitoring chapter.
- **DataCamp:** Introduction to MLflow, all four chapters
- **Build:** Log three training runs in MLflow, compare them in the UI, then log one row per prediction request.
- **You got it when:** You can answer which run produced the deployed model from the registry, not from memory.
- **Project:** [`projects/11-shipping-and-engineering/10.5-tracking-monitoring`](../projects/11-shipping-and-engineering/10.5-tracking-monitoring/)

### Checkpoint 10 — A model with a link

Done when:

- The API runs locally and in Docker
- A public link that works without you
- Tests and CI green, demo link at the top of the README

**Self-check:** Kill your laptop, open the link on your phone. If it works, it is shipped.

**Carries forward:** This link is portfolio project one.

**Project:** [`projects/11-shipping-and-engineering/checkpoint`](../projects/11-shipping-and-engineering/checkpoint/)

<details><summary>3 questions to answer before the checkpoint</summary>

1. You fine-tune a pretrained model on 500 rows and it forgets everything. What happened, and what do you change?
2. Why do you never tune on the test set?
3. What is the difference between a 422 and a 500, and which one is your fault?

</details>

## 11. LLMs and applications — 70 h · 20 days

**Retrieval on your own documents, measured instead of admired.**

read 12 h · DataCamp 0 h · code 58 h · checkpoint closes the stage · 6 blocks

| Block | Title | Hours | What you build |
|---|---|---|---|
| 11.1 | How these models work, and how they are trained | 11.7 | Tokenise 20 of your own sentences with two tokenizers and compare the token counts and the split points. |
| 11.2 | Calling a model in code | 11.7 | A script with retries, a timeout, a token counter, and a cost line per call. |
| 11.3 | Embeddings and a vector store | 11.7 | Embed 100 of your documents, store them, and retrieve the top 3 for 10 questions you know the answers to. |
| 11.4 | RAG, end to end | 11.7 | RAG on your own notes: retrieve, answer, and cite the source chunk for every claim. |
| 11.5 | Measuring it | 11.6 | A 30 question eval set with expected answers. Score retrieval hit rate and answer correctness separately. |
| 11.6 | On a schedule | 11.6 | A DAG that rebuilds the index nightly and logs the document count. |

### 11.1 How these models work, and how they are trained · 11.7 h

- **Read or watch:** Hugging Face LLM course, ch. 1 to ch. 3.
- **DataCamp:** Introduction to LLMs in Python, ch. 1 Getting Started and ch. 2 Fine-tuning LLMs
- **Build:** Tokenise 20 of your own sentences with two tokenizers and compare the token counts and the split points.
- **You got it when:** You can say why Arabic costs more tokens than English on the same sentence, with the numbers in front of you.
- **Project:** [`projects/12-llms-and-applications/11.1-how-these-models`](../projects/12-llms-and-applications/11.1-how-these-models/)

### 11.2 Calling a model in code · 11.7 h

- **Read or watch:** Hugging Face LLM Course, ch. 2 and ch. 3: using a model from the Hub, and fine-tuning one.
- **DataCamp:** Working with the OpenAI API, all three chapters
- **Build:** A script with retries, a timeout, a token counter, and a cost line per call.
- **You got it when:** Kill the network mid-run: it retries twice, fails with a readable message, and the cost log is still right.
- **Project:** [`projects/12-llms-and-applications/11.2-calling-model-code`](../projects/12-llms-and-applications/11.2-calling-model-code/)

### 11.3 Embeddings and a vector store · 11.7 h

- **Read or watch:** LLM Zoomcamp, Module 2: Vector Search. Build an index by hand before you touch a vector database.
- **DataCamp:** Introduction to Embeddings with the OpenAI API, all three chapters
- **Build:** Embed 100 of your documents, store them, and retrieve the top 3 for 10 questions you know the answers to.
- **You got it when:** For 7 of the 10, the right document is in the top 3.
- **Project:** [`projects/12-llms-and-applications/11.3-embeddings-vector-store`](../projects/12-llms-and-applications/11.3-embeddings-vector-store/)

### 11.4 RAG, end to end · 11.7 h

- **Read or watch:** LLM Zoomcamp, Module 1: Agentic RAG.
- **DataCamp:** Nothing new: the Zoomcamp is the material
- **Build:** RAG on your own notes: retrieve, answer, and cite the source chunk for every claim.
- **You got it when:** Every answer shows its sources, and you can point at a wrong answer and see which chunk caused it.
- **Project:** [`projects/12-llms-and-applications/11.4-rag-end-end`](../projects/12-llms-and-applications/11.4-rag-end-end/)

### 11.5 Measuring it · 11.6 h

- **Read or watch:** LLM Zoomcamp, Module 4: Evaluation, offline and online.
- **DataCamp:** Introduction to LLMs in Python, ch. 3 Evaluating LLM performance
- **Build:** A 30 question eval set with expected answers. Score retrieval hit rate and answer correctness separately.
- **You got it when:** You have a number you can improve, and one change that improved it.
- **Project:** [`projects/12-llms-and-applications/11.5-measuring`](../projects/12-llms-and-applications/11.5-measuring/)

### 11.6 On a schedule · 11.6 h

- **Read or watch:** Data Engineering Zoomcamp, the Airflow module.
- **DataCamp:** Introduction to Apache Airflow in Python, all four chapters
- **Build:** A DAG that rebuilds the index nightly and logs the document count.
- **You got it when:** You broke it on purpose with a bad path, and the DAG failed loudly instead of silently.
- **Project:** [`projects/12-llms-and-applications/11.6-schedule`](../projects/12-llms-and-applications/11.6-schedule/)

### Checkpoint 11 — RAG on your own notes

Done when:

- An index of your own documents, rebuilt by one command
- Answers that cite their source chunks
- A 30 question eval with a score, and one measured improvement

**Self-check:** Ask it five questions you know the answer to and five you do not. Does it say it does not know on the second five?

**Carries forward:** This is portfolio project two.

**Project:** [`projects/12-llms-and-applications/checkpoint`](../projects/12-llms-and-applications/checkpoint/)

<details><summary>3 questions to answer before the checkpoint</summary>

1. Why log prediction inputs?
2. What is the smallest useful CI pipeline for this project?
3. Why not paste your whole notes folder into the prompt?

</details>

## 12. Python from the ground up — 70 h · 20 days

**The language itself, at the depth you can only appreciate after writing real cleaning code.**

read 10 h · DataCamp 0 h · code 60 h · checkpoint closes the stage · 6 blocks

| Block | Title | Hours | What you build |
|---|---|---|---|
| 12.1 | Functions and conditionals | 11.7 | grades.py: read a CSV of names and scores, print each name with a letter grade, one function per grade band. |
| 12.2 | Loops and exceptions | 11.7 | Add a --min flag to grades.py with argparse. A bad flag prints one message and exits 2, not a traceback. |
| 12.3 | Libraries, and the first test | 11.7 | Move the parsing into grades/io.py and write 3 pytest tests: empty file, missing column, a normal file. |
| 12.4 | Files and regular expressions | 11.7 | Read a log where dates appear as 2026-01-05, 05/01/2026 and Jan 5 2026, and print one ISO date per line. |
| 12.5 | Classes, and code that stays readable | 11.6 | Wrap the report in a class Report with load(), summary() and write(). main() becomes 5 lines. |
| 12.6 | The reps that make it stick | 11.6 | Do all five freeCodeCamp projects: Arithmetic Formatter, Time Calculator, Budget App, Polygon Area Calculator, Probability Calculator. |

### 12.1 Functions and conditionals · 11.7 h

- **Read or watch:** CS50P week 0 Functions, Variables and week 1 Conditionals: lecture plus the problem set.
- **DataCamp:** Introduction to Python, ch. 1 Python Basics and ch. 2 Python Lists
- **Build:** grades.py: read a CSV of names and scores, print each name with a letter grade, one function per grade band.
- **You got it when:** You change the grade bands in one place and every row follows.
- **Project:** [`projects/13-python-from-the-ground-up/12.1-functions-conditionals`](../projects/13-python-from-the-ground-up/12.1-functions-conditionals/)

### 12.2 Loops and exceptions · 11.7 h

- **Read or watch:** CS50P week 2 Loops and week 3 Exceptions.
- **DataCamp:** Intermediate Python, ch. 4 Loops
- **Build:** Add a --min flag to grades.py with argparse. A bad flag prints one message and exits 2, not a traceback.
- **You got it when:** You can make it crash on purpose and it does not print a traceback.
- **Project:** [`projects/13-python-from-the-ground-up/12.2-loops-exceptions`](../projects/13-python-from-the-ground-up/12.2-loops-exceptions/)

### 12.3 Libraries, and the first test · 11.7 h

- **Read or watch:** CS50P week 4 Libraries and week 5 Unit Tests.
- **DataCamp:** Introduction to Python, ch. 3 Functions and Packages; Writing Functions in Python, ch. 1 Best Practices
- **Build:** Move the parsing into grades/io.py and write 3 pytest tests: empty file, missing column, a normal file.
- **You got it when:** pytest -q passes, and it fails when you break the parser on purpose.
- **Project:** [`projects/13-python-from-the-ground-up/12.3-libraries-first-test`](../projects/13-python-from-the-ground-up/12.3-libraries-first-test/)

### 12.4 Files and regular expressions · 11.7 h

- **Read or watch:** CS50P week 6 File I/O and week 7 Regular Expressions.
- **DataCamp:** Introduction to Importing Data in Python, ch. 1 Introduction and flat files
- **Build:** Read a log where dates appear as 2026-01-05, 05/01/2026 and Jan 5 2026, and print one ISO date per line.
- **You got it when:** It handles all three formats over 50 lines, and a line it cannot parse goes to skipped.txt instead of crashing.
- **Project:** [`projects/13-python-from-the-ground-up/12.4-files-regular-expressions`](../projects/13-python-from-the-ground-up/12.4-files-regular-expressions/)

### 12.5 Classes, and code that stays readable · 11.6 h

- **Read or watch:** CS50P week 8 Object-Oriented Programming and week 9 Et Cetera.
- **DataCamp:** Software Engineering Principles in Python, ch. 2 Writing a Python Module and ch. 3 Utilizing Classes
- **Build:** Wrap the report in a class Report with load(), summary() and write(). main() becomes 5 lines.
- **You got it when:** You can add a second report type as a subclass without editing an existing line.
- **Project:** [`projects/13-python-from-the-ground-up/12.5-classes-code-stays`](../projects/13-python-from-the-ground-up/12.5-classes-code-stays/)

### 12.6 The reps that make it stick · 11.6 h

- **Read or watch:** freeCodeCamp Scientific Computing with Python: the five certification projects, in order.
- **DataCamp:** Intermediate Python, ch. 1 Matplotlib, ch. 2 Dictionaries & Pandas, ch. 3 Logic, Control Flow and Filtering, ch. 5 Case Study: Hacker Statistics
- **Build:** Do all five freeCodeCamp projects: Arithmetic Formatter, Time Calculator, Budget App, Polygon Area Calculator, Probability Calculator.
- **You got it when:** All five pass freeCodeCamp's own test suite, and you did not open the solutions.
- **Project:** [`projects/13-python-from-the-ground-up/12.6-reps-make-stick`](../projects/13-python-from-the-ground-up/12.6-reps-make-stick/)

### Checkpoint 12 — A command line tool that reads a CSV

Done when:

- python tool.py data.csv works on a file you did not create
- Three tests pass, and one of them covers a bad file
- README says what it does, how to run it, and what it does not handle

**Self-check:** Run it on a file with a missing column and a duplicated row. If it dies with a traceback, it is not done.

**Carries forward:** Stage 2 loads the same CSV into a database, and the parsing habits carry into every stage after this.

**Project:** [`projects/13-python-from-the-ground-up/checkpoint`](../projects/13-python-from-the-ground-up/checkpoint/)

<details><summary>3 questions to answer before the checkpoint</summary>

1. A function returns None when you expected a list. Name the two most common causes.
2. Why does open() belong inside a with block?
3. You write except Exception: pass. What did you do to your debugging?

</details>

## 13. Portfolio and the job — 40 h · 11 days

**Three projects with working links, each explained in a minute.**

read 2 h · DataCamp 0 h · code 38 h · checkpoint closes the stage · 5 blocks

| Block | Title | Hours | What you build |
|---|---|---|---|
| 13.1 | Pick the three | 8 | For each candidate project, write the problem in one line and the result in one line with a number in it. |
| 13.2 | The README that gets read | 8 | Rewrite three READMEs: problem, result with a number, one image, how to run it, limitations. |
| 13.3 | Links that work | 8 | Open all three demo links from your phone, on mobile data, signed out of everything. |
| 13.4 | Interview reps | 8 | Answer 30 questions out loud, recorded, then listen back to five of them. |
| 13.5 | CV and LinkedIn | 8 | Rewrite the CV around the three projects. Each line starts with a verb and ends with a number. |

### 13.1 Pick the three · 8 h

- **Read or watch:** DSfB ch. 2 Business Problems and Data Science Solutions.
- **DataCamp:** Nothing new
- **Build:** For each candidate project, write the problem in one line and the result in one line with a number in it.
- **You got it when:** If you cannot write the result with a number, the project is not done.
- **Project:** [`projects/14-portfolio-and-the-job/13.1-pick-three`](../projects/14-portfolio-and-the-job/13.1-pick-three/)

### 13.2 The README that gets read · 8 h

- **Read or watch:** DSfB ch. 13 Data Science and Business Strategy.
- **DataCamp:** Nothing new
- **Build:** Rewrite three READMEs: problem, result with a number, one image, how to run it, limitations.
- **You got it when:** A stranger reads for 40 seconds and can say what it does and whether it worked.
- **Project:** [`projects/14-portfolio-and-the-job/13.2-readme-gets-read`](../projects/14-portfolio-and-the-job/13.2-readme-gets-read/)

### 13.3 Links that work · 8 h

- **Read or watch:** Nothing to read.
- **DataCamp:** Nothing new
- **Build:** Open all three demo links from your phone, on mobile data, signed out of everything.
- **You got it when:** All three load in under 10 seconds and do something without a login.
- **Project:** [`projects/14-portfolio-and-the-job/13.3-links-work`](../projects/14-portfolio-and-the-job/13.3-links-work/)

### 13.4 Interview reps · 8 h

- **Read or watch:** ML Interviews Book, ch. 1 to ch. 3.
- **DataCamp:** Nothing new
- **Build:** Answer 30 questions out loud, recorded, then listen back to five of them.
- **You got it when:** You can explain your own project's biggest weakness without flinching.
- **Project:** [`projects/14-portfolio-and-the-job/13.4-interview-reps`](../projects/14-portfolio-and-the-job/13.4-interview-reps/)

### 13.5 CV and LinkedIn · 8 h

- **Read or watch:** Nothing to read.
- **DataCamp:** Nothing new
- **Build:** Rewrite the CV around the three projects. Each line starts with a verb and ends with a number.
- **You got it when:** Someone who knows you reads it and does not ask what you actually did.
- **Project:** [`projects/14-portfolio-and-the-job/13.5-cv-linkedin`](../projects/14-portfolio-and-the-job/13.5-cv-linkedin/)

### Checkpoint 13 — Three projects and their links

Done when:

- Three repos with the README shape from 10.2
- Three demo links that work signed out
- CV and LinkedIn rewritten around them

**Self-check:** Send the three links to a friend in the industry and ask which one they would ask about. If they pick the wrong one, that is the one to fix.

**Carries forward:** End of the path. Everything after this is applying.

**Project:** [`projects/14-portfolio-and-the-job/checkpoint`](../projects/14-portfolio-and-the-job/checkpoint/)

<details><summary>3 questions to answer before the checkpoint</summary>

1. Fine-tuning or RAG for a knowledge question?
2. What does chunk overlap buy you?
3. Three deep projects or ten shallow ones: why does depth win?

</details>

## Prior credit

7 DataCamp courses were finished before day 1. They cover the DataCamp line of 13 blocks, 10.4 h in all.

| Course, finished before day 1 | Covers the DataCamp line of |
|---|---|
| Introduction to Python | 0.1, 6.1, 12.1, 12.3 |
| Intermediate Python | 12.2, 12.6 |
| Data Manipulation with Pandas | 6.2 |
| Joining Data with Pandas | 6.3 |
| Introduction to Statistics in Python | 4.1, 4.2, 4.3 |
| Data Visualization with Seaborn | 6.5 |
| Exploratory Data Analysis in Python | 6.4 |

The blocks stay open: the reading and the code in each one are still the work. The plan's hours are unchanged; the credit only means the DataCamp line of those blocks is not repeated.
