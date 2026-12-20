# The training plan

Mirror of the plan File: <https://files.instinct.com/hzs8wra7f2ve-your-free-data-science-and-ml/training-plan>. Generated from `data/curriculum.json` by `scripts/docs.py`.
Do not edit this page by hand.

**63 blocks · 11 stages · 675 hours.** 150 h of reading, 102 h of DataCamp and 423 h of code, with 11 checkpoints worth 101.2 h inside those stages.

## How the plan works

Every block is one line of reading, one DataCamp chapter, one thing to build, and one test for
whether you got it. The block is not the unit of finishing: the stage checkpoint is. A stage is done
when its blocks are ticked and its checkpoint is built and defended.

Each block also has its own project in [`projects/`](../projects/), with a brief and acceptance
criteria. The projects compound: the stage checkpoint gathers that stage's block projects into one
piece that belongs in the portfolio.

| Stage | Title | Hours | Days | Reading | DataCamp | Code | Blocks |
|---|---|---|---|---|---|---|---|
| 0 | Setup and tools | 10 | 10 | 2 | 1 | 7 | 3 |
| 1 | Python | 70 | 70 | 10 | 12 | 48 | 6 |
| 2 | SQL | 45 | 45 | 5 | 10 | 30 | 6 |
| 3 | Maths and statistics | 80 | 80 | 30 | 12 | 38 | 7 |
| 4 | Cleaning and exploring data | 45 | 45 | 8 | 10 | 27 | 6 |
| 5 | Classical machine learning | 120 | 120 | 30 | 24 | 66 | 8 |
| 6 | Evaluation and experiments | 35 | 35 | 12 | 5 | 18 | 5 |
| 7 | Deep learning | 110 | 110 | 25 | 8 | 77 | 6 |
| 8 | Shipping and engineering | 50 | 50 | 8 | 8 | 34 | 5 |
| 9 | LLMs and applications | 70 | 70 | 12 | 12 | 46 | 6 |
| 10 | Portfolio and the job | 40 | 40 | 8 | 0 | 32 | 5 |

## 0. Setup and tools — 10 h · 10 days

**You have Python, an editor, a notebook and a repo, and something of yours runs on the internet.**

read 2 h · DataCamp 1 h · code 7 h · checkpoint 1.5 h · 3 blocks

| Block | Title | Hours | What you build |
|---|---|---|---|
| 0.1 | Python and an editor that runs your file | 2.8 | Write mean.py: read a CSV with the csv module, print the mean of one numeric column, no pandas. |
| 0.2 | A notebook that opens someone else's data | 2.8 | New Colab notebook, load a Kaggle CSV straight from its URL, draw 3 charts with matplotlib. |
| 0.3 | Git as a habit, not a ceremony | 2.8 | Push mean.py: 5 commits with real messages, one branch, one merge, and one git revert you can explain. |

### 0.1 Python and an editor that runs your file · 2.8 h

- **Read or watch:** No reading. Install Python from python.org, then VS Code and its Python extension.
- **DataCamp:** Introduction to Python, ch. 1 Python Basics (2 videos, 8 exercises)
- **Build:** Write mean.py: read a CSV with the csv module, print the mean of one numeric column, no pandas.
- **You got it when:** It runs on a file you did not write, and the number matches what Excel gives you.
- **Project:** [`projects/01-setup-and-tools/0.1-python-editor-runs`](../projects/01-setup-and-tools/0.1-python-editor-runs/)

### 0.2 A notebook that opens someone else's data · 2.8 h

- **Read or watch:** Colab's own Welcome to Colab notebook, cells 1 to 10.
- **DataCamp:** Nothing yet. DataCamp starts in 0.3.
- **Build:** New Colab notebook, load a Kaggle CSV straight from its URL, draw 3 charts with matplotlib.
- **You got it when:** Close the tab, reopen tomorrow, Runtime then Run all: all 3 charts come back with no error.
- **Project:** [`projects/01-setup-and-tools/0.2-notebook-opens-someone`](../projects/01-setup-and-tools/0.2-notebook-opens-someone/)

### 0.3 Git as a habit, not a ceremony · 2.8 h

- **Read or watch:** Pro Git ch. 2 Git Basics and ch. 3 Git Branching: the parts on committing, undoing and merging.
- **DataCamp:** Introduction to Git, both chapters (Introduction to Git, Version history)
- **Build:** Push mean.py: 5 commits with real messages, one branch, one merge, and one git revert you can explain.
- **You got it when:** git log --oneline reads like a list of decisions, and you can undo your last commit without looking it up.
- **Project:** [`projects/01-setup-and-tools/0.3-git-as-habit`](../projects/01-setup-and-tools/0.3-git-as-habit/)

### Checkpoint 0 — A notebook that runs, on GitHub · 1.5 h

Done when:

- The notebook runs top to bottom on a fresh runtime with no manual steps
- The repo has a README that says what it does and how to run it
- Three charts, each with one line under it saying what it shows

**Self-check:** Send the repo link to a friend and ask them to run it. If they need you to explain a step, the README is not done.

**Carries forward:** This repo is the one stage 1 commits into, so nothing you write there gets thrown away.

**Project:** [`projects/01-setup-and-tools/checkpoint`](../projects/01-setup-and-tools/checkpoint/)

<details><summary>5 questions to answer before the checkpoint</summary>

1. Colab gives you a free GPU. What breaks if you build a six hour training job on it?
2. You edited a notebook in Colab and closed the tab. What did you lose, and where should it have been?
3. What does git commit record that saving the file does not?
4. You push a notebook with 3 charts but no data file and no random seed. What can a reader not do?
5. Why does the path tell you not to install Anaconda?

</details>

## 1. Python — 70 h · 70 days

**You can write a 200 line script that reads files, survives bad input, and has tests, without copying from a tutorial.**

read 10 h · DataCamp 12 h · code 48 h · checkpoint 10.5 h · 6 blocks

| Block | Title | Hours | What you build |
|---|---|---|---|
| 1.1 | Functions and conditionals | 9.9 | grades.py: read a CSV of names and scores, print each name with a letter grade, one function per grade band. |
| 1.2 | Loops and exceptions | 9.9 | Add a --min flag to grades.py with argparse. A bad flag prints one message and exits 2, not a traceback. |
| 1.3 | Libraries, and the first test | 9.9 | Move the parsing into grades/io.py and write 3 pytest tests: empty file, missing column, a normal file. |
| 1.4 | Files and regular expressions | 9.9 | Read a log where dates appear as 2026-01-05, 05/01/2026 and Jan 5 2026, and print one ISO date per line. |
| 1.5 | Classes, and code that stays readable | 9.9 | Wrap the report in a class Report with load(), summary() and write(). main() becomes 5 lines. |
| 1.6 | The reps that make it stick | 9.9 | Do all five freeCodeCamp projects: Arithmetic Formatter, Time Calculator, Budget App, Polygon Area Calculator, Probability Calculator. |

### 1.1 Functions and conditionals · 9.9 h

- **Read or watch:** CS50P week 0 Functions, Variables and week 1 Conditionals: lecture plus the problem set.
- **DataCamp:** Introduction to Python, ch. 1 Python Basics and ch. 2 Python Lists
- **Build:** grades.py: read a CSV of names and scores, print each name with a letter grade, one function per grade band.
- **You got it when:** You change the grade bands in one place and every row follows.
- **Project:** [`projects/02-python/1.1-functions-conditionals`](../projects/02-python/1.1-functions-conditionals/)

### 1.2 Loops and exceptions · 9.9 h

- **Read or watch:** CS50P week 2 Loops and week 3 Exceptions.
- **DataCamp:** Intermediate Python, ch. 4 Loops
- **Build:** Add a --min flag to grades.py with argparse. A bad flag prints one message and exits 2, not a traceback.
- **You got it when:** You can make it crash on purpose and it does not print a traceback.
- **Project:** [`projects/02-python/1.2-loops-exceptions`](../projects/02-python/1.2-loops-exceptions/)

