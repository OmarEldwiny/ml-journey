"""Write one project brief per block, and one per stage checkpoint.

Every block in the path is a project, not an exercise: a folder in projects/ with
a brief that says what to build and how it is judged, and the file the code goes
into. The stage checkpoint is the piece that gathers its stage's block projects.

Idempotent by design: a README or code file that already exists is never
overwritten, so his own writing survives every run.
"""

import json
import os
import sys

import common

PY_HEADER = '''"""{bid} {title}

What to build
    {apply}

Done when
    {check}

Run it from this folder, on a file you did not write.
"""

def main():
    raise SystemExit("start here: build it, run it on a real file, then tick {bid} in that day's entry")

if __name__ == "__main__":
    main()
'''


def notebook(bid, title, apply_task, check):
    text = [f"# {bid} {title}\n", "\n", f"**What to build:** {apply_task}\n", "\n", f"**Done when:** {check}\n"]
    cells = [
        {"cell_type": "markdown", "metadata": {}, "source": text},
        {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": []},
    ]
    doc = {
        "cells": cells,
        "metadata": {
            "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
            "language_info": {"name": "python"},
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }
    return json.dumps(doc, indent=1, ensure_ascii=False) + "\n"


def dataset_lines(stage):
    d = stage.get("dataset")
    if not d:
        return []
    return [
        "## The dataset",
        "",
        f"**{d['name']}** · {d['size']} · {d['licence']}",
        "",
        f"Download: {d['href']}",
        "",
        d["why"],
        "",
    ]


def block_brief(stage, block, st):
    path = common.project_dir(stage, block)
    code = common.code_file(stage, block)
    lines = []
    lines.append(f"# {block['id']} {block['title']}")
    lines.append("")
    lines.append(f"**Stage {stage['num']} · {stage['title']}** · {common.hours(block['hours'])} h · "
                 f"block {block['id']} of {len(stage['blocks'])} · "
                 f"[in the roadmap](../../../ROADMAP.md)")
    lines.append("")
    lines.append("## What to build")
    lines.append("")
    lines.append(block["apply"])
    lines.append("")
    lines.extend(dataset_lines(stage))
    lines.append("## Acceptance criteria")
    lines.append("")
    lines.append(f"- {block['check']}")
    lines.append("- It runs from a clean start: nothing left over from an earlier run, no manual step in the middle.")
    lines.append("- This folder's README says what it does and how to run it, in enough detail that someone else can.")
    lines.append("")
    lines.append("## Inputs")
    lines.append("")
    lines.append(f"- **Read or watch:** {block['read']}")
    credit = st["credit"].get(block["id"])
    if credit:
        lines.append(f"- **DataCamp:** {block['datacamp']} — already done before day 1 ({', '.join(credit)})")
    else:
        lines.append(f"- **DataCamp:** {block['datacamp']}")
    lines.append("")
    lines.append("## The code")
    lines.append("")
    lines.append(f"`{code}` sits next to this file. Keep the data small enough to commit, or download it from a URL in the first cell.")
    lines.append("")
    lines.append("## Ticking it")
    lines.append("")
    lines.append(f"When the acceptance criteria are true, tick block {block['id']} in that day's entry in `daily/`. "
                 "The dashboard counts ticks, not files.")
    lines.append("")
    return os.path.join(path, "README.md"), "\n".join(lines)


def checkpoint_brief(stage, st):
    path = common.project_dir(stage, None)
    checkpoint = stage["checkpoint"]
    lines = []
    lines.append(f"# Stage {stage['num']} piece: {checkpoint['title']}")
    lines.append("")
    lines.append(f"**Stage {stage['num']} · {stage['title']}** · {common.hours(stage['checkpoint_hours'])} h · "
                 f"gathers the {len(stage['blocks'])} block projects below into one portfolio piece")
    lines.append("")
    lines.extend(dataset_lines(stage))
    lines.append("## What has to exist")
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
    lines.append("## The block projects it gathers")
    lines.append("")
    for block in stage["blocks"]:
        lines.append(f"- [{block['id']} {block['title']}](../{os.path.basename(common.project_dir(stage, block))})")
    lines.append("")
    lines.append("## Writing it up")
    lines.append("")
    lines.append("This folder's README is the write-up: the question, the data, what you did, what it got wrong, and how to run it. "
                 "The block projects stay as they are underneath it; this piece is the one you show someone.")
    lines.append("")
    return os.path.join(path, "README.md"), "\n".join(lines)


def write(path, text):
    if os.path.exists(path):
        return False
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    return True


def main():
    force = "--force" in sys.argv
    st = common.state()
    cur = st["curriculum"]
    written = 0
    kept = 0
    for stage in cur["stages"]:
        for block in stage["blocks"]:
            readme, text = block_brief(stage, block, st)
            code_path = os.path.join(common.project_dir(stage, block), common.code_file(stage, block))
            if force:
                for p in (readme, code_path):
                    if os.path.exists(p):
                        os.remove(p)
            if write(readme, text):
                written += 1
            else:
                kept += 1
            if stage["num"] <= 2:
                starter = PY_HEADER.format(bid=block["id"], title=block["title"], apply=block["apply"], check=block["check"])
            else:
                starter = notebook(block["id"], block["title"], block["apply"], block["check"])
            if write(code_path, starter):
                written += 1
        readme, text = checkpoint_brief(stage, st)
        if force and os.path.exists(readme):
            os.remove(readme)
        if write(readme, text):
            written += 1
        else:
            kept += 1
    print(f"projects: {written} files written, {kept} left alone")
    return 0


if __name__ == "__main__":
    sys.exit(main())
