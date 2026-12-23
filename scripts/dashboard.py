"""Regenerate the README dashboard, ROADMAP.md and daily/INDEX.md.

Every number comes from data/curriculum.json and the tick boxes in daily/.
Run it after writing an entry, or any time the ticks change.
"""

import datetime
import os
import re
import sys

import common

README = os.path.join(common.ROOT, "README.md")
ROADMAP = os.path.join(common.ROOT, "ROADMAP.md")
INDEX = os.path.join(common.DAILY, "INDEX.md")
PROJECTS_INDEX = os.path.join(common.ROOT, "projects", "README.md")
START_MARK = "<!-- dashboard:start -->"
END_MARK = "<!-- dashboard:end -->"


def credit_bar(credited, ticked, width=24, full="█", credit="▓", empty="░"):
    ticked_cells = min(int(round(ticked * width)), width)
    credit_cells = min(int(round(credited * width)) - ticked_cells, width - ticked_cells)
    credit_cells = max(credit_cells, 0)
    return full * ticked_cells + credit * credit_cells + empty * (width - ticked_cells - credit_cells)


def dashboard(st):
    cur = st["curriculum"]
    out = []
    out.append(START_MARK)
    out.append("")
    out.append(f"`{common.bar(st['percent'] / 100)}` **{st['percent']:.1f}%** — "
               f"{common.hours(st['hours_done'])} of {common.hours(st['hours_total'])} hours")
    if st["hours_credited"]:
        courses = st["prior"].get("courses", [])
        out.append("")
        out.append(
            f"`{credit_bar(st['percent_credited'] / 100, st['percent'] / 100)}` "
            f"**{st['percent_credited']:.1f}%** — {common.hours(st['hours_done'] + st['hours_credited'])} of "
            f"{common.hours(st['hours_total'])} hours counting the {len(courses)} DataCamp courses finished before day 1"
        )
    out.append("")
    out.append("| | |")
    out.append("|---|---|")
    out.append(f"| **Blocks** | {st['blocks_done']} of {st['blocks_total']} ticked |")
    today_entry = next((e for e in st["entries"] if e["date"] == common.today()), None)
    if today_entry and today_entry.get("assigned"):
        handed = today_entry["assigned"]
        ticked = today_entry["blocks"]
        out.append(f"| **Today** | {len(ticked)} of {len(handed)} blocks ticked · "
                   f"{', '.join(handed)} · [the entry](daily/{common.today().isoformat()}.md) |")
    out.append(f"| **Stages** | {st['stages_done']} of {len(st['curriculum']['stages'])} finished |")
    out.append(f"| **Gates** | {len(st['curriculum']['stages'])} stage gates · [what each one asks](CHECKPOINTS.md) |")
    out.append(f"| **Projects** | {st['blocks_done']} of {st['blocks_total']} built · {len(st['curriculum']['stages'])} stage pieces · [all of them](projects/) |")
    if st["hours_credited"]:
        courses = st["prior"].get("courses", [])
        out.append(f"| **Prior credit** | {common.hours(st['hours_credited'])} h of DataCamp already done — "
                   f"{len(courses)} courses, the DataCamp line of {len(st['credit'])} blocks |")
    out.append(f"| **Hours left** | {common.hours(st['hours_left'])} — about {int(round(st['hours_left'] / 3.5))} days at 3-4 hours a day |")
    out.append(f"| **With the gates** | {common.hours(st['hours_total'] + 42)} h in total — about {int(round((st['hours_left'] + 42) / 3.5))} days at 3.5 hours a day |")
    current = st["current"]
    if current is None:
        out.append("| **Now** | the path is finished |")
        out.append("| **Next** | keep the daily habit, and keep `projects/` honest |")
    elif current["block"] is not None:
        stage = current["stage"]
        row = next(r for r in st["stages"] if r["stage"]["num"] == stage["num"])
        out.append(f"| **Now** | **{stage['num']}. {stage['title']}** — {row['blocks_done']} of {row['blocks_total']} blocks |")
        out.append(f"| **Next** | **{current['block']['id']} {current['block']['title']}** — {common.hours(current['block']['hours'])} h |")
    else:
        stage = current["stage"]
        out.append(f"| **Now** | **{stage['num']}. {stage['title']}** — all blocks ticked, checkpoint open |")
        out.append(f"| **Next** | **the {stage['title']} checkpoint**: {stage['checkpoint']['title']} |")
    entries_word = "entry" if st["days_written"] == 1 else "entries"
    out.append(f"| **Days** | {st['days_written']} {entries_word} written · {st['days_ticked']} with a tick · streak {st['streak']} |")
    out.append("")
    out.append("| # | Stage | Blocks | Hours | Progress |")
    out.append("|---|---|---|---|---|")
    for row in st["stages"]:
        stage = row["stage"]
        fraction = row["hours_done"] / stage["hours"] if stage["hours"] else 0
        mark = " ✅" if row["complete"] else ""
        out.append(
            f"| {stage['num']} | [{stage['title']}]({stage['folder']}){mark} | "
            f"{row['blocks_done']} of {row['blocks_total']} | "
            f"{common.hours(row['hours_done'])} of {common.hours(stage['hours'])} | "
            f"`{common.bar(fraction, 10)}` {fraction * 100:.0f}% |"
        )
    out.append("")
    out.append("Last seven days: " + last_week(st))
    out.append("")
    out.append(END_MARK)
    return "\n".join(out)


