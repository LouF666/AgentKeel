<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/banner-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/banner-light.svg">
    <img alt="AgentKeel" src="./assets/banner-light.svg" width="760">
  </picture>
</p>

<p align="center">
  <strong>English</strong>
  &nbsp;·&nbsp;
  <a href="./README.zh-CN.md">简体中文</a>
  &nbsp;·&nbsp;
  <a href="./提示词速查-一页通.md">Command Cheat Sheet</a>
  &nbsp;·&nbsp;
  <a href="./纯净版通用模板/">Project Template</a>
  &nbsp;·&nbsp;
  <a href="./纯净版通用模板/07-技术沉淀/脚本/体检.py">Health Check</a>
</p>

<p align="center">
  <a href="./LICENSE"><img src="https://img.shields.io/badge/license-MIT-8b949e?style=flat-square&labelColor=161b22" alt="MIT License"></a>
  <img src="https://img.shields.io/badge/agents-Claude%20Code%20%7C%20Codex%20%7C%20Antigravity-2563eb?style=flat-square&labelColor=161b22" alt="Supported Agents">
  <img src="https://img.shields.io/badge/commands-42%20protocols-0ea5e9?style=flat-square&labelColor=161b22" alt="42 Commands">
  <img src="https://img.shields.io/badge/health%20check-Python%20stdlib-10b981?style=flat-square&labelColor=161b22" alt="Python stdlib">
</p>

<br/>

<h3 align="center">Swap Claude Code, Codex, or Antigravity anytime — your project keel never moves.</h3>
<p align="center">
  A cross-agent project skeleton, 42 high-leverage command protocols, shared single-source memory, and a stdlib Python health checker built to prevent long-session drift, duplicated rules, and silent doc rot.
</p>

<br/>

> [!NOTE]
> The template files, command protocols, and starter memory cards inside [`纯净版通用模板/`](纯净版通用模板/) are authored in **Simplified Chinese** for frontier models operating in Chinese-first workflows. The architecture, single-source routing pattern, and automated health check work seamlessly with any language or model.

---

## Why AgentKeel?

Frontier coding agents break down in predictable ways once a project runs past a few days:

- **Fragmented entry files:** Claude Code reads `CLAUDE.md`, Codex / Cursor read `AGENTS.md`, and Antigravity / Gemini CLI read `GEMINI.md`. Copying rules across all three guarantees drift.
- **Role confusion:** Subagents spawned inside a repo accidentally read the orchestrator's handbook and overstep their boundaries.
- **Over-specified prompts:** Long procedural checklists suffocate strong models instead of anchoring goals and falsifiable acceptance criteria.
- **Unenforced prose:** Markdown rules decay silently after context compactions unless verified mechanically.

**AgentKeel** fixes all four with a thin-router architecture, compressed intent protocols, and an automated audit script.

---

## Architecture

```mermaid
flowchart LR
    subgraph Entries["Thin Entry Routers (10 lines each)"]
        C["CLAUDE.md (Claude Code)"]
        A["AGENTS.md (Codex / Cursor)"]
        G["GEMINI.md (Antigravity / Gemini)"]
    end

    R{"Role Check"}

    C --> R
    A --> R
    G --> R

    R -->|"Direct user session (Orchestrator)"| B["大脑须知.md (Orchestrator Handbook)"]
    R -->|"Dispatched task / subagent (Worker)"| E["执行规矩.md (Worker Guardrails)"]

    B --> K["知识树.md (Knowledge Tree + 4 Switches)"]
    B --> M["08-记忆/MEMORY.md (Single Shared Memory)"]
    B --> P["口令协议.md (42 Command Protocols)"]
    E --> K

    V["07-技术沉淀/脚本/体检.py (Automated Check)"] -. "Verifies links, tree, ledger, commands & git" .-> K
    V -.-> M
    V -.-> P
```

### Key Pillars

