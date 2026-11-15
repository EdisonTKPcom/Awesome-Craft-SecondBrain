#!/usr/bin/env python3
import csv
import urllib.parse as U
from pathlib import Path

ROOT = Path(__file__).resolve().parent
S = {}
for r in csv.reader((ROOT / "stats.tsv").open(), delimiter="\t"):
    stars = int(r[1]) if len(r) > 1 and r[1] != "" else None
    forks = int(r[2]) if len(r) > 2 and r[2] != "" else None
    S[r[0]] = {
        "stars": stars,
        "forks": forks,
        "lic": r[3] if len(r) > 3 and r[3] else "none",
        "lang": r[4] if len(r) > 4 and r[4] else "none",
        "push": r[5] if len(r) > 5 else "",
        "archived": (r[6] == "1") if len(r) > 6 else False,
    }

LICNAME = {"NOASSERTION": "Custom", "none": "None", "OTHER": "Custom"}
AS = "2026-11-16"
ACTIVE_SINCE = "2026-10-17"
NO_SPDX = "GitHub reports no standard SPDX licence, so read the repository, including any licence files in the tree, before you use it."
NO_LIC = "GitHub reports no licence file, so read the repository before you use it."

C = [
    (
        "Start here",
        None,
        [
            (
                "Agent Second Brain",
                "smixs/agent-second-brain",
                "Self-hosted pipeline that turns Telegram voice notes into typed, linked markdown in an Obsidian vault. This snapshot last saw a push on 2026-08-05.",
            ),
            (
                "AI-Memory",
                "akitaonrails/ai-memory",
                "Long-term memory server for AI coding agents, so work can be handed from one harness to another in the same project directory.",
            ),
            (
                "COG",
                "huytieu/COG-second-brain",
                "Markdown-and-Git personal knowledge system with agent skills for capture, filing and review, written to work with several coding agents.",
            ),
            (
                "GBrain",
                "garrytan/gbrain",
                "Self-hosted store for personal notes and team documents that connected agents can search and update over MCP.",
            ),
            (
                "LLM Wiki",
                "gist:karpathy/442a6bf555914893e9891c11519de94f",
                "A short guide to having an LLM maintain a persistent, interlinked markdown wiki from a curated raw collection and a schema file. This is a public gist, not a GitHub repository, and GitHub reports no licence file.",
            ),
        ],
    ),
    (
        "Personal knowledge apps",
        None,
        [
            (
                "AFFiNE",
                "toeverything/AFFiNE",
                "Workspace that combines documents, whiteboards and databases. GitHub reports no standard SPDX licence: most of the client is MIT, while packages under packages/backend and packages/common/native use the AFFiNE Enterprise Edition licence.",
            ),
            (
                "Anytype",
                "anyproto/anytype-ts",
                "Official desktop client for Anytype, a local-first, peer-to-peer knowledge app for pages, tasks and databases. Licensed under the Any Source Available License 1.0, which is not an OSI licence.",
            ),
            (
                "AppFlowy",
                "AppFlowy-IO/AppFlowy",
                "Open-source workspace for notes, tasks and databases, written in Flutter and designed to be self-hosted.",
            ),
            (
                "Foam",
                "foambubble/foam",
                "Personal knowledge-management extension for VS Code, built on markdown and Git. GitHub reports no standard SPDX licence; the LICENSE file in the tree is MIT.",
            ),
            (
                "Joplin",
                "laurent22/joplin",
                "Markdown note-taking app with notebooks, a web clipper and optional self-hosted sync. GitHub reports no standard SPDX licence; the LICENSE file in the tree is MIT. The desktop app can also expose an MCP server.",
            ),
            (
                "Logseq",
                "logseq/logseq",
                "Outliner and knowledge-graph app that stores notes as local markdown or Org files. The official app also includes an MCP server.",
            ),
            (
                "Notesnook",
                "streetwriters/notesnook",
                "End-to-end encrypted note-taking app with a fully open-source client and server.",
            ),
            (
                "org-roam",
                "org-roam/org-roam",
                "A Roam-like knowledge-graph extension for Emacs, built on Org mode. This snapshot last saw a push on 2026-04-25.",
            ),
            (
                "Outline",
                "outline/outline",
                "Team knowledge base and wiki that is markdown compatible and self-hostable. The repository is under Business Source License 1.1, which is not an OSI licence.",
            ),
            (
                "QOwnNotes",
                "pbek/QOwnNotes",
                "Plain-text markdown notepad and to-do manager that can optionally work with Nextcloud or ownCloud notes.",
            ),
            (
                "SilverBullet",
                "silverbulletmd/silverbullet",
                "Self-hosted, markdown-based personal knowledge system, extensible with Lua, that runs in the browser.",
            ),
            (
                "SiYuan",
                "siyuan-note/siyuan",
                "Self-hosted, local-first personal knowledge workspace with block-based notes and a graph view.",
            ),
            (
                "Standard Notes",
                "standardnotes/app",
                "End-to-end encrypted note and file app. The official client is AGPL-3.0.",
            ),
            (
                "TiddlyWiki",
                "TiddlyWiki/TiddlyWiki5",
                "A self-contained JavaScript wiki that can run in the browser or under Node.js. GitHub reports no standard SPDX licence; package.json and the contributing guide describe it as a BSD licence.",
            ),
            (
                "Trilium",
                "TriliumNext/Trilium",
                "Hierarchical personal knowledge-base app for building large, structured note collections. This is the TriliumNext continuation of the original Trilium Notes project.",
            ),
            (
                "Zettlr",
                "zettlr/zettlr",
                "Markdown editor aimed at academic writing and Zettelkasten-style notes.",
            ),
        ],
    ),
    (
        "LLM memory layers",
        None,
        [
            (
                "Cognee",
                "topoteretes/cognee",
                "Open-source memory layer that turns data into a knowledge graph agents can retrieve from.",
            ),
            (
                "Graphiti",
                "getzep/graphiti",
                "Framework for building and querying real-time, temporally-aware knowledge graphs that agents can use as memory.",
            ),
            (
                "LangMem",
                "langchain-ai/langmem",
                "Library from the LangChain project for extracting, storing and retrieving long-term agent memories.",
            ),
            (
                "Letta",
                "letta-ai/letta",
                "Platform for stateful agents with a long-term memory system, originally known as MemGPT.",
            ),
            (
                "Mem0",
                "mem0ai/mem0",
                "Memory layer for AI agents that stores and retrieves long-term context across sessions.",
            ),
            (
                "Memori",
                "MemoriLabs/Memori",
                "LLM-agnostic memory layer that turns agent conversations and actions into structured, persistent state. GitHub reports no standard SPDX licence; the LICENSE file in the tree is Apache License 2.0.",
            ),
        ],
    ),
    (
        "RAG over personal notes",
        None,
        [
            (
                "AnythingLLM",
                "Mintplex-Labs/anything-llm",
                "Self-hosted app for chatting with documents, using local or hosted models and a choice of vector stores.",
            ),
            (
                "DocsGPT",
                "arc53/DocsGPT",
                "Open-source app for question-answering over project documentation and other document collections.",
            ),
            (
                "Khoj",
                "khoj-ai/khoj",
                "Self-hosted assistant that can search and chat with personal notes, files and selected online sources. This snapshot last saw a push on 2026-08-02.",
            ),
            (
                "Onyx",
                "onyx-dot-app/onyx",
                "Open-source question-answering and chat over connected document sources, formerly known as Danswer. GitHub reports no standard SPDX licence: content outside ee/ directories is MIT, while ee/ packages use the Onyx Enterprise License.",
            ),
            (
                "PrivateGPT",
                "zylon-ai/private-gpt",
                "API for private AI applications on local models, including RAG, tools, MCP and text-to-SQL, designed to work with OpenAI-compatible inference servers.",
            ),
            (
                "Reor",
                "reorproject/reor",
                "Desktop app that builds a local, AI-searchable knowledge base from your notes and files. This repository is archived, and this snapshot last saw a push on 2025-05-13.",
            ),
        ],
    ),
    (
        "Capture and ingest",
        None,
        [
            (
                "ArchiveBox",
                "archivebox/ArchiveBox",
                "Self-hosted web archiving system that saves pages, media and metadata from URLs, bookmarks and browser history.",
            ),
            (
                "Karakeep",
                "karakeep-app/karakeep",
                "Self-hosted bookmark and read-it-later app, formerly Hoarder, with automatic tagging and full-text search.",
            ),
            (
                "linkding",
                "sissbruecker/linkding",
                "Minimal, self-hosted bookmark manager designed to be run with Docker.",
            ),
            (
                "MarkItDown",
                "microsoft/markitdown",
                "Python tool from Microsoft for converting PDFs, Office files, images and other formats to markdown.",
            ),
            (
                "Omnivore",
                "omnivore-app/omnivore",
                "Self-hosted read-it-later app with highlighting, labels and plugins for Logseq and Obsidian. The project's hosted cloud service was withdrawn in November 2024, and the repository is now aimed at self-hosting.",
            ),
            (
                "OpenRecall",
                "openrecall/openrecall",
                "Local timeline of screen activity that you can search, written as an open-source alternative to Windows Recall. This snapshot last saw a push on 2025-09-24.",
            ),
            (
                "Wallabag",
                "wallabag/wallabag",
                "Self-hosted read-it-later app that saves web articles for offline reading.",
            ),
        ],
    ),
    (
        "MCP servers for notes",
        None,
        [
            (
                "Anytype MCP",
                "anyproto/anytype-mcp",
                "Official MCP server for reading and writing objects in an Anytype workspace.",
            ),
            (
                "Joplin MCP",
                "alondmnt/joplin-mcp",
                "Community MCP server that talks to Joplin's local API so an agent can search and edit notes. Joplin also ships a built-in MCP server in the main app, listed under Personal knowledge apps.",
            ),
            (
                "Logseq MCP",
                "ergut/mcp-logseq",
                "Community MCP server that uses Logseq's local HTTP API to read and write graph pages. Logseq also ships an official MCP server in the main app, listed under Personal knowledge apps.",
            ),
            (
                "MCP Memory Service",
                "doobidoo/mcp-memory-service",
                "Persistent memory MCP server and REST API that stores and retrieves notes for agent pipelines, with a knowledge-graph option.",
            ),
            (
                "MCP reference servers",
                "modelcontextprotocol/servers",
                "Official collection of reference MCP servers, including a knowledge-graph memory server and a filesystem server. The repository describes them as educational examples, not production-ready services. GitHub reports no standard SPDX licence; the tree describes a transition from MIT to Apache-2.0.",
            ),
            (
                "Obsidian MCP",
                "newtype-01/obsidian-mcp",
                "MCP server for reading and writing notes in a local Obsidian vault. This snapshot last saw a push on 2025-08-04.",
            ),
        ],
    ),
    (
        "Knowledge graphs",
        None,
        [
            (
                "GraphRAG",
                "microsoft/graphrag",
                "Modular graph-based retrieval-augmented generation system from Microsoft.",
            ),
            (
                "HippoRAG",
                "OSU-NLP-Group/HippoRAG",
                "Research retrieval method, published at NeurIPS 2024, that combines knowledge graphs with RAG.",
            ),
            (
                "KAG",
                "OpenSPG/KAG",
                "Knowledge-augmented generation framework that builds and reasons over knowledge graphs. This snapshot last saw a push on 2026-01-28.",
            ),
            (
                "LightRAG",
                "HKUDS/LightRAG",
                "Retrieval-augmented generation framework that indexes documents into a graph for multi-hop questions.",
            ),
        ],
    ),
    (
        "Sync and self-hosting",
        None,
        [
            (
                "Cryptomator",
                "cryptomator/cryptomator",
                "Client-side encryption for files you sync through a cloud drive, so the provider only sees ciphertext.",
            ),
            (
                "Nextcloud Notes",
                "nextcloud/notes",
                "Official Nextcloud app for markdown notes, synced with a Nextcloud server.",
            ),
            (
                "Standard Notes Server",
                "standardnotes/server",
                "Self-hostable syncing server for Standard Notes, so encrypted notes can be synchronised without the hosted service.",
            ),
            (
                "Syncthing",
                "syncthing/syncthing",
                "Continuous peer-to-peer file synchronisation, often used to sync markdown vaults between devices.",
            ),
        ],
    ),
    (
        "Inspiration",
        None,
        [
            (
                "Orbit",
                "andymatuschak/orbit",
                "Experimental spaced-repetition platform for prompts embedded in written notes and essays. GitHub reports no standard SPDX licence: most of the tree is Apache-2.0, while packages/app and packages/backend are offered under AGPL-3.0 or Business Source License 1.1. This snapshot last saw a push on 2024-10-14.",
            ),
            (
                "qmd",
                "tobi/qmd",
                "Local search engine for markdown files, with BM25, vector search and an MCP server, intended to be run on-device.",
            ),
        ],
    ),
]