def last_week(st):
    ticked = {e["date"] for e in st["entries"] if e["blocks"] or e["checkpoints"]}
    written = {e["date"] for e in st["entries"]}
    day = common.today()
    cells = []
    for offset in range(6, -1, -1):
        d = day - datetime.timedelta(days=offset)
        if d in ticked:
            cells.append(f"**{d.strftime('%b %-d')}** ✅")
        elif d in written:
            cells.append(f"{d.strftime('%b %-d')} ·")
        else:
            cells.append(f"{d.strftime('%b %-d')} –")
    return " · ".join(cells)


def write_readme(st):
    with open(README, encoding="utf-8") as handle:
        text = handle.read()
    if START_MARK not in text or END_MARK not in text:
        raise SystemExit("README.md is missing the dashboard markers")
    head = text.split(START_MARK)[0]
    tail = text.split(END_MARK, 1)[1]
    new = head + dashboard(st) + tail
    with open(README, "w", encoding="utf-8") as handle:
        handle.write(new)


def write_roadmap(st):
    cur = st["curriculum"]
    done = st["done_blocks"]
    out = []
    out.append("# The path, block by block")
    out.append("Every stage ends at a gate: [the gates](CHECKPOINTS.md).")
    out.append("")
    out.append(f"{cur['block_count']} blocks, {len(cur['stages'])} stages, {common.hours(cur['total_hours'])} hours. "
               "Each block is one line of reading, one DataCamp chapter, one thing to code, and one test for whether you got it. "
               "The stage checkpoint is the only thing that counts as finished.")
    out.append("")
    out.append(f"`{common.bar(st['percent'] / 100)}` **{st['percent']:.1f}%** — "
               f"{common.hours(st['hours_done'])} of {common.hours(st['hours_total'])} hours · "
               f"{st['blocks_done']} of {st['blocks_total']} blocks")
    out.append("")
    out.append(f"Source: [the training plan]({cur['source']}). This file is generated by `scripts/dashboard.py`; "
               "tick boxes live in `daily/`, not here.")
    out.append("")
    courses = st["prior"].get("courses", [])
    if st["hours_credited"]:
        out.append("## Prior credit")
        out.append("")
        out.append(f"{len(courses)} DataCamp courses were finished before day 1. They cover the DataCamp line of "
                   f"{len(st['credit'])} blocks, {common.hours(st['hours_credited'])} h in all. The blocks stay open: "
                   "the reading and the code in each one are still the work, and the hours in the plan are unchanged.")
        out.append("")
        out.append("| Course, already done | Covers the DataCamp line of |")
        out.append("|---|---|")
        for course in courses:
            covered = [bid for bid, hits in st["credit"].items() if course in hits]
            out.append(f"| {course} | {', '.join(covered) if covered else 'no block names it'} |")
        out.append("")
    for row in st["stages"]:
        stage = row["stage"]
        split = stage["split"]
        out.append(f"## {stage['num']}. {stage['title']} — {common.hours(stage['hours'])} h")
        out.append("")
        out.append(f"read {split['read']} h · DataCamp {split['datacamp']} h · code {split['code']} h · "
                   f"checkpoint {common.hours(stage['checkpoint_hours'])} h · "
                   f"{row['blocks_done']} of {row['blocks_total']} blocks ticked")
        out.append("")
        out.append(f"**{stage['objective']}**")
        out.append("")
        for block in stage["blocks"]:
            mark = "☑" if block["id"] in done else "☐"
            out.append(f"### {mark} {block['id']} {block['title']} · {common.hours(block['hours'])} h")
            out.append("")
            out.append(f"- **Read or watch:** {block['read']}")
            if block["id"] in st["credit"]:
                out.append(f"- **DataCamp:** {block['datacamp']} · **already done before day 1** ({', '.join(st['credit'][block['id']])})")
            else:
                out.append(f"- **DataCamp:** {block['datacamp']}")
            out.append(f"- **Apply:** {block['apply']}")
            out.append(f"- **You got it when:** {block['check']}")
            project = common.project_dir(stage, block)
            out.append(f"- **Project:** [`{project}`]({project}/)")
            out.append("")
        checkpoint = stage["checkpoint"]
        ck_mark = "☑" if row["checkpoint_done"] else "☐"
        out.append(f"### {ck_mark} Checkpoint · {checkpoint['title']} · {common.hours(stage['checkpoint_hours'])} h")
        out.append("")
        for item in checkpoint["done"]:
            out.append(f"- {item}")
        out.append("")
        out.append(f"*Check it yourself:* {checkpoint['self_check']}")
        out.append("")
        out.append(f"*Carries into the next stage:* {checkpoint['carries']}")
        out.append("")
        if stage["quiz"]:
            out.append(f"<details><summary>{len(stage['quiz'])} questions to answer before the checkpoint</summary>")
            out.append("")
            for i, question in enumerate(stage["quiz"], 1):
                out.append(f"{i}. {question}")
            out.append("")
            out.append("</details>")
            out.append("")
    with open(ROADMAP, "w", encoding="utf-8") as handle:
        handle.write("\n".join(out))