### 1.3 Libraries, and the first test · 9.9 h

- **Read or watch:** CS50P week 4 Libraries and week 5 Unit Tests.
- **DataCamp:** Introduction to Python, ch. 3 Functions and Packages; Writing Functions in Python, ch. 1 Best Practices
- **Build:** Move the parsing into grades/io.py and write 3 pytest tests: empty file, missing column, a normal file.
- **You got it when:** pytest -q passes, and it fails when you break the parser on purpose.
- **Project:** [`projects/02-python/1.3-libraries-first-test`](../projects/02-python/1.3-libraries-first-test/)

### 1.4 Files and regular expressions · 9.9 h

- **Read or watch:** CS50P week 6 File I/O and week 7 Regular Expressions.
- **DataCamp:** Introduction to Importing Data in Python, ch. 1 Introduction and flat files
- **Build:** Read a log where dates appear as 2026-01-05, 05/01/2026 and Jan 5 2026, and print one ISO date per line.
- **You got it when:** It handles all three formats over 50 lines, and a line it cannot parse goes to skipped.txt instead of crashing.
- **Project:** [`projects/02-python/1.4-files-regular-expressions`](../projects/02-python/1.4-files-regular-expressions/)

### 1.5 Classes, and code that stays readable · 9.9 h

- **Read or watch:** CS50P week 8 Object-Oriented Programming and week 9 Et Cetera.
- **DataCamp:** Software Engineering Principles in Python, ch. 2 Writing a Python Module and ch. 3 Utilizing Classes
- **Build:** Wrap the report in a class Report with load(), summary() and write(). main() becomes 5 lines.
- **You got it when:** You can add a second report type as a subclass without editing an existing line.
- **Project:** [`projects/02-python/1.5-classes-code-stays`](../projects/02-python/1.5-classes-code-stays/)

### 1.6 The reps that make it stick · 9.9 h

- **Read or watch:** freeCodeCamp Scientific Computing with Python: the five certification projects, in order.
- **DataCamp:** Intermediate Python, ch. 1 Matplotlib, ch. 2 Dictionaries & Pandas, ch. 3 Logic, Control Flow and Filtering, ch. 5 Case Study: Hacker Statistics
- **Build:** Do all five freeCodeCamp projects: Arithmetic Formatter, Time Calculator, Budget App, Polygon Area Calculator, Probability Calculator.
- **You got it when:** All five pass freeCodeCamp's own test suite, and you did not open the solutions.
- **Project:** [`projects/02-python/1.6-reps-make-stick`](../projects/02-python/1.6-reps-make-stick/)

### Checkpoint 1 — A command line tool that reads a CSV · 10.5 h

Done when:

- python tool.py data.csv works on a file you did not create
- Three tests pass, and one of them covers a bad file
- README says what it does, how to run it, and what it does not handle

**Self-check:** Run it on a file with a missing column and a duplicated row. If it dies with a traceback, it is not done.

**Carries forward:** Stage 2 loads the same CSV into a database, and the parsing habits carry into every stage after this.

**Project:** [`projects/02-python/checkpoint`](../projects/02-python/checkpoint/)

<details><summary>6 questions to answer before the checkpoint</summary>

1. What is the difference between is and == in Python, and which one do you use against None?
2. A function returns None when you expected a list. Name the two most common causes.
3. Why does open() belong inside a with block?
4. You write except Exception: pass. What did you do to your debugging?
5. Why does a mutable default argument, def f(acc=[]), bite?
6. When does a dict beat a list for counting things?

</details>

## 2. SQL — 45 h · 45 days

**You can answer a business question with one query you can defend, including joins, windows and CTEs.**

read 5 h · DataCamp 10 h · code 30 h · checkpoint 6.8 h · 6 blocks

| Block | Title | Hours | What you build |
|---|---|---|---|
| 2.1 | Selecting and filtering | 6.4 | Load any CSV into SQLite, then write 10 SELECT and WHERE queries that answer questions you actually have about it. |
| 2.2 | Aggregates and grouping | 6.4 | Five GROUP BY queries with HAVING: monthly counts, an average per category, the top 3 groups. |
| 2.3 | Joins | 6.4 | Build a two table schema, then write six joins: inner, left, one that drops rows, one that duplicates them on purpose. |
| 2.4 | Subqueries and CTEs | 6.4 | Rewrite the three ugliest queries from 2.3 as CTEs, each CTE doing exactly one thing. |
| 2.5 | Windows | 6.4 | On one table: a running total, a rank per group, and a 7 day moving average. |
| 2.6 | The game | 6.4 | Solve it and commit the query trail, dead ends included. |

### 2.1 Selecting and filtering · 6.4 h

- **Read or watch:** SQLBolt, every lesson up to and including the joins, in the browser.
- **DataCamp:** Introduction to SQL, both chapters (Relational Databases, Querying)
- **Build:** Load any CSV into SQLite, then write 10 SELECT and WHERE queries that answer questions you actually have about it.
- **You got it when:** You can write a WHERE with three conditions and predict the row count before running it.
- **Project:** [`projects/03-sql/2.1-selecting-filtering`](../projects/03-sql/2.1-selecting-filtering/)

### 2.2 Aggregates and grouping · 6.4 h

- **Read or watch:** Kaggle Intro to SQL, the first two lessons: getting started with SQL and BigQuery, then SELECT, FROM and WHERE.
- **DataCamp:** Intermediate SQL, ch. 3 Aggregate Functions and ch. 4 Sorting and Grouping
- **Build:** Five GROUP BY queries with HAVING: monthly counts, an average per category, the top 3 groups.
- **You got it when:** You can say why WHERE cannot filter a SUM() and HAVING can.
- **Project:** [`projects/03-sql/2.2-aggregates-grouping`](../projects/03-sql/2.2-aggregates-grouping/)

### 2.3 Joins · 6.4 h

- **Read or watch:** pgexercises, the Basic section and the Joins and Subqueries section.
- **DataCamp:** Joining Data in SQL, ch. 1 Introducing Inner Joins and ch. 2 Outer, Cross and Self Joins
- **Build:** Build a two table schema, then write six joins: inner, left, one that drops rows, one that duplicates them on purpose.
- **You got it when:** You can say why the row count went up after a join, without guessing.
- **Project:** [`projects/03-sql/2.3-joins`](../projects/03-sql/2.3-joins/)

### 2.4 Subqueries and CTEs · 6.4 h

- **Read or watch:** pgexercises, the second half of Joins and Subqueries.
- **DataCamp:** Joining Data in SQL, ch. 4 Subqueries
- **Build:** Rewrite the three ugliest queries from 2.3 as CTEs, each CTE doing exactly one thing.
- **You got it when:** Each query now reads top to bottom like a sentence.
- **Project:** [`projects/03-sql/2.4-subqueries-ctes`](../projects/03-sql/2.4-subqueries-ctes/)

### 2.5 Windows · 6.4 h

- **Read or watch:** Kaggle Advanced SQL, the analytic functions lessons.
- **DataCamp:** Nothing new: Kaggle Advanced SQL is the material for this block
- **Build:** On one table: a running total, a rank per group, and a 7 day moving average.
- **You got it when:** You can explain ROW_NUMBER, RANK and DENSE_RANK on a tie you built yourself.
- **Project:** [`projects/03-sql/2.5-windows`](../projects/03-sql/2.5-windows/)

### 2.6 The game · 6.4 h

- **Read or watch:** SQL Murder Mystery, the whole thing.
- **DataCamp:** Nothing new. This is the test.
- **Build:** Solve it and commit the query trail, dead ends included.
- **You got it when:** You got the murderer with queries only, never by eyeballing a table.
- **Project:** [`projects/03-sql/2.6-game`](../projects/03-sql/2.6-game/)

### Checkpoint 2 — A database and 15 questions · 6.8 h

Done when:

- A script that creates the schema and loads the data from scratch
- 15 queries in one .sql file, a comment above each saying the question
- An ERD, and the answers as a table

**Self-check:** Hand the .sql file to someone who has the database. Every query runs without editing.

**Carries forward:** These queries are the reference you check your pandas joins against in stage 4.

**Project:** [`projects/03-sql/checkpoint`](../projects/03-sql/checkpoint/)

<details><summary>6 questions to answer before the checkpoint</summary>

1. INNER and LEFT JOIN in one sentence, and which one can silently lose rows?
2. Why can WHERE not filter an aggregate?
3. COUNT(*) and COUNT(column): what is the difference on a nullable column?
4. You join orders to items and total revenue doubles. What happened?
5. What does a window function give you that GROUP BY cannot?
6. What is a CTE for, apart from looking tidy?

</details>

## 3. Maths and statistics — 80 h · 80 days

**You can derive what a model is doing, and run and read a hypothesis test without a library hiding it.**

read 30 h · DataCamp 12 h · code 38 h · checkpoint 12 h · 7 blocks

| Block | Title | Hours | What you build |
|---|---|---|---|
| 3.1 | Linear algebra, visually first | 9.7 | Write dot, matmul, transpose and a 2x2 inverse in pure Python, then check all four against numpy on random matrices. |
| 3.2 | Linear algebra, properly | 9.7 | Do problem sets 1 and 2 from 18.06 and check against the published solutions after you finish, not before. |
| 3.3 | Describing data | 9.7 | Compute mean, median, trimmed mean, variance and the five number summary by hand, then the same in pandas, then explain each gap. |
| 3.4 | Distributions and the central limit theorem | 9.7 | Draw 10,000 samples of size 30 from an exponential distribution and plot the distribution of their means. |
| 3.5 | Probability you can simulate | 9.7 | Monte Carlo Monty Hall and the birthday problem in 20 lines each, then compare with the formula. |
| 3.6 | Hypothesis tests, by hand then by library | 9.7 | Two sample t-test on a real dataset: compute t and p with the formulas, then check with scipy, then write the conclusion in one sentence. |
| 3.7 | Gradient descent, the engine of everything after | 9.7 | Fit a line to noisy data by gradient descent from scratch, plot the loss per epoch, compare the coefficients with statsmodels. |

### 3.1 Linear algebra, visually first · 9.7 h

- **Read or watch:** 3Blue1Brown, the Essence of Linear Algebra series, all 16 short videos.
- **DataCamp:** Nothing yet: this section is visual, and DataCamp starts at 3.3
- **Build:** Write dot, matmul, transpose and a 2x2 inverse in pure Python, then check all four against numpy on random matrices.
- **You got it when:** Your matmul matches numpy on a 3x4 times 4x2, and you can draw what a projection does.
- **Project:** [`projects/04-maths-and-statistics/3.1-linear-algebra-visually`](../projects/04-maths-and-statistics/3.1-linear-algebra-visually/)

### 3.2 Linear algebra, properly · 9.7 h

- **Read or watch:** MIT 18.06 lectures 1 to 15, with Gilbert Strang. DSFS ch. 4 Linear Algebra alongside for the code.
- **DataCamp:** Nothing new
- **Build:** Do problem sets 1 and 2 from 18.06 and check against the published solutions after you finish, not before.
- **You got it when:** You can explain what a basis is using a matrix you built, not the definition from the book.
- **Project:** [`projects/04-maths-and-statistics/3.2-linear-algebra-properly`](../projects/04-maths-and-statistics/3.2-linear-algebra-properly/)

### 3.3 Describing data · 9.7 h

- **Read or watch:** PSDS ch. 1 Exploratory Data Analysis; DSFS ch. 5 Statistics.
- **DataCamp:** Introduction to Statistics in Python, ch. 1 Summary Statistics
- **Build:** Compute mean, median, trimmed mean, variance and the five number summary by hand, then the same in pandas, then explain each gap.
- **You got it when:** You can say why the mean of a skewed column misleads, using your own numbers.
- **Project:** [`projects/04-maths-and-statistics/3.3-describing-data`](../projects/04-maths-and-statistics/3.3-describing-data/)

### 3.4 Distributions and the central limit theorem · 9.7 h

- **Read or watch:** PSDS ch. 2 Data and Sampling Distributions.
- **DataCamp:** Introduction to Statistics in Python, ch. 3 More Distributions and the Central Limit Theorem; Sampling in Python, ch. 3 Sampling Distributions
- **Build:** Draw 10,000 samples of size 30 from an exponential distribution and plot the distribution of their means.
- **You got it when:** The plot is normal even though the data is not, and you can say what that buys you for a confidence interval.
- **Project:** [`projects/04-maths-and-statistics/3.4-distributions-central-limit`](../projects/04-maths-and-statistics/3.4-distributions-central-limit/)

### 3.5 Probability you can simulate · 9.7 h

- **Read or watch:** DSFS ch. 6 Probability.
- **DataCamp:** Introduction to Statistics in Python, ch. 2 Random Numbers and Probability
- **Build:** Monte Carlo Monty Hall and the birthday problem in 20 lines each, then compare with the formula.
- **You got it when:** Your simulation lands within a percent of the theory, and you can win the Monty Hall argument.
- **Project:** [`projects/04-maths-and-statistics/3.5-probability-you-can`](../projects/04-maths-and-statistics/3.5-probability-you-can/)

### 3.6 Hypothesis tests, by hand then by library · 9.7 h

- **Read or watch:** PSDS ch. 3 Statistical Experiments and Significance Testing; DSFS ch. 7 Hypothesis and Inference.
- **DataCamp:** Hypothesis Testing in Python, ch. 1 Hypothesis Testing Fundamentals and ch. 2 Two-Sample and ANOVA Tests
- **Build:** Two sample t-test on a real dataset: compute t and p with the formulas, then check with scipy, then write the conclusion in one sentence.
- **You got it when:** Your hand p-value matches scipy to 3 decimals, and your sentence says what the p-value is not.
- **Project:** [`projects/04-maths-and-statistics/3.6-hypothesis-tests-by`](../projects/04-maths-and-statistics/3.6-hypothesis-tests-by/)

### 3.7 Gradient descent, the engine of everything after · 9.7 h

- **Read or watch:** DSFS ch. 8 Gradient Descent.
- **DataCamp:** Introduction to Regression with statsmodels in Python, ch. 1 Simple Linear Regression Modeling
- **Build:** Fit a line to noisy data by gradient descent from scratch, plot the loss per epoch, compare the coefficients with statsmodels.
- **You got it when:** Coefficients within 1% of statsmodels, and the loss curve falls and then flattens.
- **Project:** [`projects/04-maths-and-statistics/3.7-gradient-descent-engine`](../projects/04-maths-and-statistics/3.7-gradient-descent-engine/)

### Checkpoint 3 — A full A/B test analysis · 12 h

Done when:

- The hypothesis written down before you looked at the result
- p-value, confidence interval and effect size, computed two ways
- A ship or do not ship decision, with the cost of being wrong stated

**Self-check:** Show it to someone and ask what they would do. If they ask so did it work, the decision paragraph is missing.

**Carries forward:** This test machinery is what stage 6 turns on a model's errors.

**Project:** [`projects/04-maths-and-statistics/checkpoint`](../projects/04-maths-and-statistics/checkpoint/)

<details><summary>7 questions to answer before the checkpoint</summary>

1. A p-value of 0.03 does not mean the effect is large. What does it mean?
2. You run 20 tests and one comes back at p = 0.04. What should you think?
3. Why does a 95% confidence interval narrow as n grows, and what does that not tell you?
4. Type I and Type II error, in the language of a smoke alarm.
5. Why is the median more useful than the mean on income data?
6. You compare five groups with five t-tests. Why is ANOVA the right test?
7. What does the central limit theorem promise, and about what?

</details>

## 4. Cleaning and exploring data — 45 h · 45 days