INTRO = {
    "Start here": "Five starting points shared in a public social post: four repositories and Andrej Karpathy's LLM Wiki gist. The descriptions below follow what the projects themselves say, not the post.\n",
    "Personal knowledge apps": "Local or self-hosted apps for notes, outlines and personal wikis. Obsidian itself is not open source, so it is not listed; some tools below can still work with an Obsidian vault.\n",
    "LLM memory layers": "Libraries and servers that store and retrieve long-term context for language-model agents.\n",
    "RAG over personal notes": "Apps that index your notes or documents and answer questions over them, including tools you can run on your own machine.\n",
    "Capture and ingest": "Bookmarking, read-it-later, web-archiving and file-conversion tools that feed a personal knowledge base.\n",
    "MCP servers for notes": "Model Context Protocol servers that expose a notes app, a vault or a memory store to an agent. Joplin and Logseq also ship MCP servers inside their main apps, listed under Personal knowledge apps.\n",
    "Knowledge graphs": "Frameworks that build or query a graph over documents, often used as a retrieval layer for language models. Graphiti, listed under LLM memory layers, is another tool in this area.\n",
    "Sync and self-hosting": "Tools for synchronising or encrypting the files that make up a personal knowledge base, including self-hosted sync servers.\n",
    "Inspiration": "Patterns and helper tools for maintaining a personal wiki or spaced-repetition notes. Karpathy's LLM Wiki gist is listed under Start here.\n",
}