def write_index(st):
    out = []
    out.append("# Daily entries")
    out.append("")
    out.append("One file per day. The boxes at the bottom of each entry are the only input to every number in the README.")
    out.append("")
    out.append("| Date | Blocks | Done |")
    out.append("|---|---|---|")
    for entry in reversed(st["entries"]):
        kind = entry["kind"]
        assigned = entry.get("assigned", [])
        if assigned:
            titles = []
            for block_id in assigned:
                block = next((b for _, b in common.blocks(st["curriculum"]) if b["id"] == block_id), None)
                titles.append(f"{block_id} {block['title']}" if block else block_id)
            label = " · ".join(titles)
        elif kind.startswith("checkpoint "):
            label = f"checkpoint, stage {kind.split(' ', 1)[1]}"
        else:
            label = kind or "entry"
        if entry["checkpoints"]:
            done = "✅"
        elif assigned:
            done = f"{len(entry['blocks'])} of {len(assigned)}" + (" ✅" if len(entry["blocks"]) == len(assigned) else "")
        else:
            done = ""
        out.append(f"| [{entry['date'].isoformat()}]({entry['date'].isoformat()}.md) | {label} | {done} |")
    out.append("")
    with open(INDEX, "w", encoding="utf-8") as handle:
        handle.write("\n".join(out))


def write_projects(st):
    out = []
    out.append("# Projects")
    out.append("")
    out.append(f"Every block in the path is a project, not an exercise: {st['blocks_total']} block projects, gathered into "
               f"{len(st['curriculum']['stages'])} stage pieces. Each folder holds the brief (`README.md`) — what to build, how it is judged, what to read "
               "first — and the file the code goes into.")
    out.append("")
    out.append(f"`{common.bar(st['percent'] / 100)}` **{st['blocks_done']} of {st['blocks_total']} built** · "
               f"{st['stages_done']} of {len(st['curriculum']['stages'])} stage pieces done")
    out.append("")
    out.append("A project is built when its block is ticked in `daily/`. The briefs are generated by `scripts/projects.py` "
               "and never overwritten, so anything written in them stays.")
    out.append("")
    for row in st["stages"]:
        stage = row["stage"]
        out.append(f"## {stage['num']}. {stage['title']} — {row['blocks_done']} of {row['blocks_total']} built")
        out.append("")
        for block in stage["blocks"]:
            mark = "☑" if block["id"] in st["done_blocks"] else "☐"
            project = common.project_dir(stage, block)
            rel = os.path.relpath(project, os.path.join(common.ROOT, "projects"))
            out.append(f"- {mark} [{block['id']} {block['title']}]({rel}/) · {common.hours(block['hours'])} h")
        checkpoint = common.project_dir(stage, None)
        rel = os.path.relpath(checkpoint, os.path.join(common.ROOT, "projects"))
        mark = "☑" if row["checkpoint_done"] else "☐"
        out.append(f"- {mark} [the stage piece: {stage['checkpoint']['title']}]({rel}/) · "
                   f"{common.hours(stage['checkpoint_hours'])} h")
        out.append("")
    with open(PROJECTS_INDEX, "w", encoding="utf-8") as handle:
        handle.write("\n".join(out))


def main():
    st = common.state()
    write_readme(st)
    write_roadmap(st)
    write_index(st)
    write_projects(st)
    print(f"dashboard {st['percent']:.1f}% · {st['blocks_done']}/{st['blocks_total']} blocks · "
          f"{st['hours_done']:.1f}/{st['hours_total']:.1f} h · streak {st['streak']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
