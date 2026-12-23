# The gates

Every stage ends at a gate. A gate is not a tick box and not another block: it is one artifact you produce, one self-test you answer with the notes closed, and one review of your own repo. You pass a gate when the artifact runs on a file you did not write, the self-test is answered from memory, and the review turned up nothing you would be embarrassed to show.

The block ticks say you did the work. The gate says the work stayed.

**What it costs.** 14 gates at 3 hours each is 42 hours on top of the 771 block hours: **813 hours total**, about **232 days at 3.5 hours a day**. The gates are in the total; nothing is hidden in them.

**Where a gate sits.** At the end of each stage, after the last block, before the first block of the next stage. In the repo that is the `checkpoint/` folder inside each stage under `projects/`. Do not start the next stage with a gate still open.

| Stage | Gate | Artifact you hand over | Hours |
|---|---|---|---|
| 0 Setup and tools | 0 | `mean.py` + `tools-proof.md` | 3 |
| 1 Python | 1 | a package with tests, run from a clean clone | 3 |
| 2 Data preparation | 2 | a cleaning script that reruns to the same numbers | 3 |
| 3 SQL | 3 | five queries against a database you did not build | 3 |
| 4 Statistics | 4 | one question, tested and written up | 3 |
| 5 Linear algebra | 5 | PCA and a regression done by hand, then by library | 3 |
| 6 Pandas and exploration | 6 | an exploration notebook someone else can rerun | 3 |
| 7 Classical ML | 7 | a model beaten against a baseline, with the gap explained | 3 |
| 8 Evaluation and experiments | 8 | an experiment read-out with a decision in it | 3 |
| 9 Deep learning | 9 | a network trained from scratch that beats a dumb baseline | 3 |
| 10 Shipping and engineering | 10 | the model served behind an endpoint, with a test | 3 |
| 11 LLMs and applications | 11 | one retrieval app, measured, with its failures listed | 3 |
| 12 Python from the ground up | 12 | a tool you would actually use, installed from its own repo | 3 |
| 13 Portfolio and the job | 13 | three pieces, one story, and a mock interview answered | 3 |

## Gate 0 · Setup and tools

**Artifact.** `mean.py` in the stage folder, plus `tools-proof.md` holding `python --version`, the editor name and version, and the output of `mean.py` on a CSV you downloaded rather than wrote.

**Pass when.** Someone else's CSV goes in, a number comes out, and that number matches Excel to the same decimal. The script uses the `csv` module, not pandas, and takes the file path as an argument.

**Self-test.**
1. What does `python --version` print on your machine, and which interpreter runs when you type `python3`?
2. Why does `mean.py` take the path as an argument instead of hard-coding it?
3. Your CSV has a blank cell in the numeric column. What should happen, and what does your script do?

<details><summary>Answers</summary>

1. Whatever it prints, the point is that you know it and can say it without looking. If `python3` and `python` differ, that is the interpreter your editor must point at.
2. So the same file works on the next dataset without an edit. A hard-coded path is the first thing that breaks when someone else runs it.
3. Skip it and say how many rows you skipped, or fail loudly with the row number. Silently averaging a blank as zero is the wrong answer.

</details>

**Review.** Open the folder in a fresh editor window. If anything there needs a step you did by hand that is not written down, the gate is not passed.

## Gate 1 · Python

**Artifact.** The `grades` package from blocks 1.1-1.5, with its pytest suite, committed, plus `README.md` saying how to run it. Prove it by cloning your own repo into a new folder and running the tests there.

**Pass when.** `pytest -q` passes in the clean clone, one test fails when you deliberately break the parser, and `main()` is five lines or fewer.

**Self-test.**
1. What is the difference between a `list` and a `tuple`, and when did you last need the difference?
2. Your function raises instead of printing. Why does that make it testable?
3. What does a `try/except` around a file read hide if the except is bare?

<details><summary>Answers</summary>

1. A tuple cannot be changed after it is built, so it is safe to share and hashable. You needed it the moment a function returned two values that belong together.
2. Because a test can assert on the error instead of scraping printed text, and the caller decides what the user sees.
3. Everything, including the typo in your own code. Catch the specific exception you expect and let the rest crash.

