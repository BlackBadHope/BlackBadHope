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
  <img src="docs/assets/badge-repos.svg" alt="Open-Source: 7 public repos">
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
    <img src="docs/assets/ecosystem-light.svg" alt="Integrity Harness 7-Repository Ecosystem Architecture Map" width="100%">
  </picture>
</p>

---

## Open-Source Stack

| Repository | What It Solves | Stack & Verified Status |
| :--- | :--- | :--- |
| **[agent-killswitch](https://github.com/BlackBadHope/agent-killswitch)** | OS process-tree emergency stop (`panic` / `resume` blocks LLM ancestors with `exit 3`), vendor-agnostic time-bounded **Break-Glass** (default OFF, `master_panic` wins), fail-closed missing state, native 5-IDE hooks (`install-hooks --all`) + firewall cutoff. | MIT · Python 3.10+ stdlib · `v0.3.3` · PyPI: `integrity-killswitch` + Official MCP Registry |
| **[agent-token-forensics](https://github.com/BlackBadHope/agent-token-forensics)** | Strictly read-only JSONL analyzer & hardened MCP server (allowlisted roots) pinpointing prompt-cache bust turns, compaction inflections, and identical tool retry loops burning 30–55% quota. | MIT · Python 3.10+ stdlib · `v0.2.0` · PyPI: `agent-token-forensics` + Official MCP Registry |
| **[evidence-gate](https://github.com/BlackBadHope/evidence-gate)** | SHA-256 digest-bound test & monitor verification gates + anti-loop rate-limit FSM so coding agents stop re-running identical suites on unchanged trees. | MIT · Python 3.10+ stdlib · `v0.1.2` · PyPI: `integrity-evidence-gate` |
| **[integrity-web-gate](https://github.com/BlackBadHope/integrity-web-gate)** | Safe 3-tier web driver & execution firewall MCP (`allow_writes=False` default), fuzzer-hardened (`1,826 → 0` B3 findings across `PathJail`, `SecretScrubber` & SSRF), 25 declarative recipes & transactional rollback. | MIT · Python 3.10+ stdlib · `v0.2.0` · Install via `git+https://...` |
| **[integrity-platform](https://github.com/BlackBadHope/integrity-platform)** | Platform 2.0 core: hardened Go daemon (`integrityd` with persistent bounded GO-Token nonce store, HTTPS-pinned JWKS & authenticated `0700` IPC) + Cloudflare Durable Object SQLite + Ed25519 JWKS Witness + zero-vendor-backdoor killswitch. | MIT · Go 1.23+ · Cloudflare Workers DO · `v2.0.0-alpha.2` |
| **[neon-studio](https://github.com/BlackBadHope/neon-studio)** | 100% Google ToS-compliant fail-closed local Gemini coding harness (**Official Gemini API**, **Official CLI**, **HITL Copy-Paste Bridge**) with Unified SQLite WAL store (Prompt Queue, Checkpoints & 1-click CAS Diff Rewind), fail-closed Security HUD clamping, Kahn Swarm Core, secret scrubber, Scoped GO-gates & SHA-256 P0 ledger. | MIT · Python 3.10+ stdlib (0 core deps) · `v0.5.0` · 98/98 pytest · Install via `git+https://...` |
| **[integrity-landing](https://github.com/BlackBadHope/integrity-landing)** | Global Cloudflare Pages UI (`integrityharness.dev`), Edge Control Plane API (Fleet PANIC, Cloud Witness, Creem licensing, **7-platform Zero-LLM Bot Radar v2.3** for X/Bluesky/GitHub/Dev Forums/Habr + 643-account Prototype Index) & Platform 2.0 Strangler Proxy. | MIT · Cloudflare Pages + Functions · 67 tests (59 JS + 8 Py) |

### Verified Local Hook Performance (Dec 2026 · 25 Optimization Waves)

Same-host before/after benchmarks against reconstructed pre-Wave-1 preimages (zero mocks, `166/166` tests PASS in `5.46s`, `0` security regressions; `S_ISLNK`, `O_NOFOLLOW`, `allow_nan=False`, and atomic `fsync` preserved):

- **PreToolUse E2E subprocess p50:** `177.20 → 85.10 ms` (`-52.0%`, `2.08×`)
- **Hook cold import:** `154.55 → 45.07 ms` (`-70.8%`, `3.43×`)
- **Secret scanner:** `0.867 → 0.051 ms` (`-94.1%`, `17.01×`)
- **Fast file SHA-256 check:** `0.321 → 0.027 ms` (`-91.6%`, `11.96×`)
- **120-file state GC:** `7.849 → 0.642 ms` (`-91.8%`, `12.23×`)

---

## Quick Install

Install the three zero-dependency MIT Python guardrails live on PyPI:

```bash
pip install integrity-killswitch agent-token-forensics integrity-evidence-gate
```

Install `integrity-web-gate` and `neon-studio` directly from GitHub:

```bash
pip install git+https://github.com/BlackBadHope/integrity-web-gate.git
pip install git+https://github.com/BlackBadHope/neon-studio.git
```

> [!NOTE]
> Always use the exact scoped PyPI package names **`integrity-killswitch`**, **`agent-token-forensics`**, and **`integrity-evidence-gate`** (and `git+https://...` for `integrity-web-gate` and `neon-studio` — never unscoped third-party PyPI names).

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
- **Bluesky:** [@integrityo.bsky.social](https://bsky.app/profile/integrityo.bsky.social)

---

*Independent Open-Source Project: Integrity Harness is maintained independently by BlackBadHope under the MIT License and is not affiliated with, endorsed by, or sponsored by Google, Anthropic, OpenAI, Cloudflare, Cursor, or any other third-party vendor. All third-party product names and trademarks remain the property of their respective owners.*
