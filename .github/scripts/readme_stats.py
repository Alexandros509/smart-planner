"""Build the two README cards. Local execution never updates a Git ref."""

import argparse
import json
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REPO = "kimtaeyang88/PRS_project"


def api(path, pages=False):
    cmd = ["gh", "api", "repos/" + REPO + "/" + path]
    if pages:
        cmd.extend(["--paginate", "--slurp"])
    result = json.loads(subprocess.check_output(cmd))
    return [item for page in result for item in page] if pages else result


def metadata():
    pulls = api("pulls?state=closed&per_page=100", True)
    contributors = api("contributors?anon=false&per_page=100", True)
    languages = api("languages")
    if not contributors or not languages or sum(languages.values()) <= 0:
        raise ValueError("Missing GitHub data")
    lang = max(languages, key=languages.get)
    return {
        "merged": len({p["number"] for p in pulls if p["merged_at"]}),
        "accounts": len({c["id"] for c in contributors}),
        "language": lang,
        "share": round(100 * languages[lang] / sum(languages.values()), 1),
    }


def count_tests(path):
    """Count passing top-level cases in pytest's JUnit XML, not suite totals."""
    root = ET.parse(path).getroot()
    counts = {"driver": 0, "message": 0}
    for case in root.iter("testcase"):
        if case.find("failure") is not None or case.find("error") is not None:
            raise ValueError("Unsuccessful test run")
        if case.find("skipped") is not None:
            continue
        name = case.get("classname", "")
        if name.startswith("tests.features.driver."):
            counts["driver"] += 1
        elif name.startswith("tests.features.message."):
            counts["message"] += 1
    return validate(counts)


def validate(counts):
    if not isinstance(counts, dict) or set(counts) != {"driver", "message"}:
        raise ValueError("Expected exactly driver and message")
    if any(type(n) is not int or not 0 < n <= 999999 for n in counts.values()):
        raise ValueError("Invalid test count")
    return counts


def render(assets, output, metrics):
    m = metrics
    for key in ("merged", "accounts", "driver", "message"):
        if type(m[key]) is not int or m[key] < (0 if key == "merged" else 1):
            raise ValueError(key)
    total = m["driver"] + m["message"]
    share = f"{m['share']:g}%"
    labels = [
        ("Merged PRs", str(m["merged"]), "전체 브랜치 기준"),
        (
            "주요 기능 테스트",
            str(total),
            f"driver {m['driver']} · message {m['message']}",
        ),
        ("기여 계정", f"{m['accounts']}개", "GitHub 집계"),
        ("주요 언어", m["language"], share + " · 코드 바이트 기준"),
    ]
    ET.register_namespace("", "http://www.w3.org/2000/svg")
    results = {}
    for theme in ("light", "dark"):
        name = f"repo-stats-{theme}.svg"
        root = ET.parse(assets / name).getroot()
        nodes = root.findall("{http://www.w3.org/2000/svg}text")
        if len(nodes) != 12 or [n.get("y") for n in nodes] != ["30", "68", "94"] * 4:
            raise ValueError("Unexpected card template")
        root.set("aria-label", " · ".join(" ".join(row) for row in labels))
        for node, value in zip(nodes, (x for row in labels for x in row), strict=True):
            node.text = value
        results[name] = ET.tostring(root, encoding="utf-8")
    output.mkdir(parents=True, exist_ok=True)
    for name, body in results.items():
        (output / name).write_bytes(body)


if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    source = cli.add_mutually_exclusive_group(required=True)
    source.add_argument("--xml", type=Path)
    source.add_argument("--counts", type=Path)
    cli.add_argument("--export", type=Path)
    cli.add_argument("--output", type=Path, default=ROOT / "build" / "readme-stats")
    opts = cli.parse_args()
    if opts.xml:
        result = count_tests(opts.xml)
        if opts.export:
            opts.export.write_text(json.dumps(result), encoding="utf-8")
    else:
        if opts.counts.stat().st_size > 256:
            raise ValueError("Oversized counts file")
        result = validate(json.loads(opts.counts.read_text(encoding="utf-8")))
        result.update(metadata())
        render(ROOT / "docs/assets", opts.output, result)
    print(json.dumps(result))