CATS = []
seen = set()
for n, _, _ in C:
    if n not in seen:
        CATS.append(n)
        seen.add(n)

RELATED = [
    ("Awesome Craft", "Awesome-Craft", "A curated list of open-source, self-hostable alternatives to popular SaaS tools."),
    ("Awesome Craft Agents", "Awesome-Craft-Agents", "A curated list of open-source chat apps, coding agents, self-hosted agent bots, workflow automation and image-generation UIs."),
    ("Awesome Craft AI", "Awesome-Craft-AI", "A curated list of open-source, self-hostable AI runtimes, servers, Hugging Face libraries and related infrastructure."),
    ("Awesome Craft BSC", "Awesome-Craft-BSC", "A curated list of verified open-source clients, SDKs, dev tools and protocol code for BNB Smart Chain and opBNB."),
    ("Awesome Craft Creative", "Awesome-Craft-Creative", "A curated list of open-source creative apps, including the storytold Craft App Suite and tools for photo, video, animation, 3D, audio and design."),
    ("Awesome Craft CUDA", "Awesome-Craft-CUDA", "A curated list of open-source CUDA learning material, kernel libraries, tooling and portability projects."),
    ("Awesome Craft DeepSeek", "Awesome-Craft-DeepSeek", "A curated list of official DeepSeek repositories and open-source harnesses, serving engines, eval tools and fine-tuning stacks that work with DeepSeek models."),
    ("Awesome Craft DevOps", "Awesome-Craft-DevOps", "A curated list of open-source, self-hostable alternatives to popular DevOps and hosting SaaS tools."),
    ("Awesome Craft DNA", "Awesome-Craft-DNA", "A curated list of open-source tools for DNA, genomics and synthetic biology."),
    ("Awesome Craft Ethereum", "Awesome-Craft-Ethereum", "A curated list of verified open-source Ethereum clients, SDKs, dev frameworks, wallets and security tools."),
    ("Awesome Craft EV", "Awesome-Craft-EV", "A curated list of open-source software and hardware for electric vehicles and charging."),
    ("Awesome Craft Hardware", "Awesome-Craft-Hardware", "A curated list of open-source tools for PCB, FPGA, ASIC and chip design."),
    ("Awesome Craft Hyperliquid", "Awesome-Craft-Hyperliquid", "A curated list of verified open-source SDKs, node tools, analytics and community libraries for the Hyperliquid ecosystem."),
    ("Awesome Craft Jarvis", "Awesome-Craft-Jarvis", "A curated list of open-source tools to run a personal JARVIS-style AI assistant locally, including dashboards, agent runtimes, voice, MCP connections and memory."),
    ("Awesome Craft Malaysia", "Awesome-Craft-Malaysia", "A curated list of open-source tools useful to Malaysian SMEs, with verified MyInvois support called out separately."),
    ("Awesome Craft Mars", "Awesome-Craft-Mars", "A curated list of open-source tools and open data for Mars missions and settlement planning."),
    ("Awesome Craft Neuro", "Awesome-Craft-Neuro", "A curated list of open-source tools for brain-computer interfaces, electrophysiology and neurotechnology."),
    ("Awesome Craft Robotics", "Awesome-Craft-Robotics", "A curated list of open-source robotics software and hardware, including Microduck, Unitree SDKs, open humanoids, arms, simulation and middleware."),
    ("Awesome Craft Solana", "Awesome-Craft-Solana", "A curated list of verified open-source Solana clients, SDKs, frameworks, explorers and program libraries."),
    ("Awesome Craft Space", "Awesome-Craft-Space", "A curated list of open-source tools for spaceflight and rockets, covering orbit simulation, telemetry, launch data and more."),
    ("Awesome Craft Starlink", "Awesome-Craft-Starlink", "A curated list of open-source tools for Starlink and other LEO satellite internet systems."),
    ("Awesome Craft Web3", "Awesome-Craft-Web3", "A curated list of open-source DEX protocol code, self-custody software, indexers, frameworks and Blockchain infrastructure."),
]


