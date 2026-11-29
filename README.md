# BlackHope · Integrity Harness

**Mechanical OS-level safety, token forensics, and cross-host governance for autonomous AI coding agents** (`Claude Code`, `Codex CLI`, `Cursor`, `Gemini CLI`, `Antigravity`).

Prompt-only guardrails fail in long autonomous sessions. Real safety belongs at the OS process-tree, ACL, firewall, and cryptographic witness layer — across both **Windows (`pwsh 7`)** and **Linux**.

---

## Open-Source Stack (MIT · Zero Runtime Dependencies)

| Tool | What It Solves | Install / Links |
| :--- | :--- | :--- |
| **[agent-killswitch](https://github.com/BlackBadHope/agent-killswitch)** | OS process-tree emergency stop that AI agents can trigger (`panic`), but cannot reverse (`resume` walks Win32 / `/proc` / `ps` and refuses LLM ancestors with `exit 3`). Native 5-IDE hooks (`install-hooks --all`) + firewall cutoff. | MIT · Python 3.10+ stdlib · 53 tests |
| **[agent-token-forensics](https://github.com/BlackBadHope/agent-token-forensics)** | Strictly read-only JSONL analyzer that pinpoints exact prompt-cache bust turns, compaction inflection points, and identical tool retry loops burning 30–55% quota. | MIT · Python 3.10+ stdlib · 27 tests |
| **[evidence-gate](https://github.com/BlackBadHope/evidence-gate)** | SHA-256 digest-bound test & monitor verification gates so coding agents stop re-running identical suites on unchanged trees. | MIT · Python 3.10+ stdlib |
| **[integrity-platform](https://github.com/BlackBadHope/integrity-platform)** | Platform 2.0 core: Go daemon (`integrityd`) + Cloudflare Durable Object SQLite Control Plane + Ed25519 JWKS Witness audit trails + zero-vendor-backdoor killswitch. | Go 1.23+ · Cloudflare Workers DO |

---

## Cloud Control Plane & Production Governance Packs

- **Cloud Control Plane (Multi-Host PANIC, Dashboard & Witness API):** [https://integrity.subnet.zp.ua](https://integrity.subnet.zp.ua)
- **1-Click MCP Governance Skill Bundles (Offline Packs & Master Bundle):** [https://www.agensi.io/r/BLACKHOPE](https://www.agensi.io/r/BLACKHOPE)

---

## Channels

- **X / Twitter:** [@BadBlackHope](https://x.com/BadBlackHope)
- **YouTube (Terminal Demos):** [@BadBlackHope](https://www.youtube.com/@BadBlackHope)
- **Dev.to (Engineering Deep-Dives):** [@blackbadhope](https://dev.to/blackbadhope)
- **LinkedIn:** [Ilia Pikalov](https://www.linkedin.com/in/ilia-pikalov-312b73376/)
- **Bluesky:** [@integrityo.bsky.social](https://bsky.app/profile/integrityo.bsky.social)