**You can take a file nobody wants to open and turn it into a table you trust, with every decision written down.**

read 8 h · DataCamp 10 h · code 27 h · checkpoint 6.8 h · 6 blocks

| Block | Title | Hours | What you build |
|---|---|---|---|
| 4.1 | NumPy arrays instead of loops | 6.4 | Ten drills: broadcasting, boolean masks, fancy indexing, np.where. Each answer is one line with no loop. |
| 4.2 | pandas: five questions, five chains | 6.4 | Merge three tables into one summary: one inner join, one left join with a fill, one concat. |
| 4.3 | Joining tables | 6.4 | Merge three tables into one summary: one inner join, one left join with a fill, one concat. |
| 4.4 | Cleaning, with a log | 6.4 | Clean a messy file of 2000 rows or more and write data_quality.md: one line per decision and the reason. |
| 4.5 | Charts that say something | 6.4 | Five charts from the cleaned table, each with a one line conclusion written under it. |
| 4.6 | Getting data in | 6.4 | One script that reads the same data from CSV, JSON, Excel and a SQLite table into one DataFrame. |

### 4.1 NumPy arrays instead of loops · 6.4 h

- **Read or watch:** Python for Data Analysis ch. 4 NumPy Basics is the spine. If a section reads too abstract, the Python Data Science Handbook ch. 2 notebooks are the same ideas as cells you can run.
- **DataCamp:** Introduction to Python, ch. 4 NumPy
- **Build:** Ten drills: broadcasting, boolean masks, fancy indexing, np.where. Each answer is one line with no loop.
- **You got it when:** You rewrote a loop over a million rows as one vectorised line and timed the difference.
- **Project:** [`projects/05-cleaning-and-exploring-data/4.1-numpy-arrays-instead`](../projects/05-cleaning-and-exploring-data/4.1-numpy-arrays-instead/)

### 4.2 pandas: five questions, five chains · 6.4 h

- **Read or watch:** Python for Data Analysis ch. 5 Getting Started with pandas and ch. 10 Data Aggregation and Group Operations. The Python Data Science Handbook ch. 3, and Python for Data Analysis ch. 8 Data Wrangling: Join, Combine and Reshape, for the merge semantics.
- **DataCamp:** Joining Data with pandas, all four chapters
- **Build:** Merge three tables into one summary: one inner join, one left join with a fill, one concat.
- **You got it when:** You predict the row count before every merge, and you are right.
- **Project:** [`projects/05-cleaning-and-exploring-data/4.2-pandas-five-questions`](../projects/05-cleaning-and-exploring-data/4.2-pandas-five-questions/)

### 4.3 Joining tables · 6.4 h

- **Read or watch:** Python for Data Analysis ch. 8 Data Wrangling: Join, Combine and Reshape, the parts on merge and join.
- **DataCamp:** Joining Data with pandas, all four chapters
- **Build:** Merge three tables into one summary: one inner join, one left join with a fill, one concat.
- **You got it when:** You can say how many rows you expect before you run the merge, and be right.
- **Project:** [`projects/05-cleaning-and-exploring-data/4.3-joining-tables`](../projects/05-cleaning-and-exploring-data/4.3-joining-tables/)

### 4.4 Cleaning, with a log · 6.4 h

- **Read or watch:** Nothing to read: this section is the work.
- **DataCamp:** Cleaning Data in Python, all four chapters; Exploratory Data Analysis in Python, ch. 2 Data Cleaning and Imputation
- **Build:** Clean a messy file of 2000 rows or more and write data_quality.md: one line per decision and the reason.
- **You got it when:** Someone else can rerun your cleaning script on next month's file and get a clean table.
- **Project:** [`projects/05-cleaning-and-exploring-data/4.4-cleaning-log`](../projects/05-cleaning-and-exploring-data/4.4-cleaning-log/)

### 4.5 Charts that say something · 6.4 h

- **Read or watch:** Python for Data Analysis ch. 9 Plotting and Visualization; From Data to Viz, the decision tree. The Python Data Science Handbook ch. 4 notebooks are the same plots as cells.
- **DataCamp:** Introduction to Data Visualization with Matplotlib and Introduction to Data Visualization with Seaborn
- **Build:** Five charts from the cleaned table, each with a one line conclusion written under it.
- **You got it when:** Every chart's title is a claim, and the caption says what to do about it.
- **Project:** [`projects/05-cleaning-and-exploring-data/4.5-charts-say-something`](../projects/05-cleaning-and-exploring-data/4.5-charts-say-something/)

### 4.6 Getting data in · 6.4 h

- **Read or watch:** Nothing to read: the DataCamp chapters cover the formats.
- **DataCamp:** Introduction to Importing Data in Python, all three chapters
- **Build:** One script that reads the same data from CSV, JSON, Excel and a SQLite table into one DataFrame.
- **You got it when:** It runs on a machine that has none of your files cached.
- **Project:** [`projects/05-cleaning-and-exploring-data/4.6-getting-data`](../projects/05-cleaning-and-exploring-data/4.6-getting-data/)

### Checkpoint 4 — A data quality report · 6.8 h

Done when:

- A script that goes from the raw file to the clean table in one command
- data_quality.md with a reason for every decision
- Five questions answered and five charts, each with a conclusion

**Self-check:** Delete your cleaned file and run the script again. It rebuilds the same table, byte for byte.

**Carries forward:** The cleaned table is the input to stage 5, so this is the last stage where a messy file costs you nothing.

**Project:** [`projects/05-cleaning-and-exploring-data/checkpoint`](../projects/05-cleaning-and-exploring-data/checkpoint/)

<details><summary>6 questions to answer before the checkpoint</summary>

1. A column is 12% missing. Name the three honest options and when each is wrong.
2. Why is drop_duplicates() dangerous without a key?
3. Why does writing to a slice of a DataFrame sometimes silently do nothing?
4. You impute the mean before splitting into train and test. What did you leak?
5. A bar chart with 40 categories: what is wrong, and what do you draw instead?
6. Why does a bar chart whose y-axis starts at 3 mislead?

</details>

## 5. Classical machine learning — 120 h · 120 days

**You can take a table, choose a model for a reason, validate it honestly, and explain why it fails where it fails.**

read 30 h · DataCamp 24 h · code 66 h · checkpoint 18 h · 8 blocks

| Block | Title | Hours | What you build |
|---|---|---|---|
| 5.1 | What a model actually is | 12.8 | Iris in 12 lines: split, fit, predict, score. Then fit on the test set on purpose and watch the score lie. |
| 5.2 | Nearest neighbours and naive Bayes, by hand | 12.8 | Write kNN and naive Bayes in numpy, about 60 lines each, then compare accuracy with sklearn on the same split. |
| 5.3 | Regression | 12.8 | Fit the same regression four ways: by hand, sklearn, statsmodels, and a regularised version. Compare coefficients and standard errors. |
| 5.4 | Logistic regression | 12.8 | Implement sigmoid plus gradient descent for a binary target, then compare coefficients and AUC with sklearn. |
| 5.5 | Trees and ensembles | 12.8 | Fit a depth 3 tree, draw it, then a random forest and a boosted model on the same split. Table the three scores. |
| 5.6 | Validation, and the leak that flatters you | 12.8 | Build a pipeline with a deliberate leak, scale or impute before the split, show the inflated score, fix it, show the honest one. |
| 5.7 | Features and pipelines | 12.8 | One ColumnTransformer pipeline: numeric impute and scale, categorical impute and one-hot, then a model. Fit and predict in one call. |
| 5.8 | Clustering and dimensionality | 12.8 | k-means on a real table: pick k with the elbow and the silhouette, then colour the points by cluster and by the truth. |

### 5.1 What a model actually is · 12.8 h

