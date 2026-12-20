"""Write today's entry in daily/.

Idempotent: an entry that already exists is left alone unless --force is passed.

A day can carry more than one block: the entry hands out as many unfinished
blocks as the day's budget in data/pace.json pays for (at least one, never
crossing a stage checkpoint), and each one gets its own section and its own
tick box. A block that is ticked in any entry is never handed out again.

The entry always carries the real assignment: what to read, what to do on
DataCamp, what to code, how he knows he got it, and what to add to the repo.
"""

import argparse
import datetime
import os
import sys

import common

EDIT_URL = "https://github.com/OmarEldwiny/ml-journey/edit/main/daily"

short_slug = common.short_slug
code_extension = common.code_extension


def block_split(stage, block):
    share = block["hours"] / stage["hours"] if stage["hours"] else 0
    return {key: round(value * share, 1) for key, value in stage["split"].items()}


def day_number(start, day):
    return (day - start).days + 1


def blocks_for_today(st, count=None, hours=None):
    """The blocks today hands out: unfinished, in path order, from the current stage.

    count wins over hours; hours wins over the pace file; with neither, one block.
    The stage checkpoint is never crossed: it is its own day.
    """
    stage = st["current"]["stage"]
    remaining = [b for b in stage["blocks"] if b["id"] not in st["done_blocks"]]
    if not remaining:
        return stage, []

    if count:
        return stage, remaining[: max(int(count), 1)]

    budget = hours if hours is not None else st["pace"].get("hours_per_day")
    if not budget:
        return stage, remaining[:1]

    picked = []
    total = 0.0
    for block in remaining:
        if picked and total + block["hours"] > budget:
            break
        picked.append(block)
        total += block["hours"]
    return stage, picked


def render_blocks(st, day, stage, picked):
    start = datetime.date.fromisoformat(st["curriculum"].get("start_date", "2026-12-20"))
    splits = [block_split(stage, block) for block in picked]
    hours_today = sum(block["hours"] for block in picked)
    credited = [block["id"] for block in picked if block["id"] in st["credit"]]
    credit_note = f" · {len(credited)} of them already done" if credited else ""
    ids = " ".join(block["id"] for block in picked)
    names = ", ".join(f"**{block['id']} {block['title']}**" for block in picked)
    many = len(picked) > 1

    lines = []
    lines.append(f"<!-- entry: {'blocks ' + ids if many else 'block ' + ids} -->")
    lines.append(f"# {common.pretty_date(day)} · day {day_number(start, day)} on the path")
    lines.append("")
    if many:
        lines.append(f"**Stage {stage['num']} · {stage['title']}** — {len(picked)} blocks today: {names}")
    else:
        block = picked[0]
        lines.append(
            f"**Stage {stage['num']} · {stage['title']}** — block {block['id']} of "
            f"{len(stage['blocks'])}: **{block['title']}**"
        )
    lines.append("")
    lines.append(
        f"`{common.bar(st['percent'] / 100)}` **{st['percent']:.1f}%** · "
        f"{common.hours(st['hours_done'])} of {common.hours(st['hours_total'])} hours · "
        f"today is {common.hours(hours_today)} h "
        f"(read {common.hours(sum(s['read'] for s in splits))} h · "
        f"DataCamp {common.hours(sum(s['datacamp'] for s in splits))} h{credit_note} · "
        f"code {common.hours(sum(s['code'] for s in splits))} h)"
    )
    lines.append("")

    if many:
        lines.append("## Today, in order")
        lines.append("")
        lines.append("| # | Block | Hours | Project |")
        lines.append("|---|---|---|---|")
        for i, (block, split) in enumerate(zip(picked, splits), 1):
            folder = common.project_dir(stage, block)
            lines.append(
                f"| {i} | **{block['id']}** {block['title']} | {common.hours(block['hours'])} h "
                f"| [`{folder.split('/')[-1]}/`](../{folder}/) |"
            )
        lines.append("")
        lines.append(
            "*Tick each block when its own test passes. You do not have to finish all "
            f"{len(picked)} today: whatever is left is the first thing tomorrow's entry hands back.*"
        )
        lines.append("")

    for block, split in zip(picked, splits):
        folder = common.project_dir(stage, block)
        code_file = common.code_file(stage, block)
        prior_days = [d for d in st["days_by_block"].get(block["id"], []) if d != day]
        day_of_block = len(prior_days) + 1
        prefix = "##" if many else "#"
        if many:
            lines.append(f"## Block {block['id']} — {block['title']} · {common.hours(block['hours'])} h")
            lines.append("")
        lines.append(f"{prefix}# Read or watch")
        lines.append("")
        lines.append(block["read"])
        lines.append("")
        lines.append(f"{prefix}# DataCamp")
        lines.append("")
        lines.append(block["datacamp"])
        if block["id"] in st["credit"]:
            lines.append("")
            lines.append(f"**Already done before day 1** — you finished {', '.join(st['credit'][block['id']])}. "
                         "Skim it if you want the refresher; the code below is the part that counts.")
        lines.append("")
        lines.append(f"{prefix}# Code — this is the part that counts")
        lines.append("")
        lines.append(block["apply"])
        lines.append("")
        lines.append(f"{prefix}# You got it when")
        lines.append("")
        lines.append(block["check"])
        lines.append("")
        lines.append(f"{prefix}# Add to the repo")
        lines.append("")
        lines.append(f"- `{folder}/` — the project folder. Its `README.md` is the brief: what to build and how it is judged.")
        lines.append("- `notes.md` in it: three lines. What the chapter assumed you already knew, what broke, what you'd tell yourself tomorrow.")
        lines.append(f"- `{code_file}` — the code above, run once on a real file. Paste the output under `## Output` in the notes.")
        lines.append("- commit message to copy:")
        lines.append("")
        lines.append("  ```")
        lines.append(f"  stage {stage['num']}: {block['id']} {block['title'].lower()}")
        lines.append("  ```")
        lines.append("")
        if day_of_block > 1:
            lines.append(
                f"*Day {day_of_block} on this block: if the reading is long, split it and keep the code task "
                "the same until it runs. The block is done when the line under \"You got it when\" is true, "
                "not when the chapter ends.*"
            )
            lines.append("")

    lines.append("## Did you do it?")
    lines.append("")
    for block in picked:
        lines.append(f"- [ ] I finished block {block['id']}")
    lines.append("")
    lines.append(
        f"*To tick one: [edit this file]({EDIT_URL}/{day.isoformat()}.md), change `[ ]` to `[x]` on that "
        "block's line, commit. The dashboard counts every tick, and a ticked block is never handed out again.*"
    )
    lines.append("")
    return lines