def k(n):
    if n >= 1e6:
        return f"{n/1e6:.2f}M"
    if n >= 1000:
        return f"{n/1000:.1f}k"
    return str(n)


def anchor(n):
    return n.lower().replace(",", "").replace(" ", "-")


def fact(text):
    return f'<span class="ev-fact">{text}</span>'


def estimate(text):
    return f'<span class="ev-est">{text}</span>'


def related_section():
    lines = [
        "## Related lists\n",
        "Other lists in the Awesome Craft series:\n",
    ]
    for name, repo, desc in RELATED:
        if not desc.endswith("."):
            desc += "."
        lines.append(f"- [{name}](https://github.com/EdisonTKPcom/{repo}) - {desc}")
    lines.append("")
    return "\n".join(lines) + "\n"


def item_url(repo):
    if repo.startswith("gist:"):
        return "https://gist.github.com/" + repo[len("gist:") :]
    return f"https://github.com/{repo}"


def star_badge(repo):
    if repo.startswith("gist:"):
        gist_id = repo.split("/")[-1]
        return f"![Stars](https://img.shields.io/github/gist/stars/{gist_id}?style=flat-square&label=%E2%AD%90)"
    return f"![Stars](https://img.shields.io/github/stars/{repo}?style=flat-square&label=%E2%AD%90)"