- **Read or watch:** DSFS ch. 11 Machine Learning; HOML3 ch. 1 and ch. 2, notebook 01_the_machine_learning_landscape and the framing part of 02.
- **DataCamp:** Understanding Machine Learning, all three chapters
- **Build:** Iris in 12 lines: split, fit, predict, score. Then fit on the test set on purpose and watch the score lie.
- **You got it when:** You can say what the model learned in one sentence, without using the word algorithm.
- **Project:** [`projects/06-classical-machine-learning/5.1-what-model-actually`](../projects/06-classical-machine-learning/5.1-what-model-actually/)

### 5.2 Nearest neighbours and naive Bayes, by hand · 12.8 h

- **Read or watch:** DSFS ch. 12 k-Nearest Neighbors and ch. 13 Naive Bayes; HOML3 ch. 3 Classification, notebook 03.
- **DataCamp:** Supervised Learning with scikit-learn, ch. 1 Classification
- **Build:** Write kNN and naive Bayes in numpy, about 60 lines each, then compare accuracy with sklearn on the same split.
- **You got it when:** Your accuracy is within a point of sklearn's, and you know why the gap is not zero.
- **Project:** [`projects/06-classical-machine-learning/5.2-nearest-neighbours-naive`](../projects/06-classical-machine-learning/5.2-nearest-neighbours-naive/)

### 5.3 Regression · 12.8 h

- **Read or watch:** DSFS ch. 14 Simple Linear Regression and ch. 15 Multiple Regression; HOML3 ch. 4 Training Models, notebook 04.
- **DataCamp:** Supervised Learning with scikit-learn, ch. 2 Regression; Introduction to Regression with statsmodels, ch. 2 and ch. 3
- **Build:** Fit the same regression four ways: by hand, sklearn, statsmodels, and a regularised version. Compare coefficients and standard errors.
- **You got it when:** You can explain why the four differ, not just that they do.
- **Project:** [`projects/06-classical-machine-learning/5.3-regression`](../projects/06-classical-machine-learning/5.3-regression/)

### 5.4 Logistic regression · 12.8 h

- **Read or watch:** DSFS ch. 16 Logistic Regression.
- **DataCamp:** Introduction to Regression with statsmodels in Python, ch. 4 Simple Logistic Regression Modeling
- **Build:** Implement sigmoid plus gradient descent for a binary target, then compare coefficients and AUC with sklearn.
- **You got it when:** Your loss falls at every step and your AUC is within 0.02 of sklearn's.
- **Project:** [`projects/06-classical-machine-learning/5.4-logistic-regression`](../projects/06-classical-machine-learning/5.4-logistic-regression/)

### 5.5 Trees and ensembles · 12.8 h

- **Read or watch:** DSFS ch. 17 Decision Trees; HOML3 ch. 6 Decision Trees and ch. 7 Ensemble Learning, notebooks 06 and 07.
- **DataCamp:** Machine Learning with Tree-Based Models in Python, ch. 1, ch. 2 and ch. 3
- **Build:** Fit a depth 3 tree, draw it, then a random forest and a boosted model on the same split. Table the three scores.
- **You got it when:** You can point at the tree's first split and say why the model chose that feature.
- **Project:** [`projects/06-classical-machine-learning/5.5-trees-ensembles`](../projects/06-classical-machine-learning/5.5-trees-ensembles/)

### 5.6 Validation, and the leak that flatters you · 12.8 h

- **Read or watch:** HOML3 ch. 2 End-to-End Project, notebook 02, and the cross-validation part of ch. 4; Kaggle Intermediate Machine Learning.
- **DataCamp:** Model Validation in Python, ch. 1, ch. 2 and ch. 3
- **Build:** Build a pipeline with a deliberate leak, scale or impute before the split, show the inflated score, fix it, show the honest one.
- **You got it when:** Both numbers are in the notebook, labelled, and you can say which one an interviewer would catch.
- **Project:** [`projects/06-classical-machine-learning/5.6-validation-leak-flatters`](../projects/06-classical-machine-learning/5.6-validation-leak-flatters/)

### 5.7 Features and pipelines · 12.8 h

- **Read or watch:** HOML3 ch. 2, the feature engineering section, for the reasoning.
- **DataCamp:** Feature Engineering for Machine Learning in Python, ch. 1, ch. 2 and ch. 3; Supervised Learning with scikit-learn, ch. 4 Preprocessing and Pipelines
- **Build:** One ColumnTransformer pipeline: numeric impute and scale, categorical impute and one-hot, then a model. Fit and predict in one call.
- **You got it when:** The pipeline runs on a raw CSV with strings and NaNs, untouched.
- **Project:** [`projects/06-classical-machine-learning/5.7-features-pipelines`](../projects/06-classical-machine-learning/5.7-features-pipelines/)

### 5.8 Clustering and dimensionality · 12.8 h

- **Read or watch:** HOML3 ch. 8 Dimensionality Reduction and ch. 9 Unsupervised Learning, notebooks 08 and 09.
- **DataCamp:** Unsupervised Learning in Python, all four chapters; Cluster Analysis in Python, ch. 1 to ch. 3
- **Build:** k-means on a real table: pick k with the elbow and the silhouette, then colour the points by cluster and by the truth.
- **You got it when:** You can say what the clusters mean in business words, or say plainly that they mean nothing.
- **Project:** [`projects/06-classical-machine-learning/5.8-clustering-dimensionality`](../projects/06-classical-machine-learning/5.8-clustering-dimensionality/)

### Checkpoint 5 — A Kaggle Playground competition · 18 h

Done when:

- A validation set fixed on day one and never touched again
- Three models compared in one table, with the metric and the split named
- Error analysis of 20 wrong rows, and a short write-up

**Self-check:** Your leaderboard score and your local score are within noise of each other. If local is much better, you are leaking.

**Carries forward:** This model and its errors are what stage 6 examines and stage 8 ships.

**Project:** [`projects/06-classical-machine-learning/checkpoint`](../projects/06-classical-machine-learning/checkpoint/)

<details><summary>7 questions to answer before the checkpoint</summary>

1. Training accuracy 0.99, test accuracy 0.71. What is happening and what do you change first?
2. Why is accuracy a bad metric on a 2% positive class?
3. Parameter and hyperparameter: what is the difference?
4. Give one concrete example of leakage from your own project.
5. Why does k-fold cross-validation estimate better than one train/test split?
6. Random forest or gradient boosting: when does each win?
7. Your model is 92% accurate and useless. How?

</details>

## 6. Evaluation and experiments — 35 h · 35 days

**You can say whether a model is good, for whom and under what conditions, and defend it in a meeting.**

read 12 h · DataCamp 5 h · code 18 h · checkpoint 5.2 h · 5 blocks

| Block | Title | Hours | What you build |
|---|---|---|---|
| 6.1 | What makes a model good | 6 | Take your stage 5 model and write the 10 rules of ML that apply to it, one sentence each on how you meet or break it. |
| 6.2 | Metrics you can compute by hand | 6 | From a confusion matrix, compute precision, recall, F1 and the ROC points for three thresholds by hand, then check with sklearn. |
| 6.3 | Calibration and subgroups | 6 | A reliability curve, plus a table of recall per subgroup (city, age band), plus one sentence on which group the model fails. |
| 6.4 | A/B tests, from design to decision | 6 | Analyse a public A/B dataset end to end: power first, then the test, then the decision with the cost of each error. |
| 6.5 | The model card | 6 | One page: intended use, training data, metrics overall and per subgroup, failure modes, who gets hurt. |

### 6.1 What makes a model good · 6 h

- **Read or watch:** DSfB ch. 5 Overfitting and Its Avoidance and ch. 7 What Is a Good Model; Google's Rules of ML, once, end to end.
- **DataCamp:** Nothing new. This section is argument, not syntax
- **Build:** Take your stage 5 model and write the 10 rules of ML that apply to it, one sentence each on how you meet or break it.
- **You got it when:** Each of your ten lines names something in your own code.
- **Project:** [`projects/07-evaluation-and-experiments/6.1-what-makes-model`](../projects/07-evaluation-and-experiments/6.1-what-makes-model/)

