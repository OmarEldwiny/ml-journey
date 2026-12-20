"""Write today's entry in daily/.

Idempotent: an entry that already exists is left alone unless --force is passed.
The entry always carries the real assignment for the block he is on: what to read,
what to do on DataCamp, what to code, how he knows he got it, and what to add to
the repo.
"""

import argparse
import datetime
import os
import sys

import common

EDIT_URL = "https://github.com/OmarEldwiny/ml-journey/edit/main/daily"

STOPWORDS = {"a", "an", "and", "the", "of", "with", "to", "in", "for", "on", "your", "that", "it", "is"}


def short_slug(title, words=3):
    parts = [p for p in common.slug(title).split("-") if p and p not in STOPWORDS]
    return "-".join(parts[:words])


def code_extension(stage):
    return ".py" if stage["num"] <= 2 else ".ipynb"


def block_split(stage, block):
    share = block["hours"] / stage["hours"] if stage["hours"] else 0
    return {key: round(value * share, 1) for key, value in stage["split"].items()}


def day_number(start, day):
    return (day - start).days + 1


def render_block(st, day):
    stage = st["current"]["stage"]
    block = st["current"]["block"]
    split = block_split(stage, block)
    credit_note = " already done" if block["id"] in st["credit"] else ""
    prior_days = [d for d in st["days_by_block"].get(block["id"], []) if d != day]
    day_of_block = len(prior_days) + 1
    folder = f"{stage['folder']}/{block['id']}-{short_slug(block['title'])}"
    code_file = f"{block['id']}-{short_slug(block['title'])}" + code_extension(stage)
    start = datetime.date.fromisoformat(st["curriculum"].get("start_date", "2026-12-20"))

    lines = []
    lines.append(f"<!-- entry: block {block['id']} -->")
    lines.append(f"# {common.pretty_date(day)} · day {day_number(start, day)} on the path")
    lines.append("")
    lines.append(f"**Stage {stage['num']} · {stage['title']}** — block {block['id']} of {len(stage['blocks'])}: **{block['title']}**")
    lines.append("")
    lines.append(
        f"`{common.bar(st['percent'] / 100)}` **{st['percent']:.1f}%** · "
        f"{common.hours(st['hours_done'])} of {common.hours(st['hours_total'])} hours · "
        f"this block is {common.hours(block['hours'])} h (read {common.hours(split['read'])} h · "
        f"DataCamp {common.hours(split['datacamp'])} h{credit_note} · code {common.hours(split['code'])} h) · "
        f"day {day_of_block} on this block"
    )
    lines.append("")
    lines.append("## Read or watch")
    lines.append("")
    lines.append(block["read"])
    lines.append("")
    lines.append("## DataCamp")
    lines.append("")
    lines.append(block["datacamp"])
    if block["id"] in st["credit"]:
        lines.append("")
        lines.append(f"**Already done before day 1** — you finished {', '.join(st['credit'][block['id']])}. "
                     "Skim it if you want the refresher; the code below is the part that counts.")
    lines.append("")
    lines.append("## Code — this is the part that counts")
    lines.append("")
    lines.append(block["apply"])
    lines.append("")
    lines.append("## You got it when")
    lines.append("")
    lines.append(block["check"])
    lines.append("")
    lines.append("## Add to the repo today")
    lines.append("")
    lines.append(f"- `{folder}/` — the folder for this block, if it isn't there yet.")
    lines.append("- `notes.md` in it: three lines. What the chapter assumed you already knew, what broke, what you'd tell yourself tomorrow.")
    lines.append(f"- `{code_file}` — the code above, run once on a real file. Paste the output under `## Output` in the notes.")
    lines.append("- commit message to copy:")
    lines.append("")
    lines.append("  ```")
    lines.append(f"  stage {stage['num']}: {block['id']} {block['title'].lower()}")
    lines.append("  ```")
    lines.append("")
    lines.append("## Did you do it?")
    lines.append("")
    lines.append(f"- [ ] I finished block {block['id']}")
    lines.append("")
    lines.append(f"*To tick it: [edit this file]({EDIT_URL}/{day.isoformat()}.md), change `[ ]` to `[x]`, commit.*")
    lines.append("")
    if day_of_block > 1:
        lines.append(
            f"*Day {day_of_block} on this block: if the reading is long, split it and keep the code task the same until it runs. "
            "The block is done when the line under \"You got it when\" is true, not when the chapter ends.*"
        )
        lines.append("")
    return lines