tools = []
kind = {}
for n, _, ts in C:
    for t in ts:
        tools.append(t)
        kind[t[1]] = n

missing = [t[1] for t in tools if t[1] not in S]
if missing:
    raise SystemExit(f"missing stats for: {missing}")
repos = [t[1] for t in tools]
dupes = [repo for repo in repos if repos.count(repo) > 1]
if dupes:
    raise SystemExit(f"duplicate repos: {sorted(set(dupes))}")

starred = [t for t in tools if S[t[1]]["stars"] is not None]
forked = [t for t in tools if S[t[1]]["forks"] is not None]
tot = sum(S[t[1]]["stars"] for t in starred)
forks = sum(S[t[1]]["forks"] for t in forked)
langs = sorted({S[t[1]]["lang"] for t in tools if S[t[1]]["lang"] not in ("", "none")})
dated = [t for t in tools if S[t[1]]["push"]]
active = sum(1 for t in dated if S[t[1]]["push"] >= ACTIVE_SINCE)
n_cats = len(CATS)
no_stars = [t[1] for t in tools if S[t[1]]["stars"] is None]
no_forks = [t[1] for t in tools if S[t[1]]["forks"] is None]
no_push = [t[1] for t in tools if not S[t[1]]["push"]]

o = []
o.append(
    f"""<div align="center">

# Awesome Craft SecondBrain [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated list of open-source tools for a personal second brain, including knowledge apps, LLM memory layers, RAG over notes, capture tools, MCP servers and knowledge graphs.

<img src="assets/craft-secondbrain.svg" alt="Pixel-art study with a window, a notebook, index cards, a bookshelf and a knowledge graph of linked nodes, labelled CRAFT SECONDBRAIN" width="100%">

![Tools](https://img.shields.io/badge/tools-{len(tools)}-6366f1?style=for-the-badge)
[![Categories](https://img.shields.io/badge/categories-{n_cats}-0ea5e9?style=for-the-badge)](#contents)
[![Combined stars](https://img.shields.io/badge/combined_stars-{k(tot)}-f59e0b?style=for-the-badge&logo=github)](#-leaderboard)
[![Stars](https://img.shields.io/github/stars/EdisonTKPcom/Awesome-Craft-SecondBrain?style=for-the-badge&color=22c55e)](https://github.com/EdisonTKPcom/Awesome-Craft-SecondBrain/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/EdisonTKPcom/Awesome-Craft-SecondBrain?style=for-the-badge&color=ec4899)](https://github.com/EdisonTKPcom/Awesome-Craft-SecondBrain/commits/main)

</div>

Open-source tools can now cover a large part of a personal second brain: local knowledge apps, memory layers for language-model agents, retrieval over your own notes, capture and ingest, MCP servers that expose a vault to an agent, and knowledge graphs. Every GitHub entry below was checked on {AS}. The LLM Wiki entry is a public gist, not a repository. Check each project's licence before you put private notes into it or connect an agent to it.

## Contents
"""
)
o += ["- [Dashboard](#dashboard)"] + [f"- [{n}](#{anchor(n)})" for n in CATS]
o += [
    "- [Related lists](#related-lists)",
    "- [Star history](#star-history)",
]
o.append("\n## Dashboard\n")
o.append(
    f"""<style>
.ev-fact{{border-bottom:3px solid #0f172a;padding-bottom:1px}}
.ev-goal{{border-bottom:3px dashed #0f172a;padding-bottom:1px}}
.ev-est{{border-bottom:3px dotted #0f172a;padding-bottom:1px}}
</style>

<table>
<tr>
<td align="center"><h2>{fact(str(len(tools)))}</h2>listed projects</td>
<td align="center"><h2>{fact(str(n_cats))}</h2>categories</td>
<td align="center"><h2>{estimate(k(tot))}</h2>combined GitHub stars</td>
<td align="center"><h2>{estimate(k(forks))}</h2>combined forks</td>
<td align="center"><h2>{estimate(f"{active}/{len(dated)}")}</h2>pushed in the last 30 days</td>
<td align="center"><h2>{fact(str(len(langs)))}</h2>languages</td>
</tr>
</table>

**Evidence tags**

<table>
<tr><th>Tag</th><th>Style</th><th>Meaning</th></tr>
<tr><td><span class="ev-fact">FACT</span></td><td>solid underline</td><td>A measured figure, with the source named.</td></tr>
<tr><td><span class="ev-goal">GOAL</span></td><td>dashed underline</td><td>A stated roadmap, price, ship date or plan, not a result.</td></tr>
<tr><td><span class="ev-est">ESTIMATE</span></td><td>dotted underline</td><td>A sum or count we computed from the facts.</td></tr>
</table>

This snapshot's dashboard has no GOAL figures. None of the dashboard numbers come from project roadmaps.

**Sources and method**

- Star counts, fork counts, licences and archived flags for GitHub repositories are {fact("FACT")} values from each project's public GitHub repository page on {AS}. The unauthenticated GitHub REST API was rate-limited on the machine that built this snapshot, so those pages were used instead of `GET /repos`.
- Last-push dates for GitHub repositories are {fact("FACT")} values from each repository's commits Atom feed on {AS}. Existence of every GitHub and gist URL was checked with `git ls-remote`.
- Primary languages are {fact("FACT")} values from the shields.io GitHub linguist language badge on {AS}. Repositories with no detectable language are omitted from the language count.
- An exact star count and fork count for the LLM Wiki gist could not be read from the public gist page, which only displays a capped "5,000+" star label, so that gist is omitted from the combined star and fork totals. A live gist star badge still appears next to the entry. The gist's last-update date is a {fact("FACT")} value from datetime stamps on the public gist page on {AS}.
- Combined stars ({estimate(k(tot))}) and combined forks ({estimate(k(forks))}) are {estimate("ESTIMATE")}s: the arithmetic sum of those per-repository FACT counts, with no weighting and no unique-user deduplication. A person who stars two projects is counted twice. The totals cover only repositories for which that field was counted ({len(starred)} of {len(tools)} entries for stars, {len(forked)} of {len(tools)} for forks).
- Pushed in the last 30 days ({estimate(f"{active}/{len(dated)}")}) is an {estimate("ESTIMATE")}: the number of listed entries whose FACT last-push or last-update date is on or after {ACTIVE_SINCE}. The denominator is the number of entries for which a date was counted.
- Language and category counts, and the licence badges, are {estimate("ESTIMATE")}s of FACT fields. Star badges next to each entry update live and may differ from this snapshot.
"""
)
top = sorted(starred, key=lambda t: -S[t[1]]["stars"])[:10]
mx = S[top[0][1]]["stars"]
o.append(
    '### 🏆 Leaderboard\n\nStar counts in this table are FACT values from the snapshot. The bars are only a visual scale.\n\n<table>\n<tr><th>Rank</th><th>Project</th><th>Kind</th><th align="right">Stars</th><th></th></tr>'
)
for i, t in enumerate(top, 1):
    s = S[t[1]]["stars"]
    bar = "█" * max(1, round(s / mx * 20))
    medal = ["🥇", "🥈", "🥉"][i - 1] if i < 4 else i
    o.append(
        f'<tr><td align="center">{medal}</td><td><b>{t[0]}</b></td><td>{kind[t[1]]}</td><td align="right">{fact(k(s))}</td><td><code>{bar}</code></td></tr>'
    )