</details>

**Review.** Read your own diff from the first commit to now. Anything you cannot explain line by line, delete or rewrite.

## Gate 2 · Data preparation

**Artifact.** One cleaning script that reads the raw file, writes a tidy one, and prints a short report: rows in, rows out, what was dropped and why. Rerun it twice and the output is identical.

**Pass when.** The same input gives byte-identical output on a second run, the report names every dropped row, and no step needs a manual fix in Excel.

**Self-test.**
1. Why does a cleaning script need to be rerunnable rather than a one-time notebook?
2. You drop rows with a missing target. What do you record so the number is defensible later?
3. What is the difference between a missing value and an invalid one?

<details><summary>Answers</summary>

1. Because the data will arrive again next month, and because someone will ask how you got that number.
2. The count and the rule: "dropped 3,412 rows with no outcome, 4.1% of the file."
3. Missing is absent; invalid is present and impossible, like an age of 200 or a date in 2099. They need different handling.

</details>

**Review.** Take the raw file and your script to a clean folder. If it does not run there without edits, fix that before moving on.

## Gate 3 · SQL

**Artifact.** Five queries saved in one `.sql` file, each answering a question you wrote above it, run against a database you did not build. Include the row count each returned.

**Pass when.** Every query runs as-is, the joins do not inflate the row count, and you can say what a window function does without looking it up.

**Self-test.**
1. `LEFT JOIN` against `JOIN`: what changes in the row count, and which did your query need?
2. What does `GROUP BY` do to rows that have no match on the other side?
3. When is a CTE better than a subquery?

<details><summary>Answers</summary>

1. A plain `JOIN` drops unmatched left rows; `LEFT JOIN` keeps them with nulls. If your total jumped after joining, you needed `LEFT` or a pre-aggregated subquery.
2. It collapses them into one row per group key, and nulls form their own group.
3. When you read it twice, or when the same block is reused. Otherwise a subquery is fine.

</details>

**Review.** Explain each query out loud in under a minute. If you cannot, you copied it.

## Gate 4 · Statistics

**Artifact.** One question about a real dataset, a test you chose with a reason, the result, and a paragraph saying what it does not prove. Put it in `stats-note.md` with the code beside it.

**Pass when.** The test matches the data type and the design, the p-value is reported with its interval or effect size, and the paragraph names at least one way you could be wrong.

**Self-test.**
1. What does a p-value of 0.03 mean, in one sentence, without the word "significant"?
2. Your sample is 40 rows and split in two. Which test, and why not the other one?
3. What is the difference between a confidence interval and a range of the data?

<details><summary>Answers</summary>

1. If there were really no effect, you would see a result this extreme about 3 times in 100.
2. A t-test or a Mann-Whitney depending on the shape; not a z-test, because the sample is small and the variance is estimated from it.
3. The interval is about where the estimate would land if you repeated the study; the range is where the observations sit.

</details>

**Review.** Hand the note to someone who was not there. If they ask what you actually measured, the note is not finished.

## Gate 5 · Linear algebra

**Artifact.** PCA on a real matrix done twice: once with numpy by hand (centre, covariance, eigenvectors), once with a library. Same explained variance, printed side by side. Plus a least-squares fit solved by the normal equations and by a library.

**Pass when.** Both routes agree to a small tolerance, and you can say what an eigenvector of a covariance matrix is in words.

**Self-test.**
1. What does the first principal component point at?
2. Why centre before the covariance step?
3. What goes wrong when two columns are almost the same line?

<details><summary>Answers</summary>

1. The direction in which the data varies most; the eigenvector with the largest eigenvalue.
2. Otherwise the first component points at the mean instead of the spread.
3. The matrix is close to singular, the inverse is unstable, and the coefficients swing wildly.

</details>

**Review.** Recompute one number by hand on paper and check it against the code.

## Gate 6 · Pandas and exploration

