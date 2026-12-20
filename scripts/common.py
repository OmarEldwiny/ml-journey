"""Shared reading of the curriculum and of what has actually been ticked.

The only input is the tick boxes in daily/*.md. Everything else here is derived:
hours, percent, current stage, next block, streak.
"""

import datetime
import json
import os
import re
from zoneinfo import ZoneInfo

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CURRICULUM = os.path.join(ROOT, "data", "curriculum.json")
PRIOR = os.path.join(ROOT, "data", "prior-credit.json")
DAILY = os.path.join(ROOT, "daily")
PACE = os.path.join(ROOT, "data", "pace.json")
TZ = ZoneInfo("Africa/Cairo")

ENTRY_RE = re.compile(r"^<!-- entry: (block \d+\.\d+|blocks [\d. ]+|checkpoint \d+|complete) -->$", re.M)
TICK_RE = re.compile(r"^- \[([ xX])\] I finished block (\d+\.\d+)\s*$", re.M)
CK_RE = re.compile(r"^- \[([ xX])\] I finished the stage (\d+) checkpoint\s*$", re.M)


def load_curriculum(path=CURRICULUM):
    with open(path, encoding="utf-8") as handle:
        return json.load(handle)


def load_prior(path=PRIOR):
    """Courses finished before the path started, as recorded in data/prior-credit.json."""
    if not os.path.exists(path):
        return {"courses": [], "recorded": None, "source": None}
    with open(path, encoding="utf-8") as handle:
        return json.load(handle)


def load_pace(path=PACE):
    """How much work a day carries, in data/pace.json. No file means one block a day."""
    if not os.path.exists(path):
        return {"hours_per_day": None}
    with open(path, encoding="utf-8") as handle:
        return json.load(handle)


def credit_map(cur, prior):
    """block id -> the finished courses whose material that block's DataCamp line covers."""
    out = {}
    courses = [c.strip() for c in prior.get("courses", []) if c and c.strip()]
    for _, block in blocks(cur):
        hit = [c for c in courses if c.lower() in (block.get("datacamp") or "").lower()]
        if hit:
            out[block["id"]] = hit
    return out


def today():
    return datetime.datetime.now(TZ).date()


def blocks(cur):
    """Every block in path order, paired with its stage."""
    for stage in cur["stages"]:
        for block in stage["blocks"]:
            yield stage, block


def total_hours(cur):
    return sum(b["hours"] for _, b in blocks(cur)) + sum(s["checkpoint_hours"] for s in cur["stages"])


def read_entries():
    """Every daily entry, oldest first, with the ticks it carries."""
    out = []
    if not os.path.isdir(DAILY):
        return out
    for name in sorted(os.listdir(DAILY)):
        match = re.match(r"^(\d{4}-\d{2}-\d{2})\.md$", name)
        if not match:
            continue
        day = datetime.date.fromisoformat(match.group(1))
        with open(os.path.join(DAILY, name), encoding="utf-8") as handle:
            text = handle.read()
        kind = ENTRY_RE.search(text)
        boxes = TICK_RE.findall(text)
        out.append(
            {
                "date": day,
                "path": os.path.join(DAILY, name),
                "kind": kind.group(1) if kind else "",
                # every block the day handed out, ticked or not
                "assigned": [b for _, b in boxes],
                "blocks": [b for box, b in boxes if box.lower() == "x"],
                "checkpoints": [int(n) for box, n in CK_RE.findall(text) if box.lower() == "x"],
                "text": text,
            }
        )
    return out


def streak(days):
    """Consecutive days ending today (or yesterday, if today has no tick yet)."""
    if not days:
        return 0
    cursor = today()
    if cursor not in days:
        cursor -= datetime.timedelta(days=1)
    count = 0
    while cursor in days:
        count += 1
        cursor -= datetime.timedelta(days=1)
    return count