o.append("</table>\n")
o.append("\n### Stars by category\n")
o.append(
    "These category totals are ESTIMATE sums of the per-repository FACT star counts. The LLM Wiki gist is omitted, because an exact star count was not available.\n\n```mermaid\npie showData\n    title Combined GitHub stars by category"
)
for n in CATS:
    sub = [t for n2, _, ts in C if n2 == n for t in ts if S[t[1]]["stars"] is not None]
    o.append(f'    "{n}" : {sum(S[t[1]]["stars"] for t in sub)}')
o.append("```\n")
lc = {}
for t in tools:
    L = LICNAME.get(S[t[1]]["lic"], S[t[1]]["lic"])
    lc[L] = lc.get(L, 0) + 1
o.append(
    "### Licences\n\n"
    + " ".join(
        f"![{L}](https://img.shields.io/badge/{U.quote(str(L).replace('-', '--'))}-{c}-64748b?style=flat-square)"
        for L, c in sorted(lc.items(), key=lambda x: -x[1])
    )
    + "\n\nThese badge counts are ESTIMATE tallies of the SPDX identifier GitHub returned for each repository, including the gist. "
    + '"Custom" or "None" means GitHub could not match a standard SPDX licence. '
    + "Where a licence file in the tree could be read, the entry text names it. "
    + "Read each project licence before you use it with private notes.\n"
)

