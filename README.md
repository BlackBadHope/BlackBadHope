# Ilia Pikalov — Systems & AI Infrastructure

Building deterministic, fail-closed control planes, execution forensics, and stateless worker-wave architectures for autonomous coding agents.

[integrityharness.dev](https://integrityharness.dev) · [ORCID `0009-0007-3996-827X`](https://orcid.org/0009-0007-3996-827X) · [LinkedIn](https://www.linkedin.com/in/ilia-pikalov-312b73376) · [X `@BadBlackHope`](https://x.com/BadBlackHope)

---

## Active Public Repositories

| Repository | Focus | Stack / License |
| --- | --- | --- |
| [**prburn**](https://github.com/BlackBadHope/prburn) | Live browser-based AI-PR slop, 48h hunk-thrash & CI burn auditor ([prburn.pages.dev](https://prburn.pages.dev)) with 800-PR flagship benchmark, offline JSON mode, and drop-in CI killswitches. | Vanilla ESM · 0 deps · MIT |
| [**causal-damper**](https://github.com/BlackBadHope/causal-damper) | Zero-dep read-only GitHub PR forensics CLI measuring AI-agent PR abandonment, hunk thrashing, bot reverts, and unreviewed merges (includes 300-PR live benchmark). | Node &ge;20 · 0 deps · MIT |
| [**integrity-harness**](https://github.com/BlackBadHope/integrity-harness) | Zero-dependency Control & Verification Plane (`waveproof` v1.0.0) for stateless K-way LLM worker waves, byte-exact KV prefix invariance, `LIVE_PROOF` receipts, and 3-primitive stdio MCP server. | Python &ge;3.11 · 0 deps · Apache-2.0 |
| [**cloud-stateless-worker-waves**](https://github.com/BlackBadHope/cloud-stateless-worker-waves) | *The Missing Middle of Agentic Compute* (Systems Paper v5.1): analytical & simulation suite for elastic cloud-side stateless worker waves (`:streamFanoutWave`), LaTeX + deterministic verifier. | Python &ge;3.12 · LaTeX |
| [**integrity-landing**](https://github.com/BlackBadHope/integrity-landing) | [integrityharness.dev](https://integrityharness.dev) — Verifiable Literate RFC, in-browser WebCrypto Ed25519 receipt verifier, 2048 B capsule gate, `/llms.txt`, strict CSP A+, and Cloudflare Pages Control Plane. | Vanilla JS/CSS · CF Pages |

---

## Published PyPI Packages

| Package | Version | Install | Purpose |
| --- | --- | --- | --- |
| [`integrity-harness`](https://pypi.org/project/integrity-harness/) | `1.0.0` | `pip install integrity-harness` | `waveproof` Control & Verification Plane + stdio MCP server (Apache-2.0) |
| [`integrity-killswitch`](https://pypi.org/project/integrity-killswitch/) | `0.3.4` | `pip install integrity-killswitch` | OS-level process-tree killswitch & out-of-band circuit breaker (MIT) |
| [`integrity-evidence-gate`](https://pypi.org/project/integrity-evidence-gate/) | `0.1.3` | `pip install integrity-evidence-gate` | SHA-256 digest-bound test execution cache & monitor gate (MIT) |
| [`integrity-web-gate`](https://pypi.org/project/integrity-web-gate/) | `0.5.1` | `pip install integrity-web-gate` | Safe 3-tier web driver & transitive `taint=WEB` execution firewall MCP (MIT) |
| [`agent-token-forensics`](https://pypi.org/project/agent-token-forensics/) | `0.2.1` | `pip install agent-token-forensics` | Offline JSONL token & prompt-cache burn forensics for coding agents (MIT) |

---

## Quick Verification

```bash
# 1. Inspect AI-agent PR churn & abandonment on any public GitHub repo (zero deps)
git clone https://github.com/BlackBadHope/causal-damper && cd causal-damper
node analyze_repo.mjs cline/cline --prs 30 --detail 10

# 2. Run zero-cost local WaveProof replay ($0.00, real unittest subprocesses)
pip install integrity-harness && waveproof --replay --k 10 --export-receipt receipt.json
```