| Pillar | What It Solves | Entry Point |
|---|---|---|
| **Single Source of Truth + Thin Routers** | One authoritative handbook per role (`大脑须知.md` for orchestrators, `执行规矩.md` for workers). All three tool entries stay ~10 lines and detect role before loading anything. | [`CLAUDE.md`](纯净版通用模板/CLAUDE.md) · [`AGENTS.md`](纯净版通用模板/AGENTS.md) · [`GEMINI.md`](纯净版通用模板/GEMINI.md) |
| **42 Compressed Command Protocols** | Four-character intent triggers (`反向采访`, `先定结构`, `单点攻坚`, `对抗挑刺`, `狂想破局`, `文档消融`, etc.) anchor goals and verification criteria without micromanaging strong models. Chainable in order. | [`提示词速查-一页通.md`](提示词速查-一页通.md) · [`口令协议.md`](纯净版通用模板/口令协议.md) |
| **Single Shared Memory** | One `08-记忆/MEMORY.md` shared across Claude Code (via `autoMemoryDirectory` in `.claude/settings.local.json`), Codex, and Antigravity. Zero dual-copy drift. | [`08-记忆/MEMORY.md`](纯净版通用模板/08-记忆/MEMORY.md) |
| **Machine-Checked Guardrails** | A read-only stdlib Python script verifies 7 structural invariants (broken paths, orphaned files, rule ledger keywords, command sync, status sheet cap, `.env` safety, memory pointer) plus remaining placeholders. | [`07-技术沉淀/脚本/体检.py`](纯净版通用模板/07-技术沉淀/脚本/体检.py) |
| **Project Card (4 Switches)** | Declare `Code`, `Live Environment`, `Workers`, and `Git` at the top of `知识树.md`. Non-code projects (writing, design, research) and solo sessions automatically prune inapplicable directories and rules. | [`知识树.md`](纯净版通用模板/知识树.md) |

---

## Multi-Tool Compatibility

| Tool / Workflow | Auto-Loaded Entry | Setup in Target Project |
|---|---|---|
| **Claude Code** | `CLAUDE.md` → `大脑须知.md` + `08-记忆/MEMORY.md` | Copy the template and send `搭好骨架`. It configures `.claude/settings.local.json` (`autoMemoryDirectory`) to point directly to `08-记忆/`. |
| **Codex** | `AGENTS.md` → routes to `大脑须知.md` or `执行规矩.md` by role | Works out of the box from the project root and reads `08-记忆/MEMORY.md` directly. |
| **Antigravity / Gemini CLI** | `GEMINI.md` → `大脑须知.md` + `08-记忆/MEMORY.md` | Works out of the box from the project root and pairs cleanly with native subagents. |
| **Orchestrator + Parallel Workers** | Orchestrator reads `大脑须知.md`; workers read `执行规矩.md` | Fully decoupled from any specific task runner or swarm tool; works with native subagents or external boards. |

---

## Quick Start

### 1. New Project

```bash
# Clone AgentKeel
git clone https://github.com/LouF666/AgentKeel.git

# Copy the entire template (including dotfiles) into your new project root
cp -a AgentKeel/纯净版通用模板/. /path/to/your-project/
```

Open `/path/to/your-project` in Claude Code, Codex, or Antigravity and send:

```text
搭好骨架
```

The agent executes the 6-step bootstrap flow in [`口令协议.md`](纯净版通用模板/口令协议.md): fills the Project Card, prunes unused branches based on the 4 switches, fills confirmed context, links Claude's `autoMemoryDirectory` (if applicable), and runs the health check until clean.

### 2. Existing Repository

Do **not** overwrite existing root files blindly. Point your agent to the template folder and send `搭好骨架` — it appends `.gitignore` rules safely, migrates existing project conventions into `现行标准.md`, archives the previous entry file into `09-归档/`, and leaves your source tree untouched.

### 3. Upgrading an Existing Keel

[`知识树.md`](纯净版通用模板/知识树.md) explicitly separates **Generic template files** from **Project-specific files**. When upgrading to a newer version of AgentKeel, overwrite only the files marked Generic, keep all project files intact, and run the health check:

```bash
python3 07-技术沉淀/脚本/体检.py
```

Example output:

```text
体检：/path/to/your-project
· 规矩台账：核了 5 条，还有 0 行是没填的示例
· 口令：42 条
· 还没填的占位 0 处
✓ 过了
```

> [!TIP]
> **Works for non-code projects too.** Set `Code` and `Live Environment` to `没有` (None) in the Project Card. All code-only directories and clauses deactivate automatically, and delivery sign-off uses Section 1 of [`上线验收清单.md`](纯净版通用模板/05-交付与产物/上线验收清单.md).

---

## Command Protocol Preview

AgentKeel ships **42 four-character commands** grouped into 7 lifecycle stages (see the full list in [`提示词速查-一页通.md`](提示词速查-一页通.md)). Commands can be chained in sequence.

<details>
<summary><strong>Click to expand selected commands across all 7 stages</strong></summary>

