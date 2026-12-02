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
| **[agent-killswitch](https://github.com/BlackBadHope/agent-killswitch)** | OS process-tree emergency stop that AI agents can trigger (`panic`), but cannot reverse (`resume` walks Win32 / `/proc` / `ps` and refuses LLM ancestors with `exit 3`). Native 5-IDE hooks (`install-hooks --all`) + firewall cutoff. | MIT · Python 3.10+ stdlib · `v0.3.1` · 66 tests · PyPI: `integrity-killswitch` |
| **[agent-token-forensics](https://github.com/BlackBadHope/agent-token-forensics)** | Strictly read-only JSONL analyzer that pinpoints exact prompt-cache bust turns, compaction inflection points, and identical tool retry loops burning 30–55% quota. | MIT · Python 3.10+ stdlib · `v0.1.1` · 39 tests · PyPI: `agent-token-forensics` |
| **[evidence-gate](https://github.com/BlackBadHope/evidence-gate)** | SHA-256 digest-bound test & monitor verification gates + anti-loop rate-limit FSM so coding agents stop re-running identical suites on unchanged trees. | MIT · Python 3.10+ stdlib · `v0.1.1` · 35 tests (36 incl. POSIX) · PyPI: `integrity-evidence-gate` |
| **[integrity-web-gate](https://github.com/BlackBadHope/integrity-web-gate)** | Safe 3-tier web driver & execution firewall MCP for AI agents, DevOps workflows, and legacy web UIs. | MIT · Python · MCP |
| **[integrity-platform](https://github.com/BlackBadHope/integrity-platform)** | Platform 2.0 core: Go daemon (`integrityd`) + Cloudflare Durable Object SQLite Control Plane + Ed25519 JWKS Witness audit trails + zero-vendor-backdoor killswitch. | Go 1.23+ · Cloudflare Workers DO · Ed25519 JWKS |
| **[neon-studio](https://github.com/BlackBadHope/neon-studio)** | Fail-closed local Gemini coding harness with atomic CAS patches, secret scrubber, GO-gate enforcement, and 3-stage cross-review. | MIT · `v0.3.0` · Local Gemini API / CLI + optional Web UI |
| **[integrity-landing](https://github.com/BlackBadHope/integrity-landing)** | Global Cloudflare Pages UI (`integrityharness.dev`), Edge Control Plane API (Fleet PANIC, Cloud Witness, Creem licensing) & Platform 2.0 Strangler Proxy. | Cloudflare Pages + Functions · `v1.3.0` · 38 tests (30 JS + 8 Py) |

---

## Quick Install

Install all three zero-dependency MIT Python guardrails in one command:

```bash
pip install integrity-killswitch agent-token-forensics integrity-evidence-gate
```

> [!NOTE]
> Use the exact scoped PyPI package names **`integrity-killswitch`** and **`integrity-evidence-gate`** (never unscoped third-party names).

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