**Artifact.** An exploration notebook on a dataset you have not used before: shape, types, missingness, three questions answered with a chart each, and a closing list of what you would do next. It reruns top to bottom without an error.

**Pass when.** Restart-and-run-all works, every chart has a sentence saying what it shows, and at least one of your first guesses was wrong and is still in the notebook.

**Self-test.**
1. `loc` against `iloc`: when does the wrong one silently give you the wrong rows?
2. What does `groupby(...).agg()` do that `value_counts()` cannot?
3. Your chart has 4,000 points in a scatter. What do you do instead?

<details><summary>Answers</summary>

1. `iloc` takes positions, so after a filter the position and the label diverge and the code still runs.
2. It aggregates several columns with several functions at once and keeps the result aligned.
3. Bin it, hexbin it, or plot a sample with the sampling rule written down.

</details>

**Review.** Give the notebook to someone who has the data but not your head. If they cannot rerun it, the gate is closed.

## Gate 7 · Classical ML

**Artifact.** One dataset, three models, one baseline: a dumb baseline (majority class or the mean), a linear model, a tree ensemble, and one more of your choice. One table of scores on a held-out split, and a paragraph on why the winner wins.

**Pass when.** The baseline is in the table, the split was made before any tuning, the metric matches the cost of being wrong, and you can name the model you would ship and why.

**Self-test.**
1. Your accuracy is 0.94 and the majority class is 0.93. What have you learned?
2. Why must the test split be untouched until the end?
3. Your tree model is perfect on training data. What happened, and what do you change?

<details><summary>Answers</summary>

1. That accuracy is the wrong metric here, and the model may be doing nothing.
2. Because every look at it turns it into a validation set, and the final number stops being an estimate of the future.
3. It memorised the training rows. Limit depth or leaves, add regularisation, and judge on validation only.

</details>

**Review.** Delete your best model and rerun. If the pipeline still runs and gives the second-best score, the plumbing is honest.

## Gate 8 · Evaluation and experiments

**Artifact.** An A/B read-out on the Cookie Cats data or your own split: the metric, the sample size question, the result with an interval, and a one-line decision. Plus the same analysis done wrong on purpose (peeking, or the wrong denominator) with a note on how it misleads.

**Pass when.** The decision follows from the interval, not from the point estimate, and the deliberate mistake is described in a way that would catch someone else doing it.

**Self-test.**
1. Your test has 300 users per arm. What is the smallest effect it could detect, roughly, and why does that matter before launch?
2. What does peeking at the results daily do to your false-positive rate?
3. The metric went up and revenue went down. Which do you report?

<details><summary>Answers</summary>

1. Only a large effect; small samples cannot resolve small differences, so a null result is not proof of no effect.
2. It inflates it, sometimes several-fold, because you get many chances to stop at a lucky moment.
3. Both, with the trade-off stated. Choosing the flattering one after the fact is the mistake.

</details>

**Review.** Write the decision as a sentence someone could act on tomorrow. If it needs a caveat paragraph first, rewrite it.

## Gate 9 · Deep learning

**Artifact.** A network trained from scratch on Fashion-MNIST: the training curve, the confusion matrix, and a dumb baseline beside it. Then the same task with a pretrained backbone, and a note on the difference.

**Pass when.** The from-scratch model beats the baseline, you can say what each layer does, and the curve shows you noticed overfitting rather than avoided it by luck.

**Self-test.**
1. What does the learning rate do to the loss curve at 10x too high, and at 10x too low?
2. Why does a convolutional layer use fewer parameters than a dense one for the same image?
3. Your validation loss rises while training loss falls. Name two fixes.

<details><summary>Answers</summary>

1. Too high: it bounces or diverges. Too low: it crawls, and you mistake patience for a broken model.
2. Weights are shared across positions, so one small filter slides over the whole image.
3. Early stopping, dropout or weight decay, more data or augmentation, or a smaller model.

</details>

**Review.** Change the seed and retrain. If the story in your notes collapses, the story was about one run.

## Gate 10 · Shipping and engineering

