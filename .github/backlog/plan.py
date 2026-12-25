"""Read GitHub state. Never evaluate text from issues or branch names."""
import json
import os
import re
import subprocess
from pathlib import Path

REPO = "devTomaszStoklosa/market-lens"
OWNER = REPO.split("/")[0]


def api(path):
    raw = subprocess.check_output(["gh", "api", f"repos/{REPO}/{path}", "--paginate"])
    # gh emits consecutive JSON arrays for paginated endpoints.
    pages = []
    while raw.strip():
        data = raw.decode().lstrip()
        page, end = json.JSONDecoder().raw_decode(data)
        if isinstance(page, dict):
            return page
        pages.extend(page)
        raw = data[end:].encode()
    return pages


def choose(issues, pulls, branches):
    roadmap = issues[1]
    numbers = {int(n) for n in re.findall(
        r"^- (?:\[[ xX]\] )?#(\d+)\b", roadmap["body"], re.M)} - {1}
    if not numbers or not numbers <= issues.keys():
        raise ValueError("Niepełna mapa lub brak issue")
    if any(issues[n]["user"]["login"] != OWNER for n in numbers | {1}):
        raise ValueError("Nieznany autor")
    if any(p["state"] == "open" for p in pulls):
        return "busy", None
    done = set()
    merged = set()
    for p in pulls:
        if not (p["merged_at"] and p["base"]["ref"] == "main"
                and (p["head"]["repo"] or {}).get("full_name") == REPO):
            continue
        branch = p["head"]["ref"]
        match = re.match(r"issue-(\d+)-", branch)
        if match and re.search(r"(?im)^\s*Closes #" + match[1] + r"\b", p["body"] or ""):
            merged.add((int(match[1]), branch))
    for n in sorted(numbers):
        if issues[n]["state"] == "closed":
            if issues[n]["state_reason"] != "completed" or not any(k == n for k, _ in merged):
                raise ValueError(f"Brak dowodu ukończenia #{n} i scalenia do main")
            done.add(n)
    for branch in branches:
        m = re.match(r"issue-(\d+)-", branch)
        if m and (int(m[1]) not in done or (int(m[1]), branch) not in merged):
            return "busy", None
    for n in sorted(numbers - done):
        line = re.findall(r"^\*\*Zależności\*\* — (.+)$", issues[n]["body"], re.M)
        if len(line) != 1 or not re.fullmatch(r"brak|#\d+(?:, #\d+)*", line[0].strip()):
            raise ValueError(f"Niejasne zależności #{n}")
        deps = set(map(int, re.findall(r"#(\d+)", line[0])))
        if not deps <= numbers:
            raise ValueError(f"Nieznana zależność #{n}")
        if deps <= done:
            return "work", n
    if numbers != done:
        raise ValueError("Brak gotowego zadania")
    return "done", None


def plan():
    issues = {i["number"]: i for i in api("issues?state=all&per_page=100")
              if "pull_request" not in i}
    pulls = api("pulls?state=all&per_page=100")
    branches = [b["name"] for b in api("branches?per_page=100")]
    state, n = choose(issues, pulls, branches)
    return state, n, issues.get(n)


if __name__ == "__main__":
    state, number, item = plan()
    print(state, number)
    if "GITHUB_OUTPUT" in os.environ:
        with open(os.environ["GITHUB_OUTPUT"], "a") as out:
            print(f"state={state}\nnumber={number or ''}", file=out)
            if item:
                print(f"updated={item['updated_at']}", file=out)
        if item:
            prompt = Path(".github/backlog/prompt.txt").read_text()
            Path(os.environ["RUNNER_TEMP"], "task.txt").write_text(
                prompt + json.dumps({k: item[k] for k in ("number", "title", "body")},
                                    ensure_ascii=False))
