#!/usr/bin/env python3
"""Fetch GitHub repo stats from public pages, atom feeds and shields.io.

The unauthenticated GitHub REST API is often rate-limited on this machine, so
this script prefers repository HTML, commits Atom feeds and linguist badges.
"""
import csv
import json
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parent
UA = "Awesome-Craft-SecondBrain-stats (https://github.com/EdisonTKPcom/Awesome-Craft-SecondBrain)"
OUT = ROOT / "stats.tsv"
JSON_OUT = ROOT / "stats.json"

REPOS = [
    "garrytan/gbrain",
    "akitaonrails/ai-memory",
    "smixs/agent-second-brain",
    "huytieu/COG-second-brain",
    "toeverything/AFFiNE",
    "anyproto/anytype-ts",
    "AppFlowy-IO/AppFlowy",
    "foambubble/foam",
    "laurent22/joplin",
    "logseq/logseq",
    "streetwriters/notesnook",
    "org-roam/org-roam",
    "outline/outline",
    "pbek/QOwnNotes",
    "silverbulletmd/silverbullet",
    "siyuan-note/siyuan",
    "standardnotes/app",
    "TiddlyWiki/TiddlyWiki5",
    "TriliumNext/Trilium",
    "zettlr/zettlr",
    "topoteretes/cognee",
    "getzep/graphiti",
    "langchain-ai/langmem",
    "letta-ai/letta",
    "mem0ai/mem0",
    "MemoriLabs/Memori",
    "Mintplex-Labs/anything-llm",
    "arc53/DocsGPT",
    "khoj-ai/khoj",
    "onyx-dot-app/onyx",
    "zylon-ai/private-gpt",
    "reorproject/reor",
    "archivebox/ArchiveBox",
    "karakeep-app/karakeep",
    "sissbruecker/linkding",
    "microsoft/markitdown",
    "omnivore-app/omnivore",
    "openrecall/openrecall",
    "wallabag/wallabag",
    "anyproto/anytype-mcp",
    "alondmnt/joplin-mcp",
    "ergut/mcp-logseq",
    "doobidoo/mcp-memory-service",
    "newtype-01/obsidian-mcp",
    "modelcontextprotocol/servers",
    "microsoft/graphrag",
    "OSU-NLP-Group/HippoRAG",
    "OpenSPG/KAG",
    "HKUDS/LightRAG",
    "cryptomator/cryptomator",
    "nextcloud/notes",
    "standardnotes/server",
    "syncthing/syncthing",
    "andymatuschak/orbit",
    "tobi/qmd",
]

GIST_ID = "442a6bf555914893e9891c11519de94f"
GIST_KEY = f"gist:karpathy/{GIST_ID}"


def fetch(url, attempt=0, accept=None):
    headers = {"User-Agent": UA, "Accept": accept or "text/html,application/json;q=0.9,*/*;q=0.8"}
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=60) as res:
            return res.status, res.read(), dict(res.headers)
    except urllib.error.HTTPError as e:
        body = e.read()
        if e.code in (429, 403, 500, 502, 503, 504) and attempt < 6:
            wait = min(90, 5 * (2 ** attempt))
            print(f"retry {e.code} {url} in {wait}s", flush=True)
            time.sleep(wait)
            return fetch(url, attempt + 1, accept=accept)
        return e.code, body, dict(e.headers)
    except Exception as e:
        if attempt < 5:
            wait = min(40, 3 * (2 ** attempt))
            print(f"retry error {e} {url} in {wait}s", flush=True)
            time.sleep(wait)
            return fetch(url, attempt + 1, accept=accept)
        return 0, str(e).encode(), {}


def parse_repo_html(html: str):
    m = re.search(
        r'<script type="application/json" data-target="react-app.embeddedData">(.*?)</script>',
        html,
        re.S,
    )
    if not m:
        return None
    try:
        payload = json.loads(m.group(1)).get("payload") or {}
    except json.JSONDecodeError:
        return None
    about = payload.get("sidebarAbout") or {}
    repo = about.get("repo") or {}
    license_info = repo.get("license") or {}
    return {
        "stars": about.get("stargazerCount"),
        "forks": about.get("forksCount"),
        "archived": bool(repo.get("isArchived")),
        "lic": license_info.get("spdxId") or ("none" if repo else None),
        "lic_name": license_info.get("name") or "",
        "description": about.get("description") or "",
        "is_private": bool(repo.get("isPrivate")),
        "is_mirror": bool(repo.get("isMirror")),
        "is_fork": bool(repo.get("isFork")),
    }


def last_push_from_atom(xml_bytes: bytes):
    try:
        root = ET.fromstring(xml_bytes)
    except ET.ParseError:
        return ""
    ns = {"a": "http://www.w3.org/2005/Atom"}
    updated = root.findtext("a:updated", default="", namespaces=ns) or ""
    if not updated:
        entry = root.find("a:entry", ns)
        if entry is not None:
            updated = entry.findtext("a:updated", default="", namespaces=ns) or ""
    return updated[:10]


def language_from_shields(repo: str):
    status, body, _ = fetch(f"https://img.shields.io/github/languages/top/{repo}.json", accept="application/json")
    if status != 200:
        return "none"
    try:
        data = json.loads(body.decode())
    except Exception:
        return "none"
    name = (data.get("name") or "").strip()
    msg = (data.get("message") or "").strip().lower()
    if not name or name.lower() in {"none", "unknown", "not found", "invalid", "error"}:
        return "none"
    if msg in {"not found", "invalid", "error", "none"}:
        return "none"
    # shields uses the language as the label/name, e.g. "typescript"
    lang = name
    if lang.lower() == "language" or "%" in lang:
        lang = data.get("message") or "none"
    # Title-case common languages later; store raw
    if lang.lower() in {"not found", "invalid", "error", "none"}:
        return "none"
    return lang


