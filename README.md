<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/hero-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="docs/assets/hero-light.svg">
    <img src="docs/assets/hero-light.svg" alt="BlackBadHope · Integrity Harness" width="100%">
  </picture>
</p>

<h1 align="center">BlackBadHope · Integrity Harness</h1>
<p align="center"><b>Mechanical OS-level safety, token forensics, cryptographic evidence gates &amp; cross-host governance for AI coding agents.</b></p>

<p align="center">
  <a href="https://integrityharness.dev"><img src="docs/assets/badge-site.svg" alt="Control Plane: integrityharness.dev"></a>
  <img src="docs/assets/badge-repos.svg" alt="Open-Source: 10 public repos">
  <img src="docs/assets/badge-os.svg" alt="Platforms: Windows · Linux · macOS">
  <img src="docs/assets/badge-deps.svg" alt="CLI Tools: Python stdlib · 0 deps">
  <img src="docs/assets/badge-license.svg" alt="License: MIT">
</p>

<p align="center">
  <a href="#ecosystem-map">Ecosystem Map</a> ·
  <a href="#open-source-stack">Open-Source Stack</a> ·
  <a href="#quick-install">Quick Install</a> ·
  <a href="#cloud-control-plane--governance-packs">Cloud Control Plane</a> ·
  <a href="#channels">Channels</a>
</p>

---

**Mechanical OS-level safety, token forensics, and cross-host governance for autonomous AI coding agents** (`Claude Code`, `Codex CLI`, `Cursor`, `Gemini CLI`, `Antigravity`).

Prompt-only guardrails fail in long autonomous sessions. Real safety belongs at the OS process-tree, ACL, firewall, and cryptographic witness layer — across both **Windows (`pwsh 7`)** and **Linux / macOS**.

---

## Ecosystem Map

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/ecosystem-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="docs/assets/ecosystem-light.svg">
    <img src="docs/assets/ecosystem-light.svg" alt="Integrity Harness 10-Repository Ecosystem Architecture Map" width="100%">
  </picture>
</p>

---

## Open-Source Stack

