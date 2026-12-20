"""Keep the block issues in step with the tick boxes.

Each of the 63 blocks has an issue in this repo, titled "[<id>] <title>". The
tick in daily/ is the only thing that decides: a ticked block closes its issue,
an unticked one reopens it. The project board follows the issue state through
the project's own "Item closed" workflow, so nothing here needs access to the
project itself.

Runs in the daily workflow, with the repository's own token:

    python3 scripts/issues.py
"""

import json
import os
import re
import urllib.error
import urllib.request

import common

API = "https://api.github.com"
TITLE_RE = re.compile(r"^\[(\d+\.\d+)\]")


def call(path, token, method="GET", body=None):
    request = urllib.request.Request(
        API + path,
        method=method,
        data=json.dumps(body).encode("utf-8") if body is not None else None,
        headers={
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github+json",
            "Content-Type": "application/json",
            "User-Agent": "ml-journey",
        },
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def block_issues(repo, token):
    """Every issue in the repo whose title starts with a block id."""
    found = {}
    page = 1
    while True:
        batch = call(f"/repos/{repo}/issues?state=all&per_page=100&page={page}", token)
        if not batch:
            return found
        for issue in batch:
            if "pull_request" in issue:
                continue
            match = TITLE_RE.match(issue["title"].strip())
            if match:
                found[match.group(1)] = issue
        if len(batch) < 100:
            return found
        page += 1


def main():
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    repo = os.environ.get("GITHUB_REPOSITORY")
    if not token or not repo:
        print("no token or repo in the environment; leaving the issues alone")
        return

    done = common.state()["done_blocks"]
    issues = block_issues(repo, token)
    changed = 0
    for block_id, issue in sorted(issues.items()):
        want = "closed" if block_id in done else "open"
        if issue["state"] == want:
            continue
        try:
            call(f"/repos/{repo}/issues/{issue['number']}", token, "PATCH", {"state": want})
        except urllib.error.HTTPError as error:
            print(f"#{issue['number']} block {block_id}: {error.code} {error.reason}")
            continue
        print(f"#{issue['number']} block {block_id}: {issue['state']} -> {want}")
        changed += 1

    missing = sorted(set(b["id"] for _, b in common.blocks(common.load_curriculum())) - set(issues))
    if missing:
        print(f"no issue for: {', '.join(missing)}")
    print(f"{len(issues)} block issues, {changed} changed, {len(done)} blocks ticked")


if __name__ == "__main__":
    main()