i = 0
while i < len(C):
    n, part, ts = C[i]
    o.append(f"## {n}\n")
    if n in INTRO:
        o.append(INTRO[n])
    while True:
        for t in ts:
            desc = t[2]
            if not desc.endswith("."):
                desc += "."
            o.append(f"- [{t[0]}]({item_url(t[1])}) - {desc} {star_badge(t[1])}")
        o.append("")
        if i + 1 < len(C) and C[i + 1][0] == n:
            i += 1
            n, part, ts = C[i]
            continue
        break
    i += 1

o.append(related_section())
o.append(
    "## Star history\n\n"
    "[![Star History Chart](https://api.star-history.com/chart?repos=EdisonTKPcom/Awesome-Craft-SecondBrain&amp;type=Date)](https://www.star-history.com/#EdisonTKPcom/Awesome-Craft-SecondBrain&Date)\n"
)
o.append(
    "## Contributing\n\nContributions welcome! Read the [contribution guidelines](contributing.md) first.\n\n"
    '<div align="center">\n\n'
    "If this list helped you find a tool, give it a ⭐ so others can find it.\n\n"
    "</div>\n"
)
(ROOT / "README.md").write_text("\n".join(o))
print(
    f"wrote README.md tools={len(tools)} stars={tot} "
    f"forks={forks} langs={len(langs)} active={active}/{len(dated)} cats={n_cats}"
)
print("no_stars", no_stars, "no_forks", no_forks, "no_push", no_push)
for n in CATS:
    sub = [t for n2, _, ts in C if n2 == n for t in ts]
    sub_stars = sum(S[t[1]]["stars"] or 0 for t in sub)
    print(f"  {n}: {len(sub)}  stars={sub_stars}")
print("languages:", ", ".join(langs))
print("licences:", lc)