def render_checkpoint(st, day):
    stage = st["current"]["stage"]
    checkpoint = stage["checkpoint"]
    start = datetime.date.fromisoformat(st["curriculum"].get("start_date", "2026-12-20"))
    project = common.slug(checkpoint["title"])

    lines = []
    lines.append(f"<!-- entry: checkpoint {stage['num']} -->")
    lines.append(f"# {common.pretty_date(day)} · day {day_number(start, day)} on the path")
    lines.append("")
    lines.append(f"**Stage {stage['num']} · {stage['title']}** — every block is ticked. The only thing left in this stage is the checkpoint.")
    lines.append("")
    lines.append(
        f"`{common.bar(st['percent'] / 100)}` **{st['percent']:.1f}%** · "
        f"{common.hours(st['hours_done'])} of {common.hours(st['hours_total'])} hours · "
        f"the checkpoint is worth {common.hours(stage['checkpoint_hours'])} h"
    )
    lines.append("")
    lines.append(f"## Build: {checkpoint['title']}")
    lines.append("")
    lines.append("What has to exist:")
    lines.append("")
    for item in checkpoint["done"]:
        lines.append(f"- {item}")
    lines.append("")
    lines.append("## Check it yourself")
    lines.append("")
    lines.append(checkpoint["self_check"])
    lines.append("")
    lines.append("## What it carries into the next stage")
    lines.append("")
    lines.append(checkpoint["carries"])
    lines.append("")
    lines.append("## Add to the repo today")
    lines.append("")
    lines.append(f"- `projects/{project}/` — the project gets its own folder and its own README: the question, the data, what you did, what it got wrong, how to run it.")
    lines.append("- move the working notebook out of the stage folder and into it, cleaned up enough that it runs top to bottom.")
    lines.append("- commit message to copy:")
    lines.append("")
    lines.append("  ```")
    lines.append(f"  stage {stage['num']}: checkpoint - {checkpoint['title'].lower()}")
    lines.append("  ```")
    lines.append("")
    lines.append("## Did you do it?")
    lines.append("")
    lines.append(f"- [ ] I finished the stage {stage['num']} checkpoint")
    lines.append("")
    lines.append(f"*To tick it: [edit this file]({EDIT_URL}/{day.isoformat()}.md), change `[ ]` to `[x]`, commit.*")
    lines.append("")
    return lines


def render_complete(st, day):
    start = datetime.date.fromisoformat(st["curriculum"].get("start_date", "2026-12-20"))
    lines = []
    lines.append("<!-- entry: complete -->")
    lines.append(f"# {common.pretty_date(day)} · day {day_number(start, day)} on the path")
    lines.append("")
    lines.append(f"**All 63 blocks and 11 checkpoints are ticked.** {common.hours(st['hours_total'])} hours, done.")
    lines.append("")
    lines.append("## What is left to do")
    lines.append("")
    lines.append("- `projects/` should read as a portfolio: three or four pieces, each one explainable in five minutes without the notebook open.")
    lines.append("- the stage 10 checkpoints are the CV, the write-ups and the interview answers. If they are thin, that is the work now.")
    lines.append("- keep the daily entry habit: one line a day on what you are still learning is the cheapest thing you own.")
    lines.append("")
    return lines


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--date", help="YYYY-MM-DD, defaults to today in Cairo")
    parser.add_argument("--force", action="store_true", help="rewrite the entry if it already exists")
    args = parser.parse_args()

    st = common.state()
    day = datetime.date.fromisoformat(args.date) if args.date else common.today()
    path = os.path.join(common.DAILY, day.isoformat() + ".md")

    if os.path.exists(path) and not args.force:
        print(f"{path} exists, left alone")
        return 0

    current = st["current"]
    if current is None:
        body = render_complete(st, day)
    elif current["block"] is not None:
        body = render_block(st, day)
    else:
        body = render_checkpoint(st, day)

    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    body.append("---")
    body.append("")
    body.append(f"*Written by the daily workflow on {stamp}. Ticking the box above is your own commit, and the only thing the dashboard counts.*")
    body.append("")

    os.makedirs(common.DAILY, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write("\n".join(body))
    print(f"wrote {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
