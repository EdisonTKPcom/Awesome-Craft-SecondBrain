<div align="center">

# Awesome Craft SecondBrain [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated list of open-source tools for a personal second brain, including knowledge apps, LLM memory layers, RAG over notes, capture tools, MCP servers and knowledge graphs.

<img src="assets/craft-secondbrain.svg" alt="Pixel-art study with a window, a notebook, index cards, a bookshelf and a knowledge graph of linked nodes, labelled CRAFT SECONDBRAIN" width="100%">

![Tools](https://img.shields.io/badge/tools-56-6366f1?style=for-the-badge)
[![Categories](https://img.shields.io/badge/categories-9-0ea5e9?style=for-the-badge)](#contents)
[![Combined stars](https://img.shields.io/badge/combined_stars-1.55M-f59e0b?style=for-the-badge&logo=github)](#-leaderboard)
[![Stars](https://img.shields.io/github/stars/EdisonTKPcom/Awesome-Craft-SecondBrain?style=for-the-badge&color=22c55e)](https://github.com/EdisonTKPcom/Awesome-Craft-SecondBrain/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/EdisonTKPcom/Awesome-Craft-SecondBrain?style=for-the-badge&color=ec4899)](https://github.com/EdisonTKPcom/Awesome-Craft-SecondBrain/commits/main)

</div>

Open-source tools can now cover a large part of a personal second brain: local knowledge apps, memory layers for language-model agents, retrieval over your own notes, capture and ingest, MCP servers that expose a vault to an agent, and knowledge graphs. Every GitHub entry below was checked on 2026-11-16. The LLM Wiki entry is a public gist, not a repository. Check each project's licence before you put private notes into it or connect an agent to it.

## Contents

- [Dashboard](#dashboard)
- [Start here](#start-here)
- [Personal knowledge apps](#personal-knowledge-apps)
- [LLM memory layers](#llm-memory-layers)
- [RAG over personal notes](#rag-over-personal-notes)
- [Capture and ingest](#capture-and-ingest)
- [MCP servers for notes](#mcp-servers-for-notes)
- [Knowledge graphs](#knowledge-graphs)
- [Sync and self-hosting](#sync-and-self-hosting)
- [Inspiration](#inspiration)
- [Related lists](#related-lists)
- [Star history](#star-history)

## Dashboard

<style>
.ev-fact{border-bottom:3px solid #0f172a;padding-bottom:1px}
.ev-goal{border-bottom:3px dashed #0f172a;padding-bottom:1px}
.ev-est{border-bottom:3px dotted #0f172a;padding-bottom:1px}
</style>

<table>
<tr>
<td align="center"><h2><span class="ev-fact">56</span></h2>listed projects</td>
<td align="center"><h2><span class="ev-fact">9</span></h2>categories</td>
<td align="center"><h2><span class="ev-est">1.55M</span></h2>combined GitHub stars</td>
<td align="center"><h2><span class="ev-est">145.1k</span></h2>combined forks</td>
<td align="center"><h2><span class="ev-est">42/56</span></h2>pushed in the last 30 days</td>
<td align="center"><h2><span class="ev-fact">11</span></h2>languages</td>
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

- Star counts, fork counts, licences and archived flags for GitHub repositories are <span class="ev-fact">FACT</span> values from each project's public GitHub repository page on 2026-11-16. The unauthenticated GitHub REST API was rate-limited on the machine that built this snapshot, so those pages were used instead of `GET /repos`.
- Last-push dates for GitHub repositories are <span class="ev-fact">FACT</span> values from each repository's commits Atom feed on 2026-11-16. Existence of every GitHub and gist URL was checked with `git ls-remote`.
- Primary languages are <span class="ev-fact">FACT</span> values from the shields.io GitHub linguist language badge on 2026-11-16. Repositories with no detectable language are omitted from the language count.
- An exact star count and fork count for the LLM Wiki gist could not be read from the public gist page, which only displays a capped "5,000+" star label, so that gist is omitted from the combined star and fork totals. A live gist star badge still appears next to the entry. The gist's last-update date is a <span class="ev-fact">FACT</span> value from datetime stamps on the public gist page on 2026-11-16.
- Combined stars (<span class="ev-est">1.55M</span>) and combined forks (<span class="ev-est">145.1k</span>) are <span class="ev-est">ESTIMATE</span>s: the arithmetic sum of those per-repository FACT counts, with no weighting and no unique-user deduplication. A person who stars two projects is counted twice. The totals cover only repositories for which that field was counted (55 of 56 entries for stars, 55 of 56 for forks).
- Pushed in the last 30 days (<span class="ev-est">42/56</span>) is an <span class="ev-est">ESTIMATE</span>: the number of listed entries whose FACT last-push or last-update date is on or after 2026-10-17. The denominator is the number of entries for which a date was counted.
- Language and category counts, and the licence badges, are <span class="ev-est">ESTIMATE</span>s of FACT fields. Star badges next to each entry update live and may differ from this snapshot.

### 🏆 Leaderboard

Star counts in this table are FACT values from the snapshot. The bars are only a visual scale.

<table>
<tr><th>Rank</th><th>Project</th><th>Kind</th><th align="right">Stars</th><th></th></tr>
<tr><td align="center">🥇</td><td><b>MarkItDown</b></td><td>Capture and ingest</td><td align="right"><span class="ev-fact">195.5k</span></td><td><code>████████████████████</code></td></tr>
<tr><td align="center">🥈</td><td><b>MCP reference servers</b></td><td>MCP servers for notes</td><td align="right"><span class="ev-fact">92.0k</span></td><td><code>█████████</code></td></tr>
<tr><td align="center">🥉</td><td><b>Syncthing</b></td><td>Sync and self-hosting</td><td align="right"><span class="ev-fact">90.5k</span></td><td><code>█████████</code></td></tr>
<tr><td align="center">4</td><td><b>AppFlowy</b></td><td>Personal knowledge apps</td><td align="right"><span class="ev-fact">78.9k</span></td><td><code>████████</code></td></tr>
<tr><td align="center">5</td><td><b>AFFiNE</b></td><td>Personal knowledge apps</td><td align="right"><span class="ev-fact">74.6k</span></td><td><code>████████</code></td></tr>
<tr><td align="center">6</td><td><b>Mem0</b></td><td>LLM memory layers</td><td align="right"><span class="ev-fact">69.0k</span></td><td><code>███████</code></td></tr>
<tr><td align="center">7</td><td><b>AnythingLLM</b></td><td>RAG over personal notes</td><td align="right"><span class="ev-fact">68.3k</span></td><td><code>███████</code></td></tr>
<tr><td align="center">8</td><td><b>PrivateGPT</b></td><td>RAG over personal notes</td><td align="right"><span class="ev-fact">57.6k</span></td><td><code>██████</code></td></tr>
<tr><td align="center">9</td><td><b>Joplin</b></td><td>Personal knowledge apps</td><td align="right"><span class="ev-fact">57.2k</span></td><td><code>██████</code></td></tr>
<tr><td align="center">10</td><td><b>SiYuan</b></td><td>Personal knowledge apps</td><td align="right"><span class="ev-fact">47.2k</span></td><td><code>█████</code></td></tr>
</table>


### Stars by category

These category totals are ESTIMATE sums of the per-repository FACT star counts. The LLM Wiki gist is omitted, because an exact star count was not available.

```mermaid
pie showData
    title Combined GitHub stars by category
    "Start here" : 50983
    "Personal knowledge apps" : 473189
    "LLM memory layers" : 179963
    "RAG over personal notes" : 224385
    "Capture and ingest" : 298963
    "MCP servers for notes" : 95520
    "Knowledge graphs" : 90654
    "Sync and self-hosting" : 108202
    "Inspiration" : 32981
```

### Licences

![MIT](https://img.shields.io/badge/MIT-20-64748b?style=flat-square) ![AGPL-3.0](https://img.shields.io/badge/AGPL--3.0-11-64748b?style=flat-square) ![Custom](https://img.shields.io/badge/Custom-10-64748b?style=flat-square) ![Apache-2.0](https://img.shields.io/badge/Apache--2.0-7-64748b?style=flat-square) ![GPL-3.0](https://img.shields.io/badge/GPL--3.0-5-64748b?style=flat-square) ![None](https://img.shields.io/badge/None-1-64748b?style=flat-square) ![GPL-2.0](https://img.shields.io/badge/GPL--2.0-1-64748b?style=flat-square) ![MPL-2.0](https://img.shields.io/badge/MPL--2.0-1-64748b?style=flat-square)

These badge counts are ESTIMATE tallies of the SPDX identifier GitHub returned for each repository, including the gist. "Custom" or "None" means GitHub could not match a standard SPDX licence. Where a licence file in the tree could be read, the entry text names it. Read each project licence before you use it with private notes.

## Start here

Five starting points shared in a public social post: four repositories and Andrej Karpathy's LLM Wiki gist. The descriptions below follow what the projects themselves say, not the post.

- [Agent Second Brain](https://github.com/smixs/agent-second-brain) - Self-hosted pipeline that turns Telegram voice notes into typed, linked markdown in an Obsidian vault. This snapshot last saw a push on 2026-08-05. ![Stars](https://img.shields.io/github/stars/smixs/agent-second-brain?style=flat-square&label=%E2%AD%90)
- [AI-Memory](https://github.com/akitaonrails/ai-memory) - Long-term memory server for AI coding agents, so work can be handed from one harness to another in the same project directory. ![Stars](https://img.shields.io/github/stars/akitaonrails/ai-memory?style=flat-square&label=%E2%AD%90)
- [COG](https://github.com/huytieu/COG-second-brain) - Markdown-and-Git personal knowledge system with agent skills for capture, filing and review, written to work with several coding agents. ![Stars](https://img.shields.io/github/stars/huytieu/COG-second-brain?style=flat-square&label=%E2%AD%90)
- [GBrain](https://github.com/garrytan/gbrain) - Self-hosted store for personal notes and team documents that connected agents can search and update over MCP. ![Stars](https://img.shields.io/github/stars/garrytan/gbrain?style=flat-square&label=%E2%AD%90)
- [LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) - A short guide to having an LLM maintain a persistent, interlinked markdown wiki from a curated raw collection and a schema file. This is a public gist, not a GitHub repository, and GitHub reports no licence file. ![Stars](https://img.shields.io/github/gist/stars/442a6bf555914893e9891c11519de94f?style=flat-square&label=%E2%AD%90)

## Personal knowledge apps

Local or self-hosted apps for notes, outlines and personal wikis. Obsidian itself is not open source, so it is not listed; some tools below can still work with an Obsidian vault.

- [AFFiNE](https://github.com/toeverything/AFFiNE) - Workspace that combines documents, whiteboards and databases. GitHub reports no standard SPDX licence: most of the client is MIT, while packages under packages/backend and packages/common/native use the AFFiNE Enterprise Edition licence. ![Stars](https://img.shields.io/github/stars/toeverything/AFFiNE?style=flat-square&label=%E2%AD%90)
- [Anytype](https://github.com/anyproto/anytype-ts) - Official desktop client for Anytype, a local-first, peer-to-peer knowledge app for pages, tasks and databases. Licensed under the Any Source Available License 1.0, which is not an OSI licence. ![Stars](https://img.shields.io/github/stars/anyproto/anytype-ts?style=flat-square&label=%E2%AD%90)
- [AppFlowy](https://github.com/AppFlowy-IO/AppFlowy) - Open-source workspace for notes, tasks and databases, written in Flutter and designed to be self-hosted. ![Stars](https://img.shields.io/github/stars/AppFlowy-IO/AppFlowy?style=flat-square&label=%E2%AD%90)
- [Foam](https://github.com/foambubble/foam) - Personal knowledge-management extension for VS Code, built on markdown and Git. GitHub reports no standard SPDX licence; the LICENSE file in the tree is MIT. ![Stars](https://img.shields.io/github/stars/foambubble/foam?style=flat-square&label=%E2%AD%90)
- [Joplin](https://github.com/laurent22/joplin) - Markdown note-taking app with notebooks, a web clipper and optional self-hosted sync. GitHub reports no standard SPDX licence; the LICENSE file in the tree is MIT. The desktop app can also expose an MCP server. ![Stars](https://img.shields.io/github/stars/laurent22/joplin?style=flat-square&label=%E2%AD%90)
- [Logseq](https://github.com/logseq/logseq) - Outliner and knowledge-graph app that stores notes as local markdown or Org files. The official app also includes an MCP server. ![Stars](https://img.shields.io/github/stars/logseq/logseq?style=flat-square&label=%E2%AD%90)
- [Notesnook](https://github.com/streetwriters/notesnook) - End-to-end encrypted note-taking app with a fully open-source client and server. ![Stars](https://img.shields.io/github/stars/streetwriters/notesnook?style=flat-square&label=%E2%AD%90)
- [org-roam](https://github.com/org-roam/org-roam) - A Roam-like knowledge-graph extension for Emacs, built on Org mode. This snapshot last saw a push on 2026-04-25. ![Stars](https://img.shields.io/github/stars/org-roam/org-roam?style=flat-square&label=%E2%AD%90)
- [Outline](https://github.com/outline/outline) - Team knowledge base and wiki that is markdown compatible and self-hostable. The repository is under Business Source License 1.1, which is not an OSI licence. ![Stars](https://img.shields.io/github/stars/outline/outline?style=flat-square&label=%E2%AD%90)
- [QOwnNotes](https://github.com/pbek/QOwnNotes) - Plain-text markdown notepad and to-do manager that can optionally work with Nextcloud or ownCloud notes. ![Stars](https://img.shields.io/github/stars/pbek/QOwnNotes?style=flat-square&label=%E2%AD%90)
- [SilverBullet](https://github.com/silverbulletmd/silverbullet) - Self-hosted, markdown-based personal knowledge system, extensible with Lua, that runs in the browser. ![Stars](https://img.shields.io/github/stars/silverbulletmd/silverbullet?style=flat-square&label=%E2%AD%90)
- [SiYuan](https://github.com/siyuan-note/siyuan) - Self-hosted, local-first personal knowledge workspace with block-based notes and a graph view. ![Stars](https://img.shields.io/github/stars/siyuan-note/siyuan?style=flat-square&label=%E2%AD%90)
- [Standard Notes](https://github.com/standardnotes/app) - End-to-end encrypted note and file app. The official client is AGPL-3.0. ![Stars](https://img.shields.io/github/stars/standardnotes/app?style=flat-square&label=%E2%AD%90)
- [TiddlyWiki](https://github.com/TiddlyWiki/TiddlyWiki5) - A self-contained JavaScript wiki that can run in the browser or under Node.js. GitHub reports no standard SPDX licence; package.json and the contributing guide describe it as a BSD licence. ![Stars](https://img.shields.io/github/stars/TiddlyWiki/TiddlyWiki5?style=flat-square&label=%E2%AD%90)
- [Trilium](https://github.com/TriliumNext/Trilium) - Hierarchical personal knowledge-base app for building large, structured note collections. This is the TriliumNext continuation of the original Trilium Notes project. ![Stars](https://img.shields.io/github/stars/TriliumNext/Trilium?style=flat-square&label=%E2%AD%90)
- [Zettlr](https://github.com/zettlr/zettlr) - Markdown editor aimed at academic writing and Zettelkasten-style notes. ![Stars](https://img.shields.io/github/stars/zettlr/zettlr?style=flat-square&label=%E2%AD%90)

## LLM memory layers

Libraries and servers that store and retrieve long-term context for language-model agents.

- [Cognee](https://github.com/topoteretes/cognee) - Open-source memory layer that turns data into a knowledge graph agents can retrieve from. ![Stars](https://img.shields.io/github/stars/topoteretes/cognee?style=flat-square&label=%E2%AD%90)
- [Graphiti](https://github.com/getzep/graphiti) - Framework for building and querying real-time, temporally-aware knowledge graphs that agents can use as memory. ![Stars](https://img.shields.io/github/stars/getzep/graphiti?style=flat-square&label=%E2%AD%90)
- [LangMem](https://github.com/langchain-ai/langmem) - Library from the LangChain project for extracting, storing and retrieving long-term agent memories. ![Stars](https://img.shields.io/github/stars/langchain-ai/langmem?style=flat-square&label=%E2%AD%90)
- [Letta](https://github.com/letta-ai/letta) - Platform for stateful agents with a long-term memory system, originally known as MemGPT. ![Stars](https://img.shields.io/github/stars/letta-ai/letta?style=flat-square&label=%E2%AD%90)
- [Mem0](https://github.com/mem0ai/mem0) - Memory layer for AI agents that stores and retrieves long-term context across sessions. ![Stars](https://img.shields.io/github/stars/mem0ai/mem0?style=flat-square&label=%E2%AD%90)
- [Memori](https://github.com/MemoriLabs/Memori) - LLM-agnostic memory layer that turns agent conversations and actions into structured, persistent state. GitHub reports no standard SPDX licence; the LICENSE file in the tree is Apache License 2.0. ![Stars](https://img.shields.io/github/stars/MemoriLabs/Memori?style=flat-square&label=%E2%AD%90)

## RAG over personal notes

Apps that index your notes or documents and answer questions over them, including tools you can run on your own machine.

- [AnythingLLM](https://github.com/Mintplex-Labs/anything-llm) - Self-hosted app for chatting with documents, using local or hosted models and a choice of vector stores. ![Stars](https://img.shields.io/github/stars/Mintplex-Labs/anything-llm?style=flat-square&label=%E2%AD%90)
- [DocsGPT](https://github.com/arc53/DocsGPT) - Open-source app for question-answering over project documentation and other document collections. ![Stars](https://img.shields.io/github/stars/arc53/DocsGPT?style=flat-square&label=%E2%AD%90)
- [Khoj](https://github.com/khoj-ai/khoj) - Self-hosted assistant that can search and chat with personal notes, files and selected online sources. This snapshot last saw a push on 2026-08-02. ![Stars](https://img.shields.io/github/stars/khoj-ai/khoj?style=flat-square&label=%E2%AD%90)
- [Onyx](https://github.com/onyx-dot-app/onyx) - Open-source question-answering and chat over connected document sources, formerly known as Danswer. GitHub reports no standard SPDX licence: content outside ee/ directories is MIT, while ee/ packages use the Onyx Enterprise License. ![Stars](https://img.shields.io/github/stars/onyx-dot-app/onyx?style=flat-square&label=%E2%AD%90)
- [PrivateGPT](https://github.com/zylon-ai/private-gpt) - API for private AI applications on local models, including RAG, tools, MCP and text-to-SQL, designed to work with OpenAI-compatible inference servers. ![Stars](https://img.shields.io/github/stars/zylon-ai/private-gpt?style=flat-square&label=%E2%AD%90)
- [Reor](https://github.com/reorproject/reor) - Desktop app that builds a local, AI-searchable knowledge base from your notes and files. This repository is archived, and this snapshot last saw a push on 2025-05-13. ![Stars](https://img.shields.io/github/stars/reorproject/reor?style=flat-square&label=%E2%AD%90)

## Capture and ingest

Bookmarking, read-it-later, web-archiving and file-conversion tools that feed a personal knowledge base.

- [ArchiveBox](https://github.com/archivebox/ArchiveBox) - Self-hosted web archiving system that saves pages, media and metadata from URLs, bookmarks and browser history. ![Stars](https://img.shields.io/github/stars/archivebox/ArchiveBox?style=flat-square&label=%E2%AD%90)
- [Karakeep](https://github.com/karakeep-app/karakeep) - Self-hosted bookmark and read-it-later app, formerly Hoarder, with automatic tagging and full-text search. ![Stars](https://img.shields.io/github/stars/karakeep-app/karakeep?style=flat-square&label=%E2%AD%90)
- [linkding](https://github.com/sissbruecker/linkding) - Minimal, self-hosted bookmark manager designed to be run with Docker. ![Stars](https://img.shields.io/github/stars/sissbruecker/linkding?style=flat-square&label=%E2%AD%90)
- [MarkItDown](https://github.com/microsoft/markitdown) - Python tool from Microsoft for converting PDFs, Office files, images and other formats to markdown. ![Stars](https://img.shields.io/github/stars/microsoft/markitdown?style=flat-square&label=%E2%AD%90)
- [Omnivore](https://github.com/omnivore-app/omnivore) - Self-hosted read-it-later app with highlighting, labels and plugins for Logseq and Obsidian. The project's hosted cloud service was withdrawn in November 2024, and the repository is now aimed at self-hosting. ![Stars](https://img.shields.io/github/stars/omnivore-app/omnivore?style=flat-square&label=%E2%AD%90)
- [OpenRecall](https://github.com/openrecall/openrecall) - Local timeline of screen activity that you can search, written as an open-source alternative to Windows Recall. This snapshot last saw a push on 2025-09-24. Stale: last push 2025-09-24, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/openrecall/openrecall?style=flat-square&label=%E2%AD%90)
- [Wallabag](https://github.com/wallabag/wallabag) - Self-hosted read-it-later app that saves web articles for offline reading. ![Stars](https://img.shields.io/github/stars/wallabag/wallabag?style=flat-square&label=%E2%AD%90)

## MCP servers for notes

Model Context Protocol servers that expose a notes app, a vault or a memory store to an agent. Joplin and Logseq also ship MCP servers inside their main apps, listed under Personal knowledge apps.

- [Anytype MCP](https://github.com/anyproto/anytype-mcp) - Official MCP server for reading and writing objects in an Anytype workspace. ![Stars](https://img.shields.io/github/stars/anyproto/anytype-mcp?style=flat-square&label=%E2%AD%90)
- [Joplin MCP](https://github.com/alondmnt/joplin-mcp) - Community MCP server that talks to Joplin's local API so an agent can search and edit notes. Joplin also ships a built-in MCP server in the main app, listed under Personal knowledge apps. ![Stars](https://img.shields.io/github/stars/alondmnt/joplin-mcp?style=flat-square&label=%E2%AD%90)
- [Logseq MCP](https://github.com/ergut/mcp-logseq) - Community MCP server that uses Logseq's local HTTP API to read and write graph pages. Logseq also ships an official MCP server in the main app, listed under Personal knowledge apps. ![Stars](https://img.shields.io/github/stars/ergut/mcp-logseq?style=flat-square&label=%E2%AD%90)
- [MCP Memory Service](https://github.com/doobidoo/mcp-memory-service) - Persistent memory MCP server and REST API that stores and retrieves notes for agent pipelines, with a knowledge-graph option. ![Stars](https://img.shields.io/github/stars/doobidoo/mcp-memory-service?style=flat-square&label=%E2%AD%90)
- [MCP reference servers](https://github.com/modelcontextprotocol/servers) - Official collection of reference MCP servers, including a knowledge-graph memory server and a filesystem server. The repository describes them as educational examples, not production-ready services. GitHub reports no standard SPDX licence; the tree describes a transition from MIT to Apache-2.0. ![Stars](https://img.shields.io/github/stars/modelcontextprotocol/servers?style=flat-square&label=%E2%AD%90)
- [Obsidian MCP](https://github.com/newtype-01/obsidian-mcp) - MCP server for reading and writing notes in a local Obsidian vault. This snapshot last saw a push on 2025-08-04. Stale: last push 2025-08-04, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/newtype-01/obsidian-mcp?style=flat-square&label=%E2%AD%90)

## Knowledge graphs

Frameworks that build or query a graph over documents, often used as a retrieval layer for language models. Graphiti, listed under LLM memory layers, is another tool in this area.

- [GraphRAG](https://github.com/microsoft/graphrag) - Modular graph-based retrieval-augmented generation system from Microsoft. ![Stars](https://img.shields.io/github/stars/microsoft/graphrag?style=flat-square&label=%E2%AD%90)
- [HippoRAG](https://github.com/OSU-NLP-Group/HippoRAG) - Research retrieval method, published at NeurIPS 2024, that combines knowledge graphs with RAG. ![Stars](https://img.shields.io/github/stars/OSU-NLP-Group/HippoRAG?style=flat-square&label=%E2%AD%90)
- [KAG](https://github.com/OpenSPG/KAG) - Knowledge-augmented generation framework that builds and reasons over knowledge graphs. This snapshot last saw a push on 2026-01-28. ![Stars](https://img.shields.io/github/stars/OpenSPG/KAG?style=flat-square&label=%E2%AD%90)
- [LightRAG](https://github.com/HKUDS/LightRAG) - Retrieval-augmented generation framework that indexes documents into a graph for multi-hop questions. ![Stars](https://img.shields.io/github/stars/HKUDS/LightRAG?style=flat-square&label=%E2%AD%90)

## Sync and self-hosting

Tools for synchronising or encrypting the files that make up a personal knowledge base, including self-hosted sync servers.

- [Cryptomator](https://github.com/cryptomator/cryptomator) - Client-side encryption for files you sync through a cloud drive, so the provider only sees ciphertext. ![Stars](https://img.shields.io/github/stars/cryptomator/cryptomator?style=flat-square&label=%E2%AD%90)
- [Nextcloud Notes](https://github.com/nextcloud/notes) - Official Nextcloud app for markdown notes, synced with a Nextcloud server. ![Stars](https://img.shields.io/github/stars/nextcloud/notes?style=flat-square&label=%E2%AD%90)
- [Standard Notes Server](https://github.com/standardnotes/server) - Self-hostable syncing server for Standard Notes, so encrypted notes can be synchronised without the hosted service. ![Stars](https://img.shields.io/github/stars/standardnotes/server?style=flat-square&label=%E2%AD%90)
- [Syncthing](https://github.com/syncthing/syncthing) - Continuous peer-to-peer file synchronisation, often used to sync markdown vaults between devices. ![Stars](https://img.shields.io/github/stars/syncthing/syncthing?style=flat-square&label=%E2%AD%90)

## Inspiration

Patterns and helper tools for maintaining a personal wiki or spaced-repetition notes. Karpathy's LLM Wiki gist is listed under Start here.

- [Orbit](https://github.com/andymatuschak/orbit) - Experimental spaced-repetition platform for prompts embedded in written notes and essays. GitHub reports no standard SPDX licence: most of the tree is Apache-2.0, while packages/app and packages/backend are offered under AGPL-3.0 or Business Source License 1.1. This snapshot last saw a push on 2024-10-14. ![Stars](https://img.shields.io/github/stars/andymatuschak/orbit?style=flat-square&label=%E2%AD%90)
- [qmd](https://github.com/tobi/qmd) - Local search engine for markdown files, with BM25, vector search and an MCP server, intended to be run on-device. ![Stars](https://img.shields.io/github/stars/tobi/qmd?style=flat-square&label=%E2%AD%90)

## Related lists

Other lists in the Awesome Craft series:

- [Awesome Craft](https://github.com/EdisonTKPcom/Awesome-Craft) - A curated list of open-source, self-hostable alternatives to popular SaaS tools.
- [Awesome Craft 3DPrinting](https://github.com/EdisonTKPcom/Awesome-Craft-3DPrinting) - A curated list of open-source 3D printing tools, including slicers, firmware, printer hosts, CAD and model tools, mesh repair, printer designs, resin tools and AI print-failure detection.
- [Awesome Craft Agents](https://github.com/EdisonTKPcom/Awesome-Craft-Agents) - A curated list of open-source chat apps, coding agents, self-hosted agent bots, workflow automation and image-generation UIs.
- [Awesome Craft AI](https://github.com/EdisonTKPcom/Awesome-Craft-AI) - A curated list of open-source, self-hostable AI runtimes, servers, Hugging Face libraries and related infrastructure.
- [Awesome Craft AWS](https://github.com/EdisonTKPcom/Awesome-Craft-AWS) - A curated list of open-source tools for Amazon Web Services, including official SDKs and CLIs, infrastructure as code, local emulators, EKS and container tools, serverless frameworks, AI tooling, cost and FinOps utilities, security posture tools and learning material.
- [Awesome Craft Azure](https://github.com/EdisonTKPcom/Awesome-Craft-Azure) - A curated list of open-source Azure tools, including official SDKs and CLIs, Bicep and other infrastructure as code, Functions and Container Apps tooling, local emulators, AKS and cloud-native tools, Azure AI samples, cost and governance, and security posture tools.
- [Awesome Craft Bitcoin](https://github.com/EdisonTKPcom/Awesome-Craft-Bitcoin) - A curated list of open-source Bitcoin full nodes, Lightning implementations, wallets, libraries, explorers, hardware-wallet firmware and self-hosted node operating systems.
- [Awesome Craft BSC](https://github.com/EdisonTKPcom/Awesome-Craft-BSC) - A curated list of verified open-source clients, SDKs, dev tools and protocol code for BNB Smart Chain and opBNB.
- [Awesome Craft Canva](https://github.com/EdisonTKPcom/Awesome-Craft-Canva) - A curated list of open-source tools in the Canva ecosystem, including official Apps SDK and Connect API starter kits, Canva CLI and n8n tooling, agent skills and MCP clients, community Connect API integrations, and open-source design editors, canvas libraries and programmatic graphics tools.
- [Awesome Craft ClickUp](https://github.com/EdisonTKPcom/Awesome-Craft-ClickUp) - A curated list of open-source ClickUp tools, including API clients, CLIs, MCP servers and self-hosted project-management alternatives.
- [Awesome Craft CodeGen](https://github.com/EdisonTKPcom/Awesome-Craft-CodeGen) - A curated list of open-source code-generation tools, including open code models, DeepSeek models and tooling, coding harnesses, app and UI generators, IDE assistants, review and test generators, local serving, benchmarks and prompt collections.
- [Awesome Craft Copilot](https://github.com/EdisonTKPcom/Awesome-Craft-Copilot) - A curated list of open-source tools for Microsoft 365 Copilot, including the Agents Toolkit, declarative agents, Copilot Studio, Graph connectors, the Agents SDK, samples and prompt libraries.
- [Awesome Craft Creative](https://github.com/EdisonTKPcom/Awesome-Craft-Creative) - A curated list of open-source creative apps, including the storytold Craft App Suite and tools for photo, video, animation, 3D, audio and design.
- [Awesome Craft CUDA](https://github.com/EdisonTKPcom/Awesome-Craft-CUDA) - A curated list of open-source CUDA learning material, kernel libraries, tooling and portability projects.
- [Awesome Craft Cybersecurity](https://github.com/EdisonTKPcom/Awesome-Craft-Cybersecurity) - A curated list of open-source cybersecurity tools, including recon and scanning, web app testing, vulnerability and secrets scanning, SIEM and detection, network monitoring and IDS, cloud and container security, forensics, threat intelligence and AI security.
- [Awesome Craft Databricks](https://github.com/EdisonTKPcom/Awesome-Craft-Databricks) - A curated list of open-source tools in the Databricks ecosystem, including Apache Spark and Delta Lake, Unity Catalog, MLflow, Mosaic training libraries, official SDKs and CLIs, SQL connectors, Terraform and dbt tooling, Databricks Labs utilities, and lakehouse interop projects.
- [Awesome Craft DeepSeek](https://github.com/EdisonTKPcom/Awesome-Craft-DeepSeek) - A curated list of official DeepSeek repositories and open-source harnesses, serving engines, eval tools and fine-tuning stacks that work with DeepSeek models.
- [Awesome Craft DesignSystem](https://github.com/EdisonTKPcom/Awesome-Craft-DesignSystem) - A curated list of open-source design-system tools, including design editors and Figma alternatives, component libraries, company design systems, design tokens, documentation workshops, Figma API and MCP tools, AI design-to-code agents and accessibility linters.
- [Awesome Craft DevOps](https://github.com/EdisonTKPcom/Awesome-Craft-DevOps) - A curated list of open-source, self-hostable alternatives to popular DevOps and hosting SaaS tools.
- [Awesome Craft DNA](https://github.com/EdisonTKPcom/Awesome-Craft-DNA) - A curated list of open-source tools for DNA, genomics and synthetic biology.
- [Awesome Craft Dynamics365](https://github.com/EdisonTKPcom/Awesome-Craft-Dynamics365) - A curated list of open-source tools for Microsoft Dynamics 365, Dataverse and Power Platform, including admin toolboxes, PCF controls, CLI and ALM, SDKs, testing, starter kits and data migration.
- [Awesome Craft Ethereum](https://github.com/EdisonTKPcom/Awesome-Craft-Ethereum) - A curated list of verified open-source Ethereum clients, SDKs, dev frameworks, wallets and security tools.
- [Awesome Craft EV](https://github.com/EdisonTKPcom/Awesome-Craft-EV) - A curated list of open-source software and hardware for electric vehicles and charging.
- [Awesome Craft GCP](https://github.com/EdisonTKPcom/Awesome-Craft-GCP) - A curated list of open-source tools for Google Cloud, including official client libraries, Terraform and Pulumi providers, the Cloud Foundation Toolkit, GKE and container tools, local emulators, Functions Framework and Cloud Run samples, data and BigQuery tools, Vertex AI and MCP tooling, security and FinOps utilities and learning material.
- [Awesome Craft Gemini](https://github.com/EdisonTKPcom/Awesome-Craft-Gemini) - A curated list of open-source tools around Google Gemini and NotebookLM, including official CLIs and SDKs, cookbooks, the Agent Development Kit, NotebookLM alternatives, podcast generators and unofficial NotebookLM tooling.
- [Awesome Craft GitHub](https://github.com/EdisonTKPcom/Awesome-Craft-GitHub) - A curated list of open-source tools for GitHub and GitHub Copilot, including the gh CLI and extensions, GitHub Actions, Octokit SDKs, the GitHub MCP server, Copilot SDK and CLI, prompt collections, Copilot alternatives, Probot apps, self-hosted runners and GitHub Pages tooling.
- [Awesome Craft GTA6](https://github.com/EdisonTKPcom/Awesome-Craft-GTA6) - A curated list of open-source tools around Grand Theft Auto, centred on the GTA V and RAGE-engine ecosystem that later GTA VI PC tooling may build on, including script hooks and SDKs, FiveM and roleplay frameworks, RAGE asset tools, map and data projects, loaders and learning material.
- [Awesome Craft Hardware](https://github.com/EdisonTKPcom/Awesome-Craft-Hardware) - A curated list of open-source tools for PCB, FPGA, ASIC and chip design.
- [Awesome Craft HomeRobot](https://github.com/EdisonTKPcom/Awesome-Craft-HomeRobot) - A curated list of open-source home robots, centred on robot vacuums, including open vacuum builds, cloud-free firmware and local control for vacuums you own, Home Assistant integrations and map cards, ROS 2 home navigation, mobile manipulators and lawn-mower robots.
- [Awesome Craft Hyperliquid](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperliquid) - A curated list of verified open-source SDKs, node tools, analytics and community libraries for the Hyperliquid ecosystem.
- [Awesome Craft Hyperloop](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperloop) - A curated list of open-source hyperloop student-pod software, control and BMS firmware, levitation and propulsion models, and related simulation tools.
- [Awesome Craft ImageGen](https://github.com/EdisonTKPcom/Awesome-Craft-ImageGen) - A curated list of open-source image generation tools, including open models, local UIs, libraries, LoRA trainers, ControlNet and editing, upscaling, ComfyUI node packs, and serving and acceleration.
- [Awesome Craft Jarvis](https://github.com/EdisonTKPcom/Awesome-Craft-Jarvis) - A curated list of open-source tools to run a personal JARVIS-style AI assistant locally, including dashboards, agent runtimes, voice, MCP connections and memory.
- [Awesome Craft macOS](https://github.com/EdisonTKPcom/Awesome-Craft-macOS) - A curated list of open-source macOS apps and tools, including window managers, menu bar utilities, launchers, package managers, terminals, system utilities, media tools, virtualization, Swift development and privacy tools.
- [Awesome Craft Malaysia](https://github.com/EdisonTKPcom/Awesome-Craft-Malaysia) - A curated list of open-source tools useful to Malaysian SMEs, with verified MyInvois support called out separately.
- [Awesome Craft Mars](https://github.com/EdisonTKPcom/Awesome-Craft-Mars) - A curated list of open-source tools and open data for Mars missions and settlement planning.
- [Awesome Craft Microsoft365](https://github.com/EdisonTKPcom/Awesome-Craft-Microsoft365) - A curated list of open-source tools for Microsoft 365, including Microsoft Graph SDKs and CLIs, PnP libraries, SharePoint Framework samples and tools, Teams and Office add-in tooling, Entra and Exchange admin and security-assessment tools, and learning resources.
- [Awesome Craft Monday](https://github.com/EdisonTKPcom/Awesome-Craft-Monday) - A curated list of open-source monday.com tools, including official SDKs and CLIs, the apps framework and examples, MCP servers, integrations, and self-hosted board and project-management alternatives.
- [Awesome Craft Neuralink](https://github.com/EdisonTKPcom/Awesome-Craft-Neuralink) - A curated list of open-source tools adjacent to intracortical brain-computer interfaces, including spike sorting, neural decoding, data standards and open recording hardware.
- [Awesome Craft Neuro](https://github.com/EdisonTKPcom/Awesome-Craft-Neuro) - A curated list of open-source tools for brain-computer interfaces, electrophysiology and neurotechnology.
- [Awesome Craft Notion](https://github.com/EdisonTKPcom/Awesome-Craft-Notion) - A curated list of open-source Notion tools, including official SDKs, MCP servers, exporters, renderers and self-hosted wiki and workspace alternatives.
- [Awesome Craft PersonalFinance](https://github.com/EdisonTKPcom/Awesome-Craft-PersonalFinance) - A curated list of open-source personal-finance tools, including budgeting and money trackers, plain-text and double-entry bookkeeping, investment and portfolio trackers, mortgage and housing calculators, shared expenses, tax helpers and rental management.
- [Awesome Craft QuantumComputing](https://github.com/EdisonTKPcom/Awesome-Craft-QuantumComputing) - A curated list of open-source quantum computing tools, including SDKs, simulators, compilers, error-correction libraries, quantum chemistry packages and learning repositories.
- [Awesome Craft Robotics](https://github.com/EdisonTKPcom/Awesome-Craft-Robotics) - A curated list of open-source robotics software and hardware, including Microduck, Unitree SDKs, open humanoids, arms, simulation and middleware.
- [Awesome Craft Salesforce](https://github.com/EdisonTKPcom/Awesome-Craft-Salesforce) - A curated list of open-source tools for Salesforce development, including CLI and DX tools, Lightning Web Components, Apex frameworks, DevOps and CI, data tools, client libraries and AI integrations.
- [Awesome Craft SAP](https://github.com/EdisonTKPcom/Awesome-Craft-SAP) - A curated list of open-source tools for SAP landscapes, including ABAP tooling, CAP plugins, OpenUI5 and Fiori tools, BTP SDKs, connectors, testing, CI/CD and community samples.
- [Awesome Craft Solana](https://github.com/EdisonTKPcom/Awesome-Craft-Solana) - A curated list of verified open-source Solana clients, SDKs, frameworks, explorers and program libraries.
- [Awesome Craft Space](https://github.com/EdisonTKPcom/Awesome-Craft-Space) - A curated list of open-source tools for spaceflight and rockets, covering orbit simulation, telemetry, launch data and more.
- [Awesome Craft Spark](https://github.com/EdisonTKPcom/Awesome-Craft-Spark) - A curated list of open-source natural-language prompt-to-app builders in the spirit of the retired GitHub Spark, including local and in-browser builders, self-hosted builder platforms, artifact and UI generators, archived legacy generators, and the sandboxes and runtimes they run on.
- [Awesome Craft Starlink](https://github.com/EdisonTKPcom/Awesome-Craft-Starlink) - A curated list of open-source tools for Starlink and other LEO satellite internet systems.
- [Awesome Craft Steam](https://github.com/EdisonTKPcom/Awesome-Craft-Steam) - A curated list of open-source tools around the Steam platform and PC gaming, including Proton and Wine compatibility, Steam Deck and SteamOS, library tools, Steamworks wrappers, the Steam Web API, dedicated servers, workshop modding and overlays.
- [Awesome Craft UFO](https://github.com/EdisonTKPcom/Awesome-Craft-UFO) - A curated list of open-source tools for sky observation and UAP-related data work, including all-sky cameras, meteor and fireball detection, aircraft and satellite identification, and planetarium software.
- [Awesome Craft Video](https://github.com/EdisonTKPcom/Awesome-Craft-Video) - A curated list of open-source video-making tools, including programmatic video, short-video automation, captions, FFmpeg tooling, cutting and assembly, screen recording and motion-graphics runtimes.
- [Awesome Craft VideoGen](https://github.com/EdisonTKPcom/Awesome-Craft-VideoGen) - A curated list of open-source video generation tools, including open text-to-video and image-to-video models, portrait animation, ComfyUI video workflows, video LoRA training, interpolation and upscaling, acceleration and evaluation.
- [Awesome Craft Web3](https://github.com/EdisonTKPcom/Awesome-Craft-Web3) - A curated list of open-source DEX protocol code, self-custody software, indexers, frameworks and Blockchain infrastructure.


## Star history

[![Star History Chart](https://api.star-history.com/chart?repos=EdisonTKPcom/Awesome-Craft-SecondBrain&amp;type=Date)](https://www.star-history.com/#EdisonTKPcom/Awesome-Craft-SecondBrain&Date)

## Contributing

Contributions welcome! Read the [contribution guidelines](contributing.md) first.

<div align="center">

If this list helped you find a tool, give it a ⭐ so others can find it.

</div>
