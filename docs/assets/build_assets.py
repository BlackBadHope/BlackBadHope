#!/usr/bin/env python3
"""Deterministic stdlib SVG asset generator for BlackBadHope GitHub Profile.

Follows the Integrity Technical Monograph design system:
- Exact GitHub-native surfaces (#0d1117 Dark / #ffffff Light)
- Single signature accent: Cobalt Steel (#58a6ff Dark / #0969da Light)
- Concentric border radii (16 -> 12 -> 6)
- Zero eyebrows, zero one-sided accent bars, zero macOS dots, zero external fonts
"""

from __future__ import annotations

from html import escape
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent

SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

THEMES = {
    "dark": {
        "bg_canvas": "#0d1117",
        "bg_surface": "#161b22",
        "bg_tier": "#12171e",
        "bg_elevated": "#1c2128",
        "bg_inset": "#0d1117",
        "border": "#30363d",
        "border_strong": "#484f58",
        "text_primary": "#f0f6fc",
        "text_secondary": "#9198a1",
        "text_muted": "#8b949e",
        "grid_dot": "#21262d",
        "grid_opacity": "0.45",
        "accent": "#58a6ff",
        "accent_fill": "rgba(88,166,255,0.12)",
        "accent_border": "rgba(88,166,255,0.38)",
        "pass_text": "#3fb950",
        "pass_fill": "rgba(63,185,80,0.12)",
        "pass_border": "rgba(63,185,80,0.35)",
    },
    "light": {
        "bg_canvas": "#ffffff",
        "bg_surface": "#f6f8fa",
        "bg_tier": "#f0f3f6",
        "bg_elevated": "#ffffff",
        "bg_inset": "#f6f8fa",
        "border": "#d0d7de",
        "border_strong": "#afb8c1",
        "text_primary": "#1f2328",
        "text_secondary": "#57606a",
        "text_muted": "#57606a",
        "grid_dot": "#e6ebf1",
        "grid_opacity": "0.65",
        "accent": "#0969da",
        "accent_fill": "#ddf4ff",
        "accent_border": "#80ccff",
        "pass_text": "#1a7f37",
        "pass_fill": "#dafbe1",
        "pass_border": "#82e596",
    },
}


def shield_mark(x: int, y: int, t: dict[str, str], size: int = 40) -> str:
    """Clean 1.5px-stroke geometric shield/hexagonal lattice brand mark."""
    cx = x + size / 2
    cy = y + size / 2
    return (
        f'<rect x="{x}" y="{y}" width="{size}" height="{size}" rx="10" '
        f'fill="{t["accent_fill"]}" stroke="{t["accent_border"]}" stroke-width="1"/>'
        f'<path d="M {cx:.1f} {y + 8:.1f} L {x + size - 9:.1f} {y + 13:.1f} '
        f'V {y + 22:.1f} C {x + size - 9:.1f} {y + 28.5:.1f} {cx:.1f} {y + 32.5:.1f} {cx:.1f} {y + 32.5:.1f} '
        f'C {cx:.1f} {y + 32.5:.1f} {x + 9:.1f} {y + 28.5:.1f} {x + 9:.1f} {y + 22:.1f} '
        f'V {y + 13:.1f} Z" fill="none" stroke="{t["accent"]}" stroke-width="1.6" stroke-linejoin="round"/>'
        f'<path d="M {cx - 5:.1f} {cy + 0.5:.1f} L {cx - 1.5:.1f} {cy + 4:.1f} L {cx + 5.5:.1f} {cy - 3.5:.1f}" '
        f'fill="none" stroke="{t["accent"]}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>'
    )