### 6.2 Metrics you can compute by hand · 6 h

- **Read or watch:** PSDS ch. 5 Classification; DSfB ch. 8 Visualizing Model Performance.
- **DataCamp:** Supervised Learning with scikit-learn, ch. 3 Fine-Tuning Your Model
- **Build:** From a confusion matrix, compute precision, recall, F1 and the ROC points for three thresholds by hand, then check with sklearn.
- **You got it when:** Your numbers match sklearn's, and you can say which threshold you would ship and why.
- **Project:** [`projects/07-evaluation-and-experiments/6.2-metrics-you-can`](../projects/07-evaluation-and-experiments/6.2-metrics-you-can/)

### 6.3 Calibration and subgroups · 6 h

- **Read or watch:** HOML3 ch. 3, the precision and recall tradeoff section; the permutation importance chapter of Interpretable Machine Learning.
- **DataCamp:** Model Validation in Python, ch. 2 Validation Basics
- **Build:** A reliability curve, plus a table of recall per subgroup (city, age band), plus one sentence on which group the model fails.
- **You got it when:** You found a subgroup where the model is materially worse, or you can show it is not.
- **Project:** [`projects/07-evaluation-and-experiments/6.3-calibration-subgroups`](../projects/07-evaluation-and-experiments/6.3-calibration-subgroups/)

### 6.4 A/B tests, from design to decision · 6 h

- **Read or watch:** PSDS ch. 3, read again now for the design; Experiment Guide, the sections on power and peeking.
- **DataCamp:** Hypothesis Testing in Python, ch. 3 Proportion Tests
- **Build:** Analyse a public A/B dataset end to end: power first, then the test, then the decision with the cost of each error.
- **You got it when:** Your write-up says what you would have done if the result had gone the other way.
- **Project:** [`projects/07-evaluation-and-experiments/6.4-b-tests-from`](../projects/07-evaluation-and-experiments/6.4-b-tests-from/)

### 6.5 The model card · 6 h

- **Read or watch:** DSfB ch. 7 again, for the language of a good model.
- **DataCamp:** Nothing new
- **Build:** One page: intended use, training data, metrics overall and per subgroup, failure modes, who gets hurt.
- **You got it when:** A colleague who did not build it reads the card and can name a case where it should not be used.
- **Project:** [`projects/07-evaluation-and-experiments/6.5-model-card`](../projects/07-evaluation-and-experiments/6.5-model-card/)

### Checkpoint 6 — A model card and a second look · 5.2 h

Done when:

- A calibration curve and a subgroup table for the stage 5 model
- A model card with a real failure section
- One concrete change you would make with more data, and why

**Self-check:** Give the card to someone who did not build the model and ask them to name a case it should not be used for.

**Carries forward:** The failure section becomes the monitoring plan in stage 8.

**Project:** [`projects/07-evaluation-and-experiments/checkpoint`](../projects/07-evaluation-and-experiments/checkpoint/)

<details><summary>6 questions to answer before the checkpoint</summary>

1. Precision or recall for a cancer screen, and why?
2. What does a model that is calibrated but inaccurate look like?
3. ROC-AUC of 0.9 and the model is useless in production. Give two ways that happens.
4. Business metric and model metric, with an example.
5. Why does a subgroup analysis matter more than the overall number?
6. What is a model card for?

</details>

## 7. Deep learning — 110 h · 110 days

**You can write backprop yourself, train a small network on your own data, and fine-tune a pretrained model.**

read 25 h · DataCamp 8 h · code 77 h · checkpoint 16.5 h · 6 blocks

| Block | Title | Hours | What you build |
|---|---|---|---|
| 7.1 | The whole picture in a week | 15.6 | Run every lab. In one of them change the architecture and record what the accuracy did. |
| 7.2 | Backprop, by hand | 15.6 | Write a two layer net in numpy with manual gradients, train it on 5,000 MNIST rows, print the loss every epoch. |
| 7.3 | The same net in a framework | 15.6 | Rebuild the 7.2 net in Keras and reach the same accuracy in fewer lines. |
| 7.4 | Vision | 15.6 | Fine-tune a pretrained CNN on a small image set, under 5,000 images: freeze, then unfreeze the last block. |
| 7.5 | Sequences and attention | 15.6 | Train a character level model on Arabic text, sample from it, then implement one attention head yourself. |
| 7.6 | Fine-tune something real | 15.6 | Fine-tune a small pretrained model for Arabic sentiment, holding out a test set you never touch until the end. |

### 7.1 The whole picture in a week · 15.6 h

- **Read or watch:** MIT 6.S191, the lectures, then the labs on GitHub.
- **DataCamp:** Understanding Machine Learning, ch. 3 Deep Learning
- **Build:** Run every lab. In one of them change the architecture and record what the accuracy did.
- **You got it when:** You can explain what a convolution does using the numbers from your own lab.
- **Project:** [`projects/08-deep-learning/7.1-whole-picture-week`](../projects/08-deep-learning/7.1-whole-picture-week/)

### 7.2 Backprop, by hand · 15.6 h

- **Read or watch:** DSFS ch. 18 Neural Networks; Karpathy's spelled-out intro to backpropagation, building micrograd, 2h25m.
- **DataCamp:** Nothing new: this is the section no course can do for you
- **Build:** Write a two layer net in numpy with manual gradients, train it on 5,000 MNIST rows, print the loss every epoch.
- **You got it when:** Your gradients match a numerical check to 1e-6, and the loss falls.
- **Project:** [`projects/08-deep-learning/7.2-backprop-by-hand`](../projects/08-deep-learning/7.2-backprop-by-hand/)

### 7.3 The same net in a framework · 15.6 h

- **Read or watch:** DSFS ch. 19 Deep Learning; HOML3 ch. 10 and ch. 11, notebooks 10 and 11.
- **DataCamp:** Introduction to Deep Learning with Keras, ch. 1, ch. 2 and ch. 3
- **Build:** Rebuild the 7.2 net in Keras and reach the same accuracy in fewer lines.
- **You got it when:** Same accuracy, and you can name the three lines that replaced your entire backward pass.
- **Project:** [`projects/08-deep-learning/7.3-same-net-framework`](../projects/08-deep-learning/7.3-same-net-framework/)

### 7.4 Vision · 15.6 h

- **Read or watch:** HOML3 ch. 14 Deep Computer Vision, notebook 14.
- **DataCamp:** Introduction to Deep Learning with Keras, ch. 4 Advanced Model Architectures
- **Build:** Fine-tune a pretrained CNN on a small image set, under 5,000 images: freeze, then unfreeze the last block.
- **You got it when:** You beat the frozen baseline, and you can say how many images you would need for more.
- **Project:** [`projects/08-deep-learning/7.4-vision`](../projects/08-deep-learning/7.4-vision/)

### 7.5 Sequences and attention · 15.6 h

- **Read or watch:** HOML3 ch. 15 Processing Sequences and ch. 16 NLP with RNNs and Attention, notebooks 15 and 16; Karpathy's Let's build GPT.
- **DataCamp:** Feature Engineering for NLP in Python, ch. 2 Text preprocessing, POS and NER, and ch. 4 TF-IDF and similarity
- **Build:** Train a character level model on Arabic text, sample from it, then implement one attention head yourself.
- **You got it when:** The samples look like the language, and you can draw the shape of every tensor in attention.
- **Project:** [`projects/08-deep-learning/7.5-sequences-attention`](../projects/08-deep-learning/7.5-sequences-attention/)

### 7.6 Fine-tune something real · 15.6 h

- **Read or watch:** Hugging Face Transformers course, ch. 1 to ch. 3.
- **DataCamp:** Feature Engineering for NLP in Python, ch. 3 N-Gram models
- **Build:** Fine-tune a small pretrained model for Arabic sentiment, holding out a test set you never touch until the end.
- **You got it when:** You report a test number, a confusion matrix, and the ten rows it got most wrong.
- **Project:** [`projects/08-deep-learning/7.6-fine-tune-something`](../projects/08-deep-learning/7.6-fine-tune-something/)