**Artifact.** The Gate 7 model behind an endpoint: a `predict` route, a test that calls it with a fixed input and asserts the output, a `requirements` file that installs clean, and a `README` with the exact commands.

**Pass when.** A fresh clone installs and serves, the test passes, a bad input gets a clear 4xx instead of a stack trace, and the model file is loaded once, not per request.

**Self-test.**
1. Why does the endpoint validate input before it reaches the model?
2. What breaks first when the model is retrained and the endpoint is not?
3. What do you log per request so a wrong prediction can be explained later?

<details><summary>Answers</summary>

1. Because a traceback is not an answer, and a wrong-shaped array can return a confident wrong number.
2. The feature order or the encoder. Version the model and the preprocessing together.
3. The input, the model version, the output and the timestamp, with no personal data in it.

</details>

**Review.** Hand the README to someone with Python installed and no context. If they need to ask you a question, fix the README.

## Gate 11 · LLMs and applications

**Artifact.** One retrieval app over a document set you chose: ingest, chunk, embed, retrieve, answer with citations. A 20-question evaluation set you wrote, the score, and a list of the questions it fails and why.

**Pass when.** Answers cite the chunk they came from, the evaluation set was written before you tuned, and the failure list is longer than one line.

**Self-test.**
1. What does chunk size change about retrieval quality?
2. Why does a citation matter more than a confident tone?
3. Your app answers a question whose answer is not in the documents. What should it do?

<details><summary>Answers</summary>

1. Small chunks retrieve precisely but lose context; large chunks carry context but blur the match. You have to measure it.
2. Because a citation can be checked and a tone cannot; an uncheckable answer is a liability.
3. Say it does not know, and show what it did retrieve. Refusing is a correct answer.

</details>

**Review.** Ask it five questions you know the answers to, from documents you did not write. Count the misses honestly.

## Gate 12 · Python from the ground up

**Artifact.** A small tool you would use yourself: a package with `pyproject.toml`, tests, a CLI entry point, and an install from its own repo into a fresh environment.

**Pass when.** `pip install .` works from a clean clone, the CLI runs with `--help`, the tests pass, and the code has type hints where they earn their place.

**Self-test.**
1. What is the difference between a module and a package?
2. Why does a CLI need an exit code, and what should it be on bad input?
3. What does a virtual environment isolate, and what does it not?

<details><summary>Answers</summary>

1. A package is a directory of modules with an `__init__`; a module is one file.
2. So scripts and CI can tell success from failure without parsing text. Non-zero, usually 2, on bad input.
3. It isolates installed packages and the interpreter path; it does not isolate your data, your files or your environment variables.

</details>

**Review.** Uninstall it and install it again from the repo. If that surprises you, the packaging is not done.

## Gate 13 · Portfolio and the job

**Artifact.** Three pieces chosen from gates 3, 7, 9, 10 and 11, each with a README that says the question, the data, the method and the result in that order. One page that ties them into a story about the work you want. Plus a recorded answer to "walk me through a model that did not work".

**Pass when.** Each README opens with the question rather than the library, the three pieces do not repeat one skill, and the mock answer names a real failure and what you changed.

**Self-test.**
1. Which of your three pieces would you drop if you had to, and why that one?
2. What question does each piece answer, in one sentence each?
3. A reviewer asks why you did not use a bigger model. What is your answer?

<details><summary>Answers</summary>

1. The one whose result you cannot defend under questioning, or the one that repeats a skill you already show.
2. If you cannot say them in one sentence each, the READMEs are not finished.
3. Whatever is true: the baseline was strong, the data was small, the cost was not justified. Never "because it is bigger".

</details>

**Review.** Read the three READMEs as if you were hiring you. Then read them again a day later. Anything that reads as a tutorial gets rewritten as work.

## What a gate is not

- Not a tick in `daily/`. Ticking a block records that you did it; the gate records that it stayed.
- Not a new topic. Nothing in a gate teaches something the stage did not.
- Not a deadline. A gate takes what it takes; three hours is the estimate, not the rule.
- Not optional because the next stage looks more interesting. An open gate is how a stage quietly becomes half-learned.
