"""Publish an inert patch in a clean runner. Never run generated code here."""
import os
import re
import subprocess
import time
from pathlib import Path

from plan import REPO, api, plan


def run(*args):
    return subprocess.check_output(args, text=True).strip()


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def validate(paths, report):
    require(report.startswith("GOTOWE\n") and 20 < len(report) < 5000,
            "Brak dowodów testów")
    require(not re.search(r"(?i)\b(?:close[sd]?|fix(?:e[sd])?|resolve[sd]?)\s+.*?#\d+|@|https?://", report),
            "Sprawdź ręcznie treść raportu")
    for path in paths:
        require(not any(p.startswith(".") and p not in {".gitignore", ".env.example"}
                        or p in {"AGENTS.md", "CODEOWNERS"} for p in Path(path).parts),
                "Zmiana chronionego pliku")


def merge(pr, sha, number):
    for _ in range(24):
        p = api(f"pulls/{pr}")
        require(p["head"]["sha"] == sha and p["base"]["ref"] == "main"
                and p["state"] == "open" and not p["draft"], "PR uległ zmianie")
        require(api("branches/main")["commit"]["sha"] == os.environ["GITHUB_SHA"],
                "main zmienił się")
        checks = api(f"commits/{sha}/check-runs")["check_runs"]
        statuses = api(f"commits/{sha}/status")
        if (p["mergeable_state"] == "clean" and not p["requested_reviewers"]
                and not p["requested_teams"] and len(checks) == api(f"commits/{sha}/check-runs")["total_count"]
                and all(c["conclusion"] in ("success", "neutral", "skipped") for c in checks)
                and (not statuses["total_count"] or statuses["state"] == "success")
                and not any(r["state"] == "CHANGES_REQUESTED" for r in api(f"pulls/{pr}/reviews"))):
            run("gh", "api", "-X", "PUT", f"repos/{REPO}/pulls/{pr}/merge",
                "-f", "merge_method=squash", "-f", f"sha={sha}")
            for _ in range(12):
                if api(f"pulls/{pr}")["merged_at"] and api(f"issues/{number}")["state"] == "closed":
                    print(f"Scalono PR #{pr}, zamknięto #{number}")
                    return
                time.sleep(5)
            raise SystemExit("Sprawdź scalenie i zamknięcie issue")
        time.sleep(10)
    raise SystemExit("PR oczekuje na kontrole lub recenzje")


def main():
    state, n, item = plan()
    require(state == "work" and str(n) == os.environ["NUMBER"]
            and item["updated_at"] == os.environ["UPDATED"], "Zmiana stanu backlogu")
    require(api("branches/main")["commit"]["sha"] == os.environ["GITHUB_SHA"], "Nieaktualna baza")
    folder = Path(os.environ["RUNNER_TEMP"], "result")
    report = (folder / "report.txt").read_text().strip()
    run("git", "apply", "--cached", "--whitespace=error", str(folder / "changes.patch"))
    paths = run("git", "diff", "--cached", "--name-only", "-z").rstrip("\0").split("\0")
    validate(paths, report)
    require(not re.search(r"\b(?:120000|160000)\b", run("git", "diff", "--cached", "--raw")),
            "Link lub submoduł")
    branch = f"issue-{n}-codex"
    title = f"Market Lens #{n}"
    run("git", "config", "user.name", "github-actions[bot]")
    run("git", "config", "user.email", "41898282+github-actions[bot]@users.noreply.github.com")
    run("git", "commit", "-m", title)
    sha = run("git", "rev-parse", "HEAD")
    run("git", "push", "--force-with-lease=refs/heads/" + branch + ":", "origin",
        f"HEAD:refs/heads/{branch}")
    pr = run("gh", "api", f"repos/{REPO}/pulls", "-f", f"head={branch}",
             "-f", "base=main", "-f", f"title={title}", "-f",
             f"body={report[7:]}\n\nCloses #{n}", "--jq", ".number")
    print(f"https://github.com/{REPO}/pull/{pr}")
    time.sleep(20)
    merge(int(pr), sha, n)


if __name__ == "__main__":
    main()