| Repository | What It Solves | Stack & Verified Status |
| :--- | :--- | :--- |
| **[agent-killswitch](https://github.com/BlackBadHope/agent-killswitch)** | OS process-tree emergency stop (`panic` / `resume` blocks LLM ancestors with `exit 3`), vendor-agnostic time-bounded **Break-Glass** (default OFF, `master_panic` wins), fail-closed missing state, native 5-IDE hooks (`install-hooks --all`) + firewall cutoff. | MIT · Python 3.10+ stdlib · `v0.3.4` · 103 tests · `11.19 ms` in-proc p50 · PyPI: `integrity-killswitch` + Official MCP Registry |
| **[agent-token-forensics](https://github.com/BlackBadHope/agent-token-forensics)** | Strictly read-only JSONL analyzer & hardened MCP server (allowlisted roots) pinpointing prompt-cache bust turns, compaction inflections, and identical tool retry loops burning 30–55% quota. | MIT · Python 3.10+ stdlib · `v0.2.1` · 41 tests · `108.7k turns/s` (`92.0 ms` / 10k turns) · PyPI: `agent-token-forensics` + Official MCP Registry |
| **[evidence-gate](https://github.com/BlackBadHope/evidence-gate)** | SHA-256 digest-bound test & monitor verification gates + anti-loop rate-limit FSM so coding agents stop re-running identical suites on unchanged trees. | MIT · Python 3.10+ stdlib · `v0.1.3` · 36 tests (35 passed, 1 skipped) · `34.2×` in-proc / `4.04×` CLI cache speedup · PyPI: `integrity-evidence-gate` |
| **[integrity-web-gate](https://github.com/BlackBadHope/integrity-web-gate)** | Safe 3-tier web driver & execution firewall MCP (`allow_writes=False` default), fuzzer-hardened (`1,826 → 0` B3 findings across `PathJail`, `SecretScrubber` & SSRF), 9 MCP tools, 25 declarative recipes & transactional rollback. | MIT · Python 3.10+ stdlib · `v0.2.1` · 45 tests · `9.14 ms` p50 / `790.7 req/s` / `-81.9%` tokens / `4.1×` vs Playwright · PyPI: `integrity-web-gate` |
| **[agent-governance-suite](https://github.com/BlackBadHope/agent-governance-suite)** | Deterministic policy compiler, `decide()` governance engine (`0.85 µs/eval`, `1.18M evals/s`), manifest verifier (`6.14 ms`) & atomic multi-agent lock barrier. | MIT · Python 3.10+ stdlib · `v0.2.0` · 28 tests · Install via `git+https://...` |
| **[integrity-platform](https://github.com/BlackBadHope/integrity-platform)** | Platform 2.0 core: hardened Go daemon (`integrityd`: `4.25 µs` allow / `1.55 µs` secret scan / `34.98 µs` Ed25519 verify) + Cloudflare Durable Object SQLite (`500` heartbeats in `34.03 ms`) + Ed25519 JWKS Witness. | MIT · Go 1.23+ · Cloudflare Workers DO · `v2.0.0-alpha.1` · 37 tests (23 Go + 14 Node) |
| **[neon-studio](https://github.com/BlackBadHope/neon-studio)** | 100% Google ToS-compliant fail-closed local Gemini coding harness (**Official Gemini API**, **Official CLI**, **HITL Copy-Paste Bridge**) with Unified SQLite WAL (`42.0 µs` / `14.5k/s`), CAS Diff Rewind (`0.206 ms`), HUD clamp (`576 µs`), and Secret Scrubber (`4.28 MB/s`). | MIT · Python 3.10+ stdlib (0 core deps) · `v0.5.0` · 98 tests · Install via `git+https://...` |
| **[swarm-consensus-kit](https://github.com/BlackBadHope/swarm-consensus-kit)** | Zero-dependency orthogonal multi-agent consensus scoring (`17.68 µs/eval`, `56.6k evals/s`) & per-swarm packet isolation/compaction (`24.6 µs/op`, `40.7k ops/s`) primitives for swarm verification gates. | MIT · Python 3.10+ stdlib · `v0.2.0` · 30 tests · Install via `git+https://...` |
| **[uroboros-audit-kit](https://github.com/BlackBadHope/uroboros-audit-kit)** | Static/corridor T0 security & integrity audit primitives: route lint (`9.73 µs/route`, `102.8k/s`), pedigree blast-radius (`1.28 µs`), linear-time secret redactor (`4.71 MB/s`) & cross-platform UTF-8 safety. | MIT · Python 3.10+ stdlib · `v0.1.1` · 20 tests · Install via `git+https://...` |
| **[integrity-landing](https://github.com/BlackBadHope/integrity-landing)** | Global Cloudflare Pages UI (`integrityharness.dev`), Edge Control Plane API (Fleet PANIC, Cloud Witness, Creem licensing, **7-platform Zero-LLM Bot Radar v2.3** for X/Bluesky/GitHub/Dev Forums/Habr + 643-account Prototype Index) & Platform 2.0 Strangler Proxy. | MIT · Cloudflare Pages + Functions · 73 passing (65/66 JS + 8 Py) |

### Verified Benchmark Arena (2026-12-06 · 9 Benchmarked Repos · 437 Passed / 0 Failed)

Zero-mock local benchmarks on Windows 11 Pro (`x86_64`, Intel Core i5-12600K, Python 3.12.10, Go 1.27.4, Node v24.18.0):

| Repository | Tests | Verified Arena Metrics (`2026-12-06`) |
| :--- | :---: | :--- |
| **integrity-platform** | `37/37` | Policy allow `4.25 µs` (`235k/s`) · secret scan `1.55 µs` (`644k/s`) · Ed25519 verify `34.98 µs` (`0 B/op`) · 500 DO heartbeats `34.03 ms` |
| **agent-killswitch** | `103/103` | In-proc `check_or_refuse()` p50 `11.19 ms` (`87.6 ops/s`) · CLI subprocess p50 `136.54 ms` |
| **agent-token-forensics** | `41/41` | 10,000-turn 4-schema JSONL (`2.13 MB`) in `92.0 ms` (`108,691 turns/s`) |
| **evidence-gate** | `35/35` *(1 skip)* | Warm SHA-256 cache hit: `11.29 ms` in-proc (`34.2×` speedup) · `120.24 ms` CLI (`4.04×` speedup) |
| **agent-governance-suite** | `28/28` | `decide()` `0.85 µs/eval` (`1.18M evals/s`) · compile `20.98 ms` · verify `6.14 ms` · 5-way lock race `1 win / 4 deny` |
| **integrity-web-gate** | `45/45` | Tier-1 p50 `9.14 ms` / avg `11.05 ms` · Async Fleet `790.7 req/s` · `-81.9%` tokens · `4.1×` faster than Playwright warm |
| **neon-studio** | `98/98` | SQLite WAL write `42.0 µs` (`14.5k/s`) · CAS rewind `0.206 ms` · HUD clamp `576 µs` · scrubber `4.28 MB/s` |
| **swarm-consensus-kit** | `30/30` | Consensus `17.68 µs/eval` (`56,558 evals/s`) · packet isolation/compaction `24.6 µs/op` (`40,658 ops/s`) |
| **uroboros-audit-kit** | `20/20` | Route audit `9.73 µs/route` (`102,757/s`) · pedigree blast-radius `1.28 µs` · redactor `4.71 MB/s` |

### Verified Local Hook Performance (Dec 2026 · 25 Optimization Waves)

Same-host before/after benchmarks against reconstructed pre-Wave-1 preimages (zero mocks, `166/166` tests PASS in `5.46s`, `0` security regressions; `S_ISLNK`, `O_NOFOLLOW`, `allow_nan=False`, and atomic `fsync` preserved):

- **PreToolUse E2E subprocess p50:** `177.20 → 85.10 ms` (`-52.0%`, `2.08×`)
- **Hook cold import:** `154.55 → 45.07 ms` (`-70.8%`, `3.43×`)
- **Secret scanner:** `0.867 → 0.051 ms` (`-94.1%`, `17.01×`)
- **Fast file SHA-256 check:** `0.321 → 0.027 ms` (`-91.6%`, `11.96×`)
- **120-file state GC:** `7.849 → 0.642 ms` (`-91.8%`, `12.23×`)

---

## Quick Install

Install the four zero-dependency MIT Python guardrails live on PyPI:

```bash
pip install integrity-killswitch agent-token-forensics integrity-evidence-gate integrity-web-gate
```

Install `neon-studio`, `agent-governance-suite`, `swarm-consensus-kit`, and `uroboros-audit-kit` directly from GitHub:

```bash
pip install git+https://github.com/BlackBadHope/neon-studio.git
pip install git+https://github.com/BlackBadHope/agent-governance-suite.git
pip install git+https://github.com/BlackBadHope/swarm-consensus-kit.git
pip install git+https://github.com/BlackBadHope/uroboros-audit-kit.git
```

> [!NOTE]
> Always use the exact scoped PyPI package names **`integrity-killswitch`**, **`agent-token-forensics`**, **`integrity-evidence-gate`**, and **`integrity-web-gate`** (and `git+https://...` for `neon-studio` and the governance/audit kits — never unscoped third-party PyPI names).

---

## Cloud Control Plane & Governance Packs

- **Cloud Control Plane (Multi-Host PANIC, Dashboard & Witness API):** [https://integrityharness.dev](https://integrityharness.dev)
- **1-Click MCP Governance Skill Bundles (Offline Packs & Master Bundle):** [https://www.agensi.io/r/BLACKHOPE](https://www.agensi.io/r/BLACKHOPE)

---

## Channels

- **X / Twitter:** [@BadBlackHope](https://x.com/BadBlackHope)
- **YouTube (Terminal Demos):** [@BadBlackHope](https://www.youtube.com/@BadBlackHope)
- **Dev.to (Engineering Deep-Dives):** [@blackbadhope](https://dev.to/blackbadhope)
- **LinkedIn:** [Ilia Pikalov](https://www.linkedin.com/in/ilia-pikalov-312b73376/)

---

*Independent Open-Source Project: Integrity Harness is maintained independently by BlackBadHope under the MIT License and is not affiliated with, endorsed by, or sponsored by Google, Anthropic, OpenAI, Cloudflare, Cursor, or any other third-party vendor. All third-party product names and trademarks remain the property of their respective owners.*