| Stage | Command | Meaning |
|---|---|---|
| **0 -> 1 Inception** | `反向采访` | Interview me one question at a time on decisions, sources, verification, and stop-boundaries before building |
| | `专家命名` | Replace vague phrasing with real domain terminology, edge cases, and rewritten requirements |
| | `搭好骨架` | Bootstrap the full keel, prune by the 4 switches, wire memory, and pass health check |
| **Resume & Orient** | `读树摸底` | Read the knowledge tree and module map first to build a mental model without editing |
| | `了解现状` | Reconstruct ground truth from live state, git baseline, status sheet, and active jobs |
| | `追溯动机` | Check commits, PRs, and issue history to explain why it was built this way |
| **Design & Planning** | `先定结构` | Compare at least two data shapes and ownership boundaries before writing logic |
| | `原型试水` | Settle open forks via 2–3 throwaway isolated prototypes measured on real data |
| | `狂想破局` | Rethink under extreme goals (100x faster, delete half the codebase, property-test every bug, prove invariants) |
| **Build & Refactor** | `单点攻坚` | Drive one focus item end-to-end: falsifiable criteria -> case matrix -> baseline -> root fix -> full re-eval |
| | `蜂群扫荡` | Split into non-overlapping slices in isolated worktrees, run in parallel, report in one table |
| | `架构防呆` | Audit recurring agent failures and push fixes up the inverted pyramid (architecture > types > lint > tests > prose) |
| **Debug & Verify** | `复现追因` | Suspect state before code; reproduce for real, bisect to root cause, show before/after raw output |
| | `对抗挑刺` | Independent red-team review reporting only defects verified by actual execution |
| | `形式证伪` | Model concurrency, state machines, or invariants exhaustively and replay counterexamples in real code |
| **Release & Distill** | `实物放行` | Walk real user paths end-to-end, verify actual requests and artifacts before shipping |
| | `文档消融` | Audit all agent prose, convert enforceable rules into code/tests/linters, and blind-ablation-prune the rest |
| **Communication** | `决策速报` | Report only material deltas since last check-in and items requiring user sign-off |
| | `清除套话` | Strip filler and hype; keep only concrete mechanisms, facts, and measured numbers |

</details>

---

## Repository Structure

```text
AgentKeel/
├── README.md                               # English documentation (default)
├── README.zh-CN.md                         # Simplified Chinese documentation
├── LICENSE                                 # MIT License
├── 提示词速查-一页通.md                      # One-page cheat sheet (42 commands)
├── assets/                                 # Light / dark SVG banners
└── 纯净版通用模板/                           # Copy-and-go universal template
    ├── CLAUDE.md                           # Thin router for Claude Code
    ├── AGENTS.md                           # Thin router for Codex / Cursor / workers
    ├── GEMINI.md                           # Thin router for Antigravity / Gemini CLI
    ├── 大脑须知.md                          # Single authoritative orchestrator handbook
    ├── 执行规矩.md                          # Single authoritative worker guardrails
    ├── 口令协议.md                          # Abstract specs for all 42 commands
    ├── 提示词速查-一页通.md                  # In-project cheat sheet mirror
    ├── 知识树.md                            # Knowledge index + Project Card (4 switches)
    ├── 现行标准.md                          # Current decisions & acceptance baseline
    ├── 规矩台账.md                          # Machine-verified rule ledger
    ├── 任务总账.md                          # One-page living status & handoff sheet
    ├── .gitignore / .env.example / .worktrees/
    ├── 01-需求与方案/                       # Requirements, architecture & UI specs
    ├── 02-参考源码/                         # Read-only production & external references
    ├── 03-参考资料与素材/                   # Read-only docs, benchmarks & raw assets
    ├── 04-源码/                             # Main trunk working tree
    ├── 05-交付与产物/                       # Release checklists, deliverables & evidence
    ├── 06-派单与巡检/                       # Task templates, boards & ops logs
    ├── 07-技术沉淀/                         # Scripts (体检.py), probes, postmortems & env docs
    ├── 08-记忆/                             # Single shared memory + 5 starter preference cards
    └── 09-归档/                             # Historical archive (never treated as active spec)
```

---

## Credits & Inspiration

Several engineering principles, ablation audit ideas, and workflow patterns in AgentKeel were inspired by the public writing and open-source work of Lauren Tan ([@poteto](https://github.com/poteto)):

- [cursor/plugins (`pstack`)](https://github.com/cursor/plugins/tree/main/pstack)
- [poteto/brainmaxxing](https://github.com/poteto/brainmaxxing)
- [poteto/how](https://github.com/poteto/how)
- [poteto/noodle](https://github.com/poteto/noodle)
- [poteto/verification-skill-example](https://github.com/poteto/verification-skill-example)

AgentKeel distills those ideas together with multi-agent production workflows into an original, self-contained Chinese-first template and command protocol without redistributing upstream source archives. Visit the repositories above for the original upstream materials.

---

## License

Released under the [MIT License](LICENSE). Free to copy, adapt, and use for personal or commercial projects.