def exists_ls_remote(url: str) -> bool:
    try:
        r = subprocess.run(
            ["git", "ls-remote", url, "HEAD"],
            capture_output=True,
            text=True,
            timeout=45,
        )
        return r.returncode == 0 and bool(r.stdout.strip())
    except Exception:
        return False


def title_lang(lang: str) -> str:
    if not lang or lang == "none":
        return "none"
    special = {
        "javascript": "JavaScript",
        "typescript": "TypeScript",
        "c++": "C++",
        "c#": "C#",
        "objective-c": "Objective-C",
        "objective-c++": "Objective-C++",
        "c": "C",
        "go": "Go",
        "css": "CSS",
        "html": "HTML",
        "php": "PHP",
        "vue": "Vue",
        "scss": "SCSS",
        "qml": "QML",
        "emacs lisp": "Emacs Lisp",
        "common lisp": "Common Lisp",
        "f#": "F#",
        "c#": "C#",
    }
    key = lang.lower()
    if key in special:
        return special[key]
    return lang[:1].upper() + lang[1:] if lang.islower() else lang


def fetch_repo(repo: str):
    row = {
        "requested": repo,
        "full": repo,
        "stars": None,
        "forks": None,
        "lic": "none",
        "lic_name": "",
        "lang": "none",
        "pushed": "",
        "archived": False,
        "description": "",
        "exists": False,
        "source": "html",
        "error": "",
    }
    url = f"https://github.com/{repo}"
    row["exists"] = exists_ls_remote(f"https://github.com/{repo}.git")
    status, body, _ = fetch(url)
    if status != 200:
        row["error"] = f"html {status}"
        return row
    parsed = parse_repo_html(body.decode("utf-8", "replace"))
    if not parsed:
        row["error"] = "no embedded json"
        return row
    row.update({k: parsed[k] for k in parsed})
    status, atom, _ = fetch(f"https://github.com/{repo}/commits.atom", accept="application/atom+xml")
    if status == 200:
        row["pushed"] = last_push_from_atom(atom)
    else:
        row["error"] = (row["error"] + f" atom {status}").strip()
    row["lang"] = title_lang(language_from_shields(repo))
    if row["lic"] in (None, "", "NOASSERTION"):
        # keep NOASSERTION as GitHub reported it
        row["lic"] = row["lic"] or "none"
    return row


def fetch_gist():
    row = {
        "requested": GIST_KEY,
        "full": GIST_KEY,
        "stars": None,
        "forks": None,
        "lic": "none",
        "lic_name": "",
        "lang": "none",
        "pushed": "",
        "archived": False,
        "description": "LLM Wiki",
        "exists": exists_ls_remote(f"https://gist.github.com/{GIST_ID}.git"),
        "source": "gist-html",
        "error": "",
        "stars_note": "GitHub's public gist page only shows 5,000+ stars; an exact count was not available without the API.",
    }
    status, body, _ = fetch(f"https://gist.github.com/karpathy/{GIST_ID}")
    if status != 200:
        row["error"] = f"gist html {status}"
        return row
    html = body.decode("utf-8", "replace")
    # Prefer an exact number if one appears; otherwise leave stars unset.
    # The public gist page caps the visible count at "5,000+". Do not treat a
    # nearby Counter (for example a "1") as an exact star count.
    m = re.search(r'data-gist-star-count="(\d+)"', html)
    if m and "5,000+" not in html:
        row["stars"] = int(m.group(1))
    # Last update from datetime attributes on the gist
    dates = re.findall(r'datetime="(\d{4}-\d{2}-\d{2})T', html)
    if dates:
        row["pushed"] = max(dates)
    return row


def main():
    rows = []
    missing = []
    # Gist first
    print("==== gist ====", flush=True)
    grow = fetch_gist()
    print(json.dumps({k: grow[k] for k in grow if k != "error"} | {"error": grow.get("error", "")}), flush=True)
    rows.append(grow)
    if not grow["exists"]:
        missing.append(GIST_KEY)
    time.sleep(0.25)

    for repo in REPOS:
        print(f"==== {repo} ====", flush=True)
        row = fetch_repo(repo)
        print(
            f"{row['full']}\tstars={row['stars']}\tforks={row['forks']}\tlic={row['lic']}\t"
            f"lang={row['lang']}\tpushed={row['pushed']}\tarchived={row['archived']}\t"
            f"exists={row['exists']}\terr={row['error']}",
            flush=True,
        )
        rows.append(row)
        if not row["exists"] or row["stars"] is None:
            missing.append(repo)
        time.sleep(0.3)

    with OUT.open("w", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        for row in rows:
            stars = row["stars"] if row["stars"] is not None else ""
            forks = row["forks"] if row["forks"] is not None else ""
            w.writerow(
                [
                    row["requested"],
                    stars,
                    forks,
                    row["lic"] or "none",
                    row["lang"] or "none",
                    row["pushed"],
                    "1" if row["archived"] else "0",
                ]
            )
    JSON_OUT.write_text(json.dumps({"rows": rows, "missing": missing}, indent=2) + "\n")
    print(f"\nwrote {OUT} ({len(rows)} rows, {len(missing)} missing/incomplete: {missing})", flush=True)


if __name__ == "__main__":
    main()