def render_checkpoint(st, day):
    stage = st["current"]["stage"]
    checkpoint = stage["checkpoint"]
    start = datetime.date.fromisoformat(st["curriculum"].get("start_date", "2026-12-20"))
    project = common.project_dir(stage, None)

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
    lines.append(f"- `{project}/` — the stage piece. Its `README.md` already lists what has to exist, the self-check and the block projects it gathers; the write-up goes at the top.")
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
    parser.add_argument("--blocks", type=int, help="how many blocks today, whatever the pace file says")
    parser.add_argument("--hours", type=float, help="how many hours of work today, whatever the pace file says")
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
    elif current["block"] is None:
        body = render_checkpoint(st, day)
    else:
        stage, picked = blocks_for_today(st, args.blocks, args.hours)
        body = render_blocks(st, day, stage, picked) if picked else render_checkpoint(st, day)

    # a rewrite must not lose a tick: keep every box already ticked in this day's
    # entry, including the blocks the rewrite no longer hands out
    if os.path.exists(path):
        with open(path, encoding="utf-8") as handle:
            old_text = handle.read()
        ticked = [b for box, b in common.TICK_RE.findall(old_text) if box.lower() == "x"]
        listed = {b for _, b in common.TICK_RE.findall("\n".join(body))}
        extra = [b for b in ticked if b not in listed]
        for i, line in enumerate(body):
            if line.startswith("## Did you do it?"):
                for block_id in reversed(extra):
                    body.insert(i + 2, f"- [x] I finished block {block_id}")
                break

    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    body.append("---")
    body.append("")
    body.append(f"*Written by the daily workflow on {stamp}. Ticking the boxes above is your own commit, and the only thing the dashboard counts.*")
    body.append("")

    os.makedirs(common.DAILY, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write("\n".join(body))
    print(f"wrote {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
