# Stage 12 piece: A command line tool that reads a CSV

**Stage 12 · Python from the ground up** · 10.5 h · gathers the 6 block projects below into one portfolio piece

## The dataset

**Data Science Job Salaries** · one CSV, 607 rows · CC0

Download: https://www.kaggle.com/datasets/ruchi798/data-science-job-salaries

Salaries in mixed currencies, experience levels as text, remote ratios: a good file for a command line tool that has to parse arguments and survive bad values.

## What has to exist

- python tool.py data.csv works on a file you did not create
- Three tests pass, and one of them covers a bad file
- README says what it does, how to run it, and what it does not handle

## Check it yourself

Run it on a file with a missing column and a duplicated row. If it dies with a traceback, it is not done.

## What it carries into the next stage

Stage 2 loads the same CSV into a database, and the parsing habits carry into every stage after this.

## The block projects it gathers

- [12.1 Functions and conditionals](../12.1-functions-conditionals)
- [12.2 Loops and exceptions](../12.2-loops-exceptions)
- [12.3 Libraries, and the first test](../12.3-libraries-first-test)
- [12.4 Files and regular expressions](../12.4-files-regular-expressions)
- [12.5 Classes, and code that stays readable](../12.5-classes-code-stays)
- [12.6 The reps that make it stick](../12.6-reps-make-stick)

## Writing it up

This folder's README is the write-up: the question, the data, what you did, what it got wrong, and how to run it. The block projects stay as they are underneath it; this piece is the one you show someone.