### Checkpoint 7 — A small GPT and an Arabic model · 16.5 h

Done when:

- Numpy backprop with a numerical gradient check
- A small GPT trained on your own text, with samples you can show
- An Arabic classifier with a held-out test score and its confusion matrix

**Self-check:** Re-run from a clean environment with one command and get the same test score, within a point.

**Carries forward:** The Arabic model and the GPT are two of the three portfolio projects in stage 10.

**Project:** [`projects/08-deep-learning/checkpoint`](../projects/08-deep-learning/checkpoint/)

<details><summary>7 questions to answer before the checkpoint</summary>

1. Why does a deep network need non-linear activations?
2. What does the learning rate do to the loss curve at 10x too high and 10x too low?
3. Batch normalisation at inference: what is different?
4. Why does dropout apply only in training?
5. Attention in one sentence: what is it weighting?
6. You fine-tune a pretrained model on 500 rows and it forgets everything. What happened, and what do you change?
7. Why do you never tune on the test set?

</details>

## 8. Shipping and engineering — 50 h · 50 days

**Your model answers a request at a URL, has tests, and deploys with one command.**

read 8 h · DataCamp 8 h · code 34 h · checkpoint 7.5 h · 5 blocks

| Block | Title | Hours | What you build |
|---|---|---|---|
| 8.1 | An API around the model | 8.5 | POST /predict with a pydantic input model, a 422 on bad input, and a /health endpoint. |
| 8.2 | Tests that catch the next bug | 8.5 | Five pytest tests: happy path, bad input, missing field, a known answer case, and the output shape. Then run them in GitHub Actions. |
| 8.3 | Docker | 8.5 | A Dockerfile for the API. docker run -p 8000:8000 and the same curl works. |
| 8.4 | A link someone can open | 8.5 | Deploy it, put the URL in the README, and record a 30 second GIF of it working. |
| 8.5 | Tracking and monitoring | 8.5 | Log three training runs in MLflow, compare them in the UI, then log one row per prediction request. |

### 8.1 An API around the model · 8.5 h

- **Read or watch:** FastAPI tutorial, the first ten sections, in order.
- **DataCamp:** Software Engineering Principles in Python, ch. 2 Writing a Python Module
- **Build:** POST /predict with a pydantic input model, a 422 on bad input, and a /health endpoint.
- **You got it when:** A curl with a wrong field returns a readable 422, not a 500.
- **Project:** [`projects/09-shipping-and-engineering/8.1-api-around-model`](../projects/09-shipping-and-engineering/8.1-api-around-model/)

### 8.2 Tests that catch the next bug · 8.5 h

- **Read or watch:** Nothing to read: the DataCamp chapters are the material.
- **DataCamp:** Introduction to Testing in Python, all four chapters
- **Build:** Five pytest tests: happy path, bad input, missing field, a known answer case, and the output shape. Then run them in GitHub Actions.
- **You got it when:** pytest finishes in under 5 seconds and CI runs it on every push.
- **Project:** [`projects/09-shipping-and-engineering/8.2-tests-catch-next`](../projects/09-shipping-and-engineering/8.2-tests-catch-next/)

### 8.3 Docker · 8.5 h

- **Read or watch:** Docker's Get Started, parts 1 to 3.
- **DataCamp:** Introduction to Docker, ch. 1 Using Docker Containers and ch. 2 Writing Your Own Docker Images
- **Build:** A Dockerfile for the API. docker run -p 8000:8000 and the same curl works.
- **You got it when:** The image builds on a machine that has never seen your virtualenv.
- **Project:** [`projects/09-shipping-and-engineering/8.3-docker`](../projects/09-shipping-and-engineering/8.3-docker/)

### 8.4 A link someone can open · 8.5 h

- **Read or watch:** Hugging Face Spaces docs, or Streamlit Community Cloud, whichever you use.
- **DataCamp:** Nothing new
- **Build:** Deploy it, put the URL in the README, and record a 30 second GIF of it working.
- **You got it when:** You opened the link from your phone on mobile data, signed out of everything, and it worked.
- **Project:** [`projects/09-shipping-and-engineering/8.4-link-someone-can`](../projects/09-shipping-and-engineering/8.4-link-someone-can/)

### 8.5 Tracking and monitoring · 8.5 h

- **Read or watch:** Made With ML, the monitoring chapter.
- **DataCamp:** Introduction to MLflow, all four chapters
- **Build:** Log three training runs in MLflow, compare them in the UI, then log one row per prediction request.
- **You got it when:** You can answer which run produced the deployed model from the registry, not from memory.
- **Project:** [`projects/09-shipping-and-engineering/8.5-tracking-monitoring`](../projects/09-shipping-and-engineering/8.5-tracking-monitoring/)

### Checkpoint 8 — A model with a link · 7.5 h

Done when:

- The API runs locally and in Docker
- A public link that works without you
- Tests and CI green, demo link at the top of the README

**Self-check:** Kill your laptop, open the link on your phone. If it works, it is shipped.

**Carries forward:** This link is portfolio project one.

**Project:** [`projects/09-shipping-and-engineering/checkpoint`](../projects/09-shipping-and-engineering/checkpoint/)

<details><summary>6 questions to answer before the checkpoint</summary>

1. What is the difference between a 422 and a 500, and which one is your fault?
2. Why does a test that needs the network make CI flaky?
3. What does a Docker image contain that your repo does not?
4. Your model is deployed and its accuracy drops over a month. Name two causes.
5. Why log prediction inputs?
6. What is the smallest useful CI pipeline for this project?

</details>

## 9. LLMs and applications — 70 h · 70 days

**You can build a RAG system on your own documents, measure whether it is right, and put it on a schedule.**

read 12 h · DataCamp 12 h · code 46 h · checkpoint 10.5 h · 6 blocks

| Block | Title | Hours | What you build |
|---|---|---|---|
| 9.1 | How these models work, and how they are trained | 9.9 | Tokenise 20 of your own sentences with two tokenizers and compare the token counts and the split points. |
| 9.2 | Calling a model in code | 9.9 | A script with retries, a timeout, a token counter, and a cost line per call. |
| 9.3 | Embeddings and a vector store | 9.9 | Embed 100 of your documents, store them, and retrieve the top 3 for 10 questions you know the answers to. |
| 9.4 | RAG, end to end | 9.9 | RAG on your own notes: retrieve, answer, and cite the source chunk for every claim. |
| 9.5 | Measuring it | 9.9 | A 30 question eval set with expected answers. Score retrieval hit rate and answer correctness separately. |
| 9.6 | On a schedule | 9.9 | A DAG that rebuilds the index nightly and logs the document count. |

### 9.1 How these models work, and how they are trained · 9.9 h

- **Read or watch:** Hugging Face LLM course, ch. 1 to ch. 3.
- **DataCamp:** Introduction to LLMs in Python, ch. 1 Getting Started and ch. 2 Fine-tuning LLMs
- **Build:** Tokenise 20 of your own sentences with two tokenizers and compare the token counts and the split points.
- **You got it when:** You can say why Arabic costs more tokens than English on the same sentence, with the numbers in front of you.
- **Project:** [`projects/10-llms-and-applications/9.1-how-these-models`](../projects/10-llms-and-applications/9.1-how-these-models/)

### 9.2 Calling a model in code · 9.9 h

- **Read or watch:** Hugging Face LLM Course, ch. 2 and ch. 3: using a model from the Hub, and fine-tuning one.
- **DataCamp:** Working with the OpenAI API, all three chapters
- **Build:** A script with retries, a timeout, a token counter, and a cost line per call.
- **You got it when:** Kill the network mid-run: it retries twice, fails with a readable message, and the cost log is still right.
- **Project:** [`projects/10-llms-and-applications/9.2-calling-model-code`](../projects/10-llms-and-applications/9.2-calling-model-code/)