def state(cur=None, entries=None):
    cur = cur or load_curriculum()
    entries = read_entries() if entries is None else entries

    done_blocks = set()
    done_checkpoints = set()
    for entry in entries:
        done_blocks.update(entry["blocks"])
        done_checkpoints.update(entry["checkpoints"])

    ticked_days = {e["date"] for e in entries if e["blocks"] or e["checkpoints"]}

    stage_rows = []
    for stage in cur["stages"]:
        stage_blocks = stage["blocks"]
        stage_done = [b for b in stage_blocks if b["id"] in done_blocks]
        stage_hours_done = sum(b["hours"] for b in stage_done)
        checkpoint_done = stage["num"] in done_checkpoints
        if checkpoint_done:
            stage_hours_done += stage["checkpoint_hours"]
        stage_rows.append(
            {
                "stage": stage,
                "blocks_done": len(stage_done),
                "blocks_total": len(stage_blocks),
                "hours_done": stage_hours_done,
                "checkpoint_done": checkpoint_done,
                "complete": len(stage_done) == len(stage_blocks) and checkpoint_done,
            }
        )

    hours_done = sum(row["hours_done"] for row in stage_rows)
    total = total_hours(cur)

    prior = load_prior()
    credit = credit_map(cur, prior)
    hours_credited = sum(
        block["hours"] * (stage["split"]["datacamp"] / stage["hours"])
        for stage, block in blocks(cur)
        if block["id"] in credit and stage["hours"]
    )

    current = None
    for row in stage_rows:
        stage = row["stage"]
        remaining = [b for b in stage["blocks"] if b["id"] not in done_blocks]
        if remaining:
            current = {"stage": stage, "block": remaining[0], "checkpoint": None}
            break
        if not row["checkpoint_done"]:
            current = {"stage": stage, "block": None, "checkpoint": stage["checkpoint"]}
            break

    # which days have carried which block, so a re-run of today's own entry
    # does not count itself as a day spent on the block
    days_by_block = {}
    for entry in entries:
        for block_id in entry.get("assigned", []):
            days_by_block.setdefault(block_id, []).append(entry["date"])

    return {
        "curriculum": cur,
        "entries": entries,
        "done_blocks": done_blocks,
        "done_checkpoints": done_checkpoints,
        "stages": stage_rows,
        "hours_done": hours_done,
        "prior": prior,
        "credit": credit,
        "hours_credited": hours_credited,
        "percent_credited": ((hours_done + hours_credited) / total * 100.0) if total else 0.0,
        "hours_total": total,
        "hours_left": max(total - hours_done, 0.0),
        "percent": (hours_done / total * 100.0) if total else 0.0,
        "blocks_done": len(done_blocks),
        "blocks_total": sum(len(s["blocks"]) for s in cur["stages"]),
        "stages_done": sum(1 for r in stage_rows if r["complete"]),
        "current": current,
        "days_by_block": days_by_block,
        "pace": load_pace(),
        "days_written": len(entries),
        "days_ticked": len(ticked_days),
        "streak": streak(ticked_days),
    }


STOPWORDS = {"a", "an", "and", "the", "of", "with", "to", "in", "for", "on", "your", "that", "it", "is"}


def short_slug(title, words=3):
    parts = [p for p in slug(title).split("-") if p and p not in STOPWORDS]
    return "-".join(parts[:words])


def project_dir(stage, block=None):
    """Where a block's project, or a stage checkpoint's, lives."""
    base = os.path.join("projects", stage["folder"])
    if block is None:
        return os.path.join(base, "checkpoint")
    return os.path.join(base, f"{block['id']}-{short_slug(block['title'])}")


def code_extension(stage):
    return ".py" if stage["num"] <= 2 else ".ipynb"


def code_file(stage, block):
    return f"{block['id']}-{short_slug(block['title'])}{code_extension(stage)}"


def slug(title):
    text = title.lower()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    return text.strip("-")


def bar(fraction, width=24, full="█", empty="░"):
    fraction = min(max(fraction, 0.0), 1.0)
    filled = int(round(fraction * width))
    return full * filled + empty * (width - filled)


def hours(value):
    return f"{value:.1f}".rstrip("0").rstrip(".") if value % 1 else f"{int(value)}"


def pretty_date(day):
    return day.strftime("%A %-d %B %Y")
