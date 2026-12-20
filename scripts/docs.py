"""Mirror the training plan into docs/, as plain markdown.

docs/ is a mirror, never the source: the plan lives in the File that
data/curriculum.json names in "source", and this script only writes what that
data says. Run it with the other generators, from the repo root:

    python3 scripts/docs.py
"""

import json
import os

import common

ROOT = common.ROOT
DOCS = os.path.join(ROOT, "docs")


def h(value):
    return common.hours(value)


def write(name, text):
    path = os.path.join(DOCS, name)
    os.makedirs(DOCS, exist_ok=True)
    if os.path.exists(path):
        with open(path, encoding="utf-8") as handle:
            if handle.read() == text:
                return False
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    return True


def readme(cur, prior):
    source = cur.get("source", "")
    total = common.total_hours(cur)
    code = sum(s["split"]["code"] for s in cur["stages"])
    lines = [
        "# docs",
        "",
        "The training plan, as markdown, inside the repo. Two generated files:",
        "",
        "- [`PLAN.md`](PLAN.md) — the plan in full: 11 stages, 63 blocks, 11 checkpoints and the questions to answer before each one.",
        "- [`PLAN.md#prior-credit`](PLAN.md#prior-credit) — the DataCamp courses finished before day 1 and the blocks they cover.",
        "",
        f"{cur['block_count']} blocks, {len(cur['stages'])} stages, {h(total)} hours, {h(code)} of them code.",
        "",
        "## Where these come from",
        "",
        f"The plan itself is a File: <{source}>.",
        "These pages are generated from `data/curriculum.json`, which is this repo's copy of that plan, by",
        "`scripts/docs.py`, and committed by the daily workflow. Nothing here is edited by hand, and nothing here",
        "is a second plan: if the two ever disagree, the File wins and this is the bug.",
        "",
        "The tracker is separate: [`ROADMAP.md`](../ROADMAP.md) is the same plan with the tick boxes and the",
        "progress, [`projects/`](../projects/) holds one project per block, and `daily/` holds the entries.",
        "",
    ]
    return "\n".join(lines)


def plan(cur, prior):
    source = cur.get("source", "")
    total = common.total_hours(cur)
    code = sum(s["split"]["code"] for s in cur["stages"])
    read = sum(s["split"]["read"] for s in cur["stages"])
    datacamp = sum(s["split"]["datacamp"] for s in cur["stages"])
    lines = [
        "# The training plan",
        "",
        f"Mirror of the plan File: <{source}>. Generated from `data/curriculum.json` by `scripts/docs.py`.",
        "Do not edit this page by hand.",
        "",
        f"**{cur['block_count']} blocks · {len(cur['stages'])} stages · {h(total)} hours.** "
        f"{h(read)} h of reading, {h(datacamp)} h of DataCamp and {h(code)} h of code, with "
        f"{len(cur['stages'])} checkpoints worth {h(sum(s['checkpoint_hours'] for s in cur['stages']))} h "
        "inside those stages.",
        "",
        "## How the plan works",
        "",
        "Every block is one line of reading, one DataCamp chapter, one thing to build, and one test for",
        "whether you got it. The block is not the unit of finishing: the stage checkpoint is. A stage is done",
        "when its blocks are ticked and its checkpoint is built and defended.",
        "",
        "Each block also has its own project in [`projects/`](../projects/), with a brief and acceptance",
        "criteria. The projects compound: the stage checkpoint gathers that stage's block projects into one",
        "piece that belongs in the portfolio.",
        "",
        "| Stage | Title | Hours | Days | Reading | DataCamp | Code | Blocks |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for stage in cur["stages"]:
        split = stage["split"]
        lines.append(
            f"| {stage['num']} | {stage['title']} | {h(stage['hours'])} | {stage['days']} | "
            f"{h(split['read'])} | {h(split['datacamp'])} | {h(split['code'])} | {len(stage['blocks'])} |"
        )
    lines.append("")

    for stage in cur["stages"]:
        split = stage["split"]
        lines += [
            f"## {stage['num']}. {stage['title']} — {h(stage['hours'])} h · {stage['days']} days",
            "",
            f"**{stage['objective']}**",
            "",
            f"read {h(split['read'])} h · DataCamp {h(split['datacamp'])} h · code {h(split['code'])} h · "
            f"checkpoint {h(stage['checkpoint_hours'])} h · {len(stage['blocks'])} blocks",
            "",
            "| Block | Title | Hours | What you build |",
            "|---|---|---|---|",
        ]
        for block in stage["blocks"]:
            lines.append(f"| {block['id']} | {block['title']} | {h(block['hours'])} | {block['apply']} |")
        lines.append("")

        for block in stage["blocks"]:
            lines += [
                f"### {block['id']} {block['title']} · {h(block['hours'])} h",
                "",
                f"- **Read or watch:** {block['read']}",
                f"- **DataCamp:** {block['datacamp']}",
                f"- **Build:** {block['apply']}",
                f"- **You got it when:** {block['check']}",
                f"- **Project:** [`{common.project_dir(stage, block)}`](../{common.project_dir(stage, block)}/)",
                "",
            ]

        checkpoint = stage["checkpoint"]
        lines += [
            f"### Checkpoint {stage['num']} — {checkpoint['title']} · {h(stage['checkpoint_hours'])} h",
            "",
            "Done when:",
            "",
        ]
        for item in checkpoint["done"]:
            lines.append(f"- {item}")
        lines += [
            "",
            f"**Self-check:** {checkpoint['self_check']}",
            "",
            f"**Carries forward:** {checkpoint['carries']}",
            "",
            f"**Project:** [`{common.project_dir(stage)}`](../{common.project_dir(stage)}/)",
            "",
            f"<details><summary>{len(stage['quiz'])} questions to answer before the checkpoint</summary>",
            "",
        ]
        for number, question in enumerate(stage["quiz"], 1):
            lines.append(f"{number}. {question}")
        lines += ["", "</details>", ""]

    lines += [
        "## Prior credit",
        "",
        prior_line(cur, prior),
        "",
    ]
    courses = [c for c in prior.get("courses", []) if c]
    credit = common.credit_map(cur, prior)
    if courses:
        lines += ["| Course, finished before day 1 | Covers the DataCamp line of |", "|---|---|"]
        for course in courses:
            covered = [bid for bid, hits in credit.items() if course in hits]
            lines.append(f"| {course} | {', '.join(covered) if covered else 'no block names it'} |")
        lines.append("")
    lines.append(
        "The blocks stay open: the reading and the code in each one are still the work. The plan's hours are "
        "unchanged; the credit only means the DataCamp line of those blocks is not repeated."
    )
    lines.append("")
    return "\n".join(lines)


def prior_line(cur, prior):
    courses = [c for c in prior.get("courses", []) if c]
    credit = common.credit_map(cur, prior)
    if not courses:
        return "No course was finished before day 1."
    hours = sum(
        block["hours"] * (stage["split"]["datacamp"] / stage["hours"])
        for stage, block in common.blocks(cur)
        if block["id"] in credit and stage["hours"]
    )
    return (
        f"{len(courses)} DataCamp courses were finished before day 1. They cover the DataCamp line of "
        f"{len(credit)} blocks, {h(hours)} h in all."
    )


def main():
    cur = common.load_curriculum()
    prior = common.load_prior()
    changed = [
        name
        for name, text in (
            ("README.md", readme(cur, prior)),
            ("PLAN.md", plan(cur, prior)),
        )
        if write(name, text)
    ]
    print(f"docs/: {len(changed)} written" + (f" ({', '.join(changed)})" if changed else ""))


if __name__ == "__main__":
    main()