### 9.3 Embeddings and a vector store · 9.9 h

- **Read or watch:** LLM Zoomcamp, Module 2: Vector Search. Build an index by hand before you touch a vector database.
- **DataCamp:** Introduction to Embeddings with the OpenAI API, all three chapters
- **Build:** Embed 100 of your documents, store them, and retrieve the top 3 for 10 questions you know the answers to.
- **You got it when:** For 7 of the 10, the right document is in the top 3.
- **Project:** [`projects/10-llms-and-applications/9.3-embeddings-vector-store`](../projects/10-llms-and-applications/9.3-embeddings-vector-store/)

### 9.4 RAG, end to end · 9.9 h

- **Read or watch:** LLM Zoomcamp, Module 1: Agentic RAG.
- **DataCamp:** Nothing new: the Zoomcamp is the material
- **Build:** RAG on your own notes: retrieve, answer, and cite the source chunk for every claim.
- **You got it when:** Every answer shows its sources, and you can point at a wrong answer and see which chunk caused it.
- **Project:** [`projects/10-llms-and-applications/9.4-rag-end-end`](../projects/10-llms-and-applications/9.4-rag-end-end/)

### 9.5 Measuring it · 9.9 h

- **Read or watch:** LLM Zoomcamp, Module 4: Evaluation, offline and online.
- **DataCamp:** Introduction to LLMs in Python, ch. 3 Evaluating LLM performance
- **Build:** A 30 question eval set with expected answers. Score retrieval hit rate and answer correctness separately.
- **You got it when:** You have a number you can improve, and one change that improved it.
- **Project:** [`projects/10-llms-and-applications/9.5-measuring`](../projects/10-llms-and-applications/9.5-measuring/)

### 9.6 On a schedule · 9.9 h

- **Read or watch:** Data Engineering Zoomcamp, the Airflow module.
- **DataCamp:** Introduction to Apache Airflow in Python, all four chapters
- **Build:** A DAG that rebuilds the index nightly and logs the document count.
- **You got it when:** You broke it on purpose with a bad path, and the DAG failed loudly instead of silently.
- **Project:** [`projects/10-llms-and-applications/9.6-schedule`](../projects/10-llms-and-applications/9.6-schedule/)

### Checkpoint 9 — RAG on your own notes · 10.5 h

Done when:

- An index of your own documents, rebuilt by one command
- Answers that cite their source chunks
- A 30 question eval with a score, and one measured improvement

**Self-check:** Ask it five questions you know the answer to and five you do not. Does it say it does not know on the second five?

**Carries forward:** This is portfolio project two.

**Project:** [`projects/10-llms-and-applications/checkpoint`](../projects/10-llms-and-applications/checkpoint/)

<details><summary>6 questions to answer before the checkpoint</summary>

1. Why not paste your whole notes folder into the prompt?
2. What does an embedding model produce, and why does cosine similarity work on it?
3. Your RAG answers are wrong but retrieval looks right. What is the next suspect?
4. Why is the answer looks good not an evaluation?
5. Fine-tuning or RAG for a knowledge question?
6. What does chunk overlap buy you?

</details>

## 10. Portfolio and the job — 40 h · 40 days

**Three projects with working links, each explained in a minute, and a CV that matches them.**

read 8 h · DataCamp 0 h · code 32 h · checkpoint 6 h · 5 blocks

| Block | Title | Hours | What you build |
|---|---|---|---|
| 10.1 | Pick the three | 6.8 | For each candidate project, write the problem in one line and the result in one line with a number in it. |
| 10.2 | The README that gets read | 6.8 | Rewrite three READMEs: problem, result with a number, one image, how to run it, limitations. |
| 10.3 | Links that work | 6.8 | Open all three demo links from your phone, on mobile data, signed out of everything. |
| 10.4 | Interview reps | 6.8 | Answer 30 questions out loud, recorded, then listen back to five of them. |
| 10.5 | CV and LinkedIn | 6.8 | Rewrite the CV around the three projects. Each line starts with a verb and ends with a number. |

### 10.1 Pick the three · 6.8 h

- **Read or watch:** DSfB ch. 2 Business Problems and Data Science Solutions.
- **DataCamp:** Nothing new
- **Build:** For each candidate project, write the problem in one line and the result in one line with a number in it.
- **You got it when:** If you cannot write the result with a number, the project is not done.
- **Project:** [`projects/11-portfolio-and-the-job/10.1-pick-three`](../projects/11-portfolio-and-the-job/10.1-pick-three/)

### 10.2 The README that gets read · 6.8 h

- **Read or watch:** DSfB ch. 13 Data Science and Business Strategy.
- **DataCamp:** Nothing new
- **Build:** Rewrite three READMEs: problem, result with a number, one image, how to run it, limitations.
- **You got it when:** A stranger reads for 40 seconds and can say what it does and whether it worked.
- **Project:** [`projects/11-portfolio-and-the-job/10.2-readme-gets-read`](../projects/11-portfolio-and-the-job/10.2-readme-gets-read/)

### 10.3 Links that work · 6.8 h

- **Read or watch:** Nothing to read.
- **DataCamp:** Nothing new
- **Build:** Open all three demo links from your phone, on mobile data, signed out of everything.
- **You got it when:** All three load in under 10 seconds and do something without a login.
- **Project:** [`projects/11-portfolio-and-the-job/10.3-links-work`](../projects/11-portfolio-and-the-job/10.3-links-work/)

### 10.4 Interview reps · 6.8 h

- **Read or watch:** ML Interviews Book, ch. 1 to ch. 3.
- **DataCamp:** Nothing new
- **Build:** Answer 30 questions out loud, recorded, then listen back to five of them.
- **You got it when:** You can explain your own project's biggest weakness without flinching.
- **Project:** [`projects/11-portfolio-and-the-job/10.4-interview-reps`](../projects/11-portfolio-and-the-job/10.4-interview-reps/)

### 10.5 CV and LinkedIn · 6.8 h

- **Read or watch:** Nothing to read.
- **DataCamp:** Nothing new
- **Build:** Rewrite the CV around the three projects. Each line starts with a verb and ends with a number.
- **You got it when:** Someone who knows you reads it and does not ask what you actually did.
- **Project:** [`projects/11-portfolio-and-the-job/10.5-cv-linkedin`](../projects/11-portfolio-and-the-job/10.5-cv-linkedin/)

### Checkpoint 10 — Three projects and their links · 6 h

Done when:

- Three repos with the README shape from 10.2
- Three demo links that work signed out
- CV and LinkedIn rewritten around them

**Self-check:** Send the three links to a friend in the industry and ask which one they would ask about. If they pick the wrong one, that is the one to fix.

**Carries forward:** End of the path. Everything after this is applying.

**Project:** [`projects/11-portfolio-and-the-job/checkpoint`](../projects/11-portfolio-and-the-job/checkpoint/)

<details><summary>5 questions to answer before the checkpoint</summary>

1. Three deep projects or ten shallow ones: why does depth win?
2. What belongs in the first two lines of a README?
3. Why does a working demo link beat a notebook on GitHub?
4. What is the strongest answer to what would you do differently?
5. Why put limitations in the README?

</details>

## Prior credit

7 DataCamp courses were finished before day 1. They cover the DataCamp line of 13 blocks, 18.5 h in all.

| Course, finished before day 1 | Covers the DataCamp line of |
|---|---|
| Introduction to Python | 0.1, 1.1, 1.3, 4.1 |
| Intermediate Python | 1.2, 1.6 |
| Data Manipulation with Pandas | no block names it |
| Joining Data with Pandas | 4.2, 4.3 |
| Introduction to Statistics in Python | 3.3, 3.4, 3.5 |
| Data Visualization with Seaborn | 4.5 |
| Exploratory Data Analysis in Python | 4.4 |

The blocks stay open: the reading and the code in each one are still the work. The plan's hours are unchanged; the credit only means the DataCamp line of those blocks is not repeated.