def pill(
    x: int,
    y: int,
    text: str,
    t: dict[str, str],
    *,
    variant: str = "neutral",
    width: int | None = None,
    height: int = 24,
    font_size: float = 11.5,
) -> tuple[str, int]:
    w = width if width is not None else max(54, int(len(text) * (font_size * 0.62) + 20))
    if variant == "accent":
        fill, stroke, fg = t["accent_fill"], t["accent_border"], t["accent"]
    elif variant == "pass":
        fill, stroke, fg = t["pass_fill"], t["pass_border"], t["pass_text"]
    else:
        fill, stroke, fg = t["bg_inset"], t["border"], t["text_secondary"]
    svg = (
        f'<rect x="{x}" y="{y}" width="{w}" height="{height}" rx="6" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="1"/>'
        f'<text x="{x + w / 2:.1f}" y="{y + height / 2 + font_size * 0.35:.1f}" '
        f'text-anchor="middle" font-family="{MONO}" font-size="{font_size}" '
        f'font-weight="600" fill="{fg}">{escape(text)}</text>'
    )
    return svg, w


def build_hero(theme_name: str) -> str:
    t = THEMES[theme_name]
    repos = [
        ("agent-killswitch", "OS process-tree emergency stop & firewall cutoff", "Python · v0.3.4"),
        ("agent-token-forensics", "Read-only JSONL cache-cliff & loop analyzer", "Python · v0.2.1"),
        ("evidence-gate", "SHA-256 digest-bound verification & anti-loop FSM", "Python · v0.1.3"),
        ("integrity-web-gate", "Safe 3-tier web driver & execution firewall MCP", "Python · v0.2.1"),
        ("agent-governance-suite", "Deterministic policy compiler & decide() engine", "Python · v0.2.0"),
        ("swarm-consensus-kit", "Zero-LLM heartbeat & orthogonal consensus gate", "Python · v0.2.0"),
        ("uroboros-audit-kit", "T0 corridor audit, pedigree & linear redactor", "Python · v0.1.1"),
        ("integrity-platform", "Go <2ms integrityd + DO SQLite + Ed25519 JWKS", "Go · v2.0-a1"),
        ("neon-studio", "Fail-closed local Gemini harness & SQLite WAL", "Python · v0.5.0"),
        ("integrity-landing", "Global Pages UI & Edge Control Plane API", "CF Pages · v1.3.0"),
    ]

    p1, w1 = pill(44, 232, "10 open-source repos", t, variant="accent", width=164)
    p2, w2 = pill(44 + w1 + 10, 232, "Windows · Linux · macOS", t, width=188)
    p3, _ = pill(44 + w1 + 10 + w2 + 10, 232, "MIT", t, width=48)

    rows_svg: list[str] = []
    start_y = 84
    row_h = 37
    for idx, (name, desc, tag) in enumerate(repos):
        ry = start_y + idx * row_h
        if idx > 0:
            rows_svg.append(
                f'<line x1="564" y1="{ry}" x2="1096" y2="{ry}" '
                f'stroke="{t["border"]}" stroke-width="1" opacity="0.65"/>'
            )
        tag_svg, _ = pill(966, ry + 7, tag, t, width=130, height=22, font_size=10.5)
        rows_svg.append(
            f'<text x="564" y="{ry + 16}" font-family="{MONO}" font-size="12" '
            f'font-weight="600" fill="{t["text_primary"]}">{escape(name)}</text>'
            f'<text x="564" y="{ry + 31}" font-family="{SANS}" font-size="11" '
            f'fill="{t["text_secondary"]}">{escape(desc)}</text>'
            f'{tag_svg}'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1160 500" role="img" aria-label="BlackBadHope Integrity Harness — 10 Open-Source Repositories">
  <defs>
    <pattern id="grid-{theme_name}" width="24" height="24" patternUnits="userSpaceOnUse">
      <circle cx="1.5" cy="1.5" r="1" fill="{t["grid_dot"]}" opacity="{t["grid_opacity"]}"/>
    </pattern>
  </defs>

  <rect width="1160" height="500" fill="{t["bg_canvas"]}"/>
  <rect x="16" y="16" width="1128" height="468" rx="16" fill="{t["bg_surface"]}" stroke="{t["border"]}" stroke-width="1"/>
  <rect x="17" y="17" width="1126" height="466" rx="15" fill="url(#grid-{theme_name})"/>

  <!-- Left Editorial Column -->
  {shield_mark(44, 56, t, 42)}
  <text x="102" y="74" font-family="{SANS}" font-size="24" font-weight="700" letter-spacing="-0.02em" fill="{t["text_primary"]}">BlackBadHope</text>
  <text x="102" y="96" font-family="{SANS}" font-size="15" font-weight="600" fill="{t["accent"]}">Integrity Harness</text>

  <text x="44" y="144" font-family="{SANS}" font-size="14" fill="{t["text_secondary"]}">Mechanical OS-level safety, token forensics, and</text>
  <text x="44" y="166" font-family="{SANS}" font-size="14" fill="{t["text_secondary"]}">cryptographic evidence gates for AI coding agents.</text>
  <text x="44" y="198" font-family="{SANS}" font-size="13" fill="{t["text_muted"]}">Claude Code · Codex CLI · Cursor · Gemini CLI · Antigravity</text>

  {p1}
  {p2}
  {p3}

  <!-- Install Command Box -->
  <rect x="44" y="292" width="472" height="114" rx="12" fill="{t["bg_inset"]}" stroke="{t["border"]}" stroke-width="1"/>
  <text x="62" y="318" font-family="{MONO}" font-size="11.5" fill="{t["text_muted"]}"># Install zero-dependency MIT Python guardrails</text>
  <text x="62" y="344" font-family="{MONO}" font-size="12.5" font-weight="600" fill="{t["accent"]}">$</text>
  <text x="76" y="344" font-family="{MONO}" font-size="12.5" fill="{t["text_primary"]}">pip install integrity-killswitch \\</text>
  <text x="76" y="366" font-family="{MONO}" font-size="12.5" fill="{t["text_primary"]}">agent-token-forensics integrity-evidence-gate \\</text>
  <text x="76" y="388" font-family="{MONO}" font-size="12.5" fill="{t["text_primary"]}">integrity-web-gate</text>

  <!-- Right 10-Repo Index Card -->
  <rect x="544" y="38" width="572" height="424" rx="12" fill="{t["bg_elevated"]}" stroke="{t["border"]}" stroke-width="1"/>
  <line x1="544" y1="78" x2="1116" y2="78" stroke="{t["border"]}" stroke-width="1"/>
  <text x="564" y="62" font-family="{MONO}" font-size="12" font-weight="600" fill="{t["text_secondary"]}">integrity-harness / 10 open-source repositories</text>
  <text x="1096" y="62" text-anchor="end" font-family="{MONO}" font-size="12" font-weight="600" fill="{t["accent"]}">integrityharness.dev</text>

  {''.join(rows_svg)}
</svg>
'''


def build_ecosystem(theme_name: str) -> str:
    t = THEMES[theme_name]

    tier1 = [
        ("agent-killswitch", "OS process-tree emergency stop", "11.19 ms p50 · blocks resume (exit 3)", "v0.3.4 · 103 tests"),
        ("agent-token-forensics", "Read-only JSONL cost forensics", "108.7k turns/s · cache-cliff radar", "v0.2.1 · 41 tests"),
        ("evidence-gate", "SHA-256 digest-bound test gates", "34.2x in-proc / 4.04x CLI speedup", "v0.1.3 · 36 tests"),
        ("integrity-web-gate", "Safe 3-tier web driver MCP", "9.14 ms p50 · 790.7 req/s · -81.9% tok", "v0.2.1 · 45 tests"),
    ]

    t1_cards: list[str] = []
    for idx, (title, l1, l2, tag) in enumerate(tier1):
        cx = 48 + idx * (254 + 16)
        tag_svg, _ = pill(cx + 14, 222, tag, t, width=226, height=24, font_size=11.5)
        t1_cards.append(
            f'<rect x="{cx}" y="128" width="254" height="132" rx="12" fill="{t["bg_elevated"]}" stroke="{t["border"]}" stroke-width="1"/>'
            f'<text x="{cx + 14}" y="156" font-family="{MONO}" font-size="13.5" font-weight="700" fill="{t["text_primary"]}">{escape(title)}</text>'
            f'<text x="{cx + 14}" y="180" font-family="{SANS}" font-size="12" fill="{t["text_secondary"]}">{escape(l1)}</text>'
            f'<text x="{cx + 14}" y="200" font-family="{SANS}" font-size="11.5" fill="{t["text_secondary"]}">{escape(l2)}</text>'
            f'{tag_svg}'
        )

    tier2_kits = [
        ("agent-governance-suite", "Deterministic policy compiler & lock barrier", "decide() 0.85 µs/eval · 1.18M evals/s", "v0.2.0 · 28 tests"),
        ("swarm-consensus-kit", "Zero-LLM heartbeat & orthogonal consensus", "17.68 µs/eval · 24.6 µs packet isolation", "v0.2.0 · 30 tests"),
        ("uroboros-audit-kit", "T0 corridor audit, pedigree & secret redactor", "9.73 µs/route · 1.28 µs blast · 4.71 MB/s", "v0.1.1 · 20 tests"),
    ]

    t2_cards: list[str] = []
    for idx, (title, l1, l2, tag) in enumerate(tier2_kits):
        cx = 48 + idx * (344 + 16)
        tag_svg, _ = pill(cx + 16, 430, tag, t, width=312, height=24, font_size=11.5)
        t2_cards.append(
            f'<rect x="{cx}" y="342" width="344" height="124" rx="12" fill="{t["bg_elevated"]}" stroke="{t["border"]}" stroke-width="1"/>'
            f'<text x="{cx + 16}" y="370" font-family="{MONO}" font-size="13.5" font-weight="700" fill="{t["text_primary"]}">{escape(title)}</text>'
            f'<text x="{cx + 16}" y="394" font-family="{SANS}" font-size="12" fill="{t["text_secondary"]}">{escape(l1)}</text>'
            f'<text x="{cx + 16}" y="414" font-family="{SANS}" font-size="11.5" fill="{t["text_secondary"]}">{escape(l2)}</text>'
            f'{tag_svg}'
        )

    p_core, _ = pill(422, 558, "Platform 2.0 Core", t, variant="accent", width=134, height=24, font_size=11.5)
    p_core_meta, _ = pill(64, 638, "v2.0-a1 · 37 tests · allow 4.25 µs · Ed25519 34.98 µs", t, width=492, height=24, font_size=11.0)

    p_neon, _ = pill(980, 558, "Local Harness", t, width=116, height=24, font_size=11.5)
    p_neon_meta, _ = pill(604, 638, "v0.5.0 · 98 tests · WAL 42 µs (14.5k/s) · CAS 0.206 ms", t, width=492, height=24, font_size=11.0)

    p_edge, _ = pill(232, 766, "integrityharness.dev", t, variant="accent", width=164, height=24, font_size=11.5)
    p_edge_meta, _ = pill(812, 777, "CF Pages + Functions · v1.3.0 · 73 tests", t, width=284, height=24, font_size=11.5)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1160 864" role="img" aria-label="Integrity Harness 10-Repository Ecosystem Architecture Map">
  <defs>
    <pattern id="eco-grid-{theme_name}" width="24" height="24" patternUnits="userSpaceOnUse">
      <circle cx="1.5" cy="1.5" r="1" fill="{t["grid_dot"]}" opacity="{t["grid_opacity"]}"/>
    </pattern>
    <marker id="arrow-{theme_name}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 1 1 L 9 5 L 1 9 z" fill="{t["accent"]}"/>
    </marker>
  </defs>

  <rect width="1160" height="864" fill="{t["bg_canvas"]}"/>
  <rect x="16" y="16" width="1128" height="832" rx="16" fill="{t["bg_surface"]}" stroke="{t["border"]}" stroke-width="1"/>
  <rect x="17" y="17" width="1126" height="830" rx="15" fill="url(#eco-grid-{theme_name})"/>

  <!-- Header -->
  <text x="44" y="54" font-family="{SANS}" font-size="22" font-weight="700" letter-spacing="-0.02em" fill="{t["text_primary"]}">Integrity Harness Ecosystem (10 Open-Source Repositories)</text>
  <text x="44" y="76" font-family="{SANS}" font-size="13.5" fill="{t["text_secondary"]}">Four defense tiers spanning local OS/web guardrails, governance &amp; audit kits, platform/harness core, and global edge control plane.</text>

  <!-- Tier 1 Container (4 repos) -->
  <rect x="34" y="94" width="1092" height="180" rx="14" fill="{t["bg_tier"]}" stroke="{t["border"]}" stroke-width="1"/>
  <text x="48" y="116" font-family="{MONO}" font-size="12" font-weight="600" fill="{t["accent"]}">Tier 1 · Local Guardrails &amp; Web Gate (4 repos)</text>
  {''.join(t1_cards)}

  <!-- Connectors Tier 1 -> Tier 2 (gutter y=274..308, >=20px clearance above Tier 2 heading) -->
  <line x1="175" y1="274" x2="175" y2="286" stroke="{t["border_strong"]}" stroke-width="1.2"/>
  <line x1="445" y1="274" x2="445" y2="286" stroke="{t["border_strong"]}" stroke-width="1.2"/>
  <line x1="715" y1="274" x2="715" y2="286" stroke="{t["border_strong"]}" stroke-width="1.2"/>
  <line x1="985" y1="274" x2="985" y2="286" stroke="{t["border_strong"]}" stroke-width="1.2"/>
  <line x1="175" y1="286" x2="985" y2="286" stroke="{t["border_strong"]}" stroke-width="1.2"/>
  <line x1="220" y1="286" x2="220" y2="304" stroke="{t["accent"]}" stroke-width="1.5" marker-end="url(#arrow-{theme_name})"/>
  <line x1="580" y1="286" x2="580" y2="304" stroke="{t["accent"]}" stroke-width="1.5" marker-end="url(#arrow-{theme_name})"/>
  <line x1="940" y1="286" x2="940" y2="304" stroke="{t["accent"]}" stroke-width="1.5" marker-end="url(#arrow-{theme_name})"/>

  <!-- Tier 2 Container (3 repos) -->
  <rect x="34" y="308" width="1092" height="172" rx="14" fill="{t["bg_tier"]}" stroke="{t["border"]}" stroke-width="1"/>
  <text x="48" y="330" font-family="{MONO}" font-size="12" font-weight="600" fill="{t["accent"]}">Tier 2 · Governance, Consensus &amp; Audit Kits (3 repos)</text>
  {''.join(t2_cards)}

  <!-- Connectors Tier 2 -> Tier 3 (gutter y=480..514, >=20px clearance above Tier 3 heading) -->
  <line x1="220" y1="480" x2="220" y2="492" stroke="{t["border_strong"]}" stroke-width="1.2"/>
  <line x1="580" y1="480" x2="580" y2="492" stroke="{t["border_strong"]}" stroke-width="1.2"/>
  <line x1="940" y1="480" x2="940" y2="492" stroke="{t["border_strong"]}" stroke-width="1.2"/>
  <line x1="220" y1="492" x2="940" y2="492" stroke="{t["border_strong"]}" stroke-width="1.2"/>
  <line x1="310" y1="492" x2="310" y2="510" stroke="{t["accent"]}" stroke-width="1.5" marker-end="url(#arrow-{theme_name})"/>
  <line x1="850" y1="492" x2="850" y2="510" stroke="{t["accent"]}" stroke-width="1.5" marker-end="url(#arrow-{theme_name})"/>

  <!-- Tier 3 Container (2 repos) -->
  <rect x="34" y="514" width="1092" height="174" rx="14" fill="{t["bg_tier"]}" stroke="{t["border"]}" stroke-width="1"/>
  <text x="48" y="536" font-family="{MONO}" font-size="12" font-weight="600" fill="{t["accent"]}">Tier 3 · Harness &amp; Platform Core (2 repos)</text>

  <rect x="48" y="548" width="524" height="126" rx="12" fill="{t["bg_elevated"]}" stroke="{t["accent_border"]}" stroke-width="1"/>
  <text x="64" y="576" font-family="{MONO}" font-size="14.5" font-weight="700" fill="{t["text_primary"]}">integrity-platform</text>
  {p_core}
  <text x="64" y="602" font-family="{SANS}" font-size="12.5" fill="{t["text_secondary"]}">Sub-2ms local Go execution firewall (integrityd), single-use Ed25519 JIT</text>
  <text x="64" y="622" font-family="{SANS}" font-size="12.5" fill="{t["text_secondary"]}">GO-Tokens, Cloudflare TenantDO SQLite &amp; offline JWKS witness audit trails.</text>
  {p_core_meta}

  <rect x="588" y="548" width="524" height="126" rx="12" fill="{t["bg_elevated"]}" stroke="{t["border"]}" stroke-width="1"/>
  <text x="604" y="576" font-family="{MONO}" font-size="14.5" font-weight="700" fill="{t["text_primary"]}">neon-studio</text>
  {p_neon}
  <text x="604" y="602" font-family="{SANS}" font-size="12.5" fill="{t["text_secondary"]}">100% ToS-compliant local Gemini harness with Unified SQLite WAL, CAS diff</text>
  <text x="604" y="622" font-family="{SANS}" font-size="12.5" fill="{t["text_secondary"]}">rewind, fail-closed Security HUD clamping &amp; SHA-256 P0 audit ledger.</text>
  {p_neon_meta}

  <!-- Connectors Tier 3 -> Tier 4 (gutter y=688..722, >=20px clearance above Tier 4 heading) -->
  <line x1="310" y1="688" x2="310" y2="718" stroke="{t["accent"]}" stroke-width="1.5" marker-end="url(#arrow-{theme_name})"/>
  <line x1="850" y1="688" x2="850" y2="718" stroke="{t["accent"]}" stroke-width="1.5" marker-end="url(#arrow-{theme_name})"/>

  <!-- Tier 4 Container (1 repo) -->
  <rect x="34" y="722" width="1092" height="112" rx="14" fill="{t["bg_tier"]}" stroke="{t["border"]}" stroke-width="1"/>
  <text x="48" y="744" font-family="{MONO}" font-size="12" font-weight="600" fill="{t["accent"]}">Tier 4 · Edge Control Plane (1 repo)</text>
  <rect x="48" y="756" width="1064" height="66" rx="12" fill="{t["bg_elevated"]}" stroke="{t["border"]}" stroke-width="1"/>
  <text x="64" y="783" font-family="{MONO}" font-size="14.5" font-weight="700" fill="{t["text_primary"]}">integrity-landing</text>
  {p_edge}
  <text x="64" y="807" font-family="{SANS}" font-size="12.5" fill="{t["text_secondary"]}">Global Cloudflare Pages UI, Edge Control Plane API (Fleet PANIC, Cloud Witness, Creem licensing, Bot Radar v2.3) &amp; Strangler Proxy.</text>
  {p_edge_meta}
</svg>
'''


def build_banner(theme_name: str) -> str:
    t = THEMES[theme_name]
    p_right, _ = pill(790, 78, "10 open-source repos · integrityharness.dev", t, variant="accent", width=322, height=28, font_size=12.0)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1160 180" role="img" aria-label="BlackBadHope Integrity Harness">
  <defs>
    <pattern id="ban-grid-{theme_name}" width="24" height="24" patternUnits="userSpaceOnUse">
      <circle cx="1.5" cy="1.5" r="1" fill="{t["grid_dot"]}" opacity="{t["grid_opacity"]}"/>
    </pattern>
  </defs>
  <rect width="1160" height="180" fill="{t["bg_canvas"]}"/>
  <rect x="16" y="16" width="1128" height="148" rx="16" fill="{t["bg_surface"]}" stroke="{t["border"]}" stroke-width="1"/>
  <rect x="17" y="17" width="1126" height="146" rx="15" fill="url(#ban-grid-{theme_name})"/>
  {shield_mark(48, 69, t, 42)}
  <text x="108" y="86" font-family="{SANS}" font-size="24" font-weight="700" letter-spacing="-0.02em" fill="{t["text_primary"]}">BlackBadHope · Integrity Harness</text>
  <text x="108" y="112" font-family="{SANS}" font-size="14" fill="{t["text_secondary"]}">Mechanical OS-level safety, token forensics, cryptographic evidence gates &amp; cross-host governance.</text>
  {p_right}
</svg>
'''


def build_badge(label: str, value: str, *, accent: bool = False) -> str:
    lw = max(56, int(len(label) * 7.1 + 22))
    rw = max(48, int(len(value) * 7.2 + 22))
    total = lw + rw
    light_val = "#0969da" if accent else "#1f2328"
    dark_val = "#58a6ff" if accent else "#f0f6fc"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{total}" height="24" viewBox="0 0 {total} 24" role="img" aria-label="{escape(label)}: {escape(value)}">
  <style>
    :root {{
      --bg-l: #f6f8fa;
      --bg-r: #ffffff;
      --bd: #d0d7de;
      --fg-l: #57606a;
      --fg-r: {light_val};
    }}
    @media (prefers-color-scheme: dark) {{
      :root {{
        --bg-l: #161b22;
        --bg-r: #0d1117;
        --bd: #30363d;
        --fg-l: #9198a1;
        --fg-r: {dark_val};
      }}
    }}
  </style>
  <rect x="0.5" y="0.5" width="{total - 1}" height="23" rx="6" fill="var(--bg-l)" stroke="var(--bd)" stroke-width="1"/>
  <path d="M {lw} 1 H {total - 6} A 5 5 0 0 1 {total - 1} 6 V 18 A 5 5 0 0 1 {total - 6} 23 H {lw} Z" fill="var(--bg-r)"/>
  <line x1="{lw}" y1="1" x2="{lw}" y2="23" stroke="var(--bd)" stroke-width="1"/>
  <text x="{lw / 2:.1f}" y="16" text-anchor="middle" font-family="{SANS}" font-size="11.5" font-weight="500" fill="var(--fg-l)">{escape(label)}</text>
  <text x="{lw + rw / 2:.1f}" y="16" text-anchor="middle" font-family="{MONO}" font-size="11.5" font-weight="600" fill="var(--fg-r)">{escape(value)}</text>
</svg>
'''


def main() -> None:
    for theme in ("dark", "light"):
        (OUT_DIR / f"hero-{theme}.svg").write_text(build_hero(theme), encoding="utf-8")
        (OUT_DIR / f"ecosystem-{theme}.svg").write_text(build_ecosystem(theme), encoding="utf-8")
        (OUT_DIR / f"banner-{theme}.svg").write_text(build_banner(theme), encoding="utf-8")

    badges = {
        "badge-site.svg": ("Control Plane", "integrityharness.dev", True),
        "badge-repos.svg": ("Open-Source", "10 public repos", True),
        "badge-os.svg": ("Platforms", "Windows · Linux · macOS", False),
        "badge-deps.svg": ("CLI Tools", "Python stdlib · 0 deps", False),
        "badge-license.svg": ("License", "MIT", False),
    }
    for filename, (k, v, acc) in badges.items():
        (OUT_DIR / filename).write_text(build_badge(k, v, accent=acc), encoding="utf-8")

    print(f"Generated {len(badges) + 6} SVGs in {OUT_DIR}")


if __name__ == "__main__":
    main()
