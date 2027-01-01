# Ilia Pikalov (`@BlackBadHope`)

I'm a solo systems and AI infrastructure engineer (GitHub account since July 2019). I build and run deterministic, fail-closed tooling for autonomous coding agents — external verification gates, PR churn forensics, zero-dependency ML runtimes, and multi-agent telemetry.

In late 2026 I started extracting and open-sourcing standalone, zero-dependency components from my private production automation stack. Every repository below runs locally without cloud lock-in or vendor API keys unless explicitly noted.

[LinkedIn](https://www.linkedin.com/in/ilia-pikalov-312b73376) · [X `@BadBlackHope`](https://x.com/BadBlackHope) · [HuggingFace `BlackHope`](https://huggingface.co/datasets/BlackHope/agentops-10d)

---

## Core Open-Source & Research Repositories

| Repository | What I Built | Stack / License |
| --- | --- | --- |
| [**integrity-suite**](https://github.com/BlackBadHope/integrity-suite) | **Local execution guardrails & MCP safety kernel for coding agents** — append-only SQLite WAL (`BEFORE UPDATE`/`DELETE` triggers), cross-platform Path Jail, `fcntl`/`msvcrt` peer write locks, AST Goodhart test-cheat detector, Zero-Echo secret scanner, and `<2 s` offline self-proof (`integrity demo`). | Python ≥3.10 · 0 deps · Apache-2.0 |
| [**zml1**](https://github.com/BlackBadHope/zml1) | **172-line pure Python 3.12+ stdlib ONNX-DAG runtime** (`math.sumprod` + `math.erf`, `0 MiB` VRAM, zero NumPy/Torch/ORT at runtime, `3.85×` faster cold start vs ONNX Runtime `1.32.0`, `max_abs_diff = 3e-7`). | Python ≥3.12 · 0 deps · MIT |
| [**integrity-harness**](https://github.com/BlackBadHope/integrity-harness) | Zero-dependency control and verification plane (`waveproof`) for stateless K-way LLM worker waves, byte-exact KV prefix invariance, and anti-test-tampering `LIVE_PROOF` stdio MCP receipts. | Python ≥3.11 · 0 deps · Apache-2.0 |
| [**agentops-10d**](https://github.com/BlackBadHope/agentops-10d) | **10 days of real production multi-agent swarm telemetry** (`30,918` rows, `LEAKS=0`, Zenodo DOI `10.5281/zenodo.25316448`): `77.6%–80.1%` queue-wall bottleneck, 433 blind Red-Team waves, 2×2 MCP ablation, and 21,711 zero-VRAM guardrail events. | Python · Dataset · CC-BY-4.0 / Apache-2.0 |
| [**cloud-stateless-worker-waves**](https://github.com/BlackBadHope/cloud-stateless-worker-waves) | *The Missing Middle of Agentic Compute* (Working Systems Paper v5.1): LaTeX paper plus `<2 s` deterministic stdlib simulator for elastic cloud-side stateless worker waves (`:streamFanoutWave`, `4.93×–7.19×` modeled TPU-slice-second cut). | Python ≥3.12 · 0 deps · LaTeX |
| [**prburn**](https://github.com/BlackBadHope/prburn) | Client-side AI-PR slop, 48h hunk-thrash, and CI burn forensic workbench ([prburn.pages.dev](https://prburn.pages.dev)) with an 800-PR empirical benchmark across 8 flagship AI-coding repos. | Vanilla ESM · 0 deps · MIT |
| [**causal-damper**](https://github.com/BlackBadHope/causal-damper) | Read-only GitHub PR forensics CLI measuring AI-agent PR abandonment, hunk thrashing, bot reverts, and unreviewed merges. | Node ≥20 · 0 deps · MIT |

---

## Published PyPI Packages

| Package | Live Version | Install | Focus |
| --- | --- | --- | --- |
| [`integrity-harness`](https://pypi.org/project/integrity-harness/) | `1.0.2` | `pip install integrity-harness` | `waveproof` verification plane + stdio MCP server (Apache-2.0) |
| [`integrity-web-gate`](https://pypi.org/project/integrity-web-gate/) | `1.4.6` | `pip install integrity-web-gate` | 3-tier web driver & transitive taint-firewall MCP (MIT) |
| [`integrity-killswitch`](https://pypi.org/project/integrity-killswitch/) | `0.3.4` | `pip install integrity-killswitch` | OS process-tree killswitch & out-of-band circuit breaker (MIT) |
| [`agent-token-forensics`](https://pypi.org/project/agent-token-forensics/) | `0.2.1` | `pip install agent-token-forensics` | Offline JSONL token & prompt-cache burn forensics CLI (MIT) |
| [`integrity-evidence-gate`](https://pypi.org/project/integrity-evidence-gate/) | `0.1.3` | `pip install integrity-evidence-gate` | SHA-256 digest-bound test execution cache & gate (MIT) |

---

## Verify Locally in 10 Seconds

```bash
# 1. Local execution guardrails offline hostile self-proof (~1.8s, 0 deps, 0 API keys)
git clone https://github.com/BlackBadHope/integrity-suite && cd integrity-suite && pip install -e . && integrity demo

# 2. Zero-dependency 172-line stdlib ONNX runtime (runs under python -S with zero site-packages)
git clone https://github.com/BlackBadHope/zml1 && cd zml1 && python -S tests/test_zml1.py

# 3. Zero-cost local WaveProof replay (real unittest subprocesses, SHA-256 receipts)
pip install integrity-harness && waveproof --replay --k 10 --export-receipt receipt.json

# 4. Verify AgentOps-10D schemas, SHA-256 manifest, and LEAKS=0 offline
git clone https://github.com/BlackBadHope/agentops-10d && cd agentops-10d && python scripts/verify_dataset.py --skip-ner-offline-only
```

---

## Other Projects & Contact

- **Gateway & Orchestration:** [`open-mcp-bucket`](https://github.com/BlackBadHope/open-mcp-bucket) — self-hosted MCP gateway and multi-vendor worker-pool orchestrator with read/write lease isolation and deterministic verification gates (Apache-2.0).
- **Commercial Site (Separate):** I also maintain a separate commercial team offering at [integrityharness.dev](https://integrityharness.dev) (source in [`integrity-landing`](https://github.com/BlackBadHope/integrity-landing)); all core libraries, datasets, and research artifacts above stay free and local-first.
- **Work / Collaboration:** I work independently on deterministic agent runtimes, evaluation harnesses, and low-dependency ML inference. If you're building similar infrastructure and want to talk, feel free to reach out on [LinkedIn](https://www.linkedin.com/in/ilia-pikalov-312b73376) or X (`@BadBlackHope`).
