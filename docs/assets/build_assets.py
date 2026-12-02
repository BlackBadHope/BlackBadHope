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
        "bg_elevated": "#1c2128",
        "bg_inset": "#0d1117",
        "border": "#30363d",
        "border_strong": "#484f58",
        "text_primary": "#f0f6fc",
        "text_secondary": "#9198a1",
        "text_muted": "#6e7681",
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
        "bg_elevated": "#ffffff",
        "bg_inset": "#f6f8fa",
        "border": "#d0d7de",
        "border_strong": "#afb8c1",
        "text_primary": "#1f2328",
        "text_secondary": "#59636e",
        "text_muted": "#6e7781",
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
        ("agent-killswitch", "OS process-tree emergency stop & firewall cutoff", "Python · v0.3.1"),
        ("agent-token-forensics", "Read-only JSONL cache-cliff & loop analyzer", "Python · v0.1.1"),
        ("evidence-gate", "SHA-256 digest-bound verification & anti-loop FSM", "Python · v0.1.1"),
        ("integrity-web-gate", "Safe 3-tier web driver & execution firewall MCP", "Python · MCP"),
        ("integrity-platform", "Go <2ms integrityd + DO SQLite + Ed25519 JWKS", "Go + CF DO"),
        ("neon-studio", "Fail-closed local Gemini harness & CAS patches", "MIT · v0.3.0"),
        ("integrity-landing", "Global Pages UI & Edge Control Plane API", "CF Pages · v1.3"),
    ]

    p1, w1 = pill(44, 214, "7 open-source repos", t, variant="accent", width=158)
    p2, w2 = pill(44 + w1 + 10, 214, "Windows · Linux · macOS", t, width=188)
    p3, _ = pill(44 + w1 + 10 + w2 + 10, 214, "MIT", t, width=48)

    rows_svg: list[str] = []
    start_y = 86
    row_h = 38
    for idx, (name, desc, tag) in enumerate(repos):
        ry = start_y + idx * row_h
        if idx > 0:
            rows_svg.append(
                f'<line x1="564" y1="{ry}" x2="1096" y2="{ry}" '
                f'stroke="{t["border"]}" stroke-width="1" opacity="0.65"/>'
            )
        tag_svg, _ = pill(984, ry + 7, tag, t, width=112, height=24, font_size=11.0)
        rows_svg.append(
            f'<text x="564" y="{ry + 17}" font-family="{MONO}" font-size="12.5" '
            f'font-weight="600" fill="{t["text_primary"]}">{escape(name)}</text>'
            f'<text x="564" y="{ry + 33}" font-family="{SANS}" font-size="11.5" '
            f'fill="{t["text_secondary"]}">{escape(desc)}</text>'
            f'{tag_svg}'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1160 400" role="img" aria-label="BlackBadHope Integrity Harness — 7 Open-Source Repositories">
  <defs>
    <pattern id="grid-{theme_name}" width="24" height="24" patternUnits="userSpaceOnUse">
      <circle cx="1.5" cy="1.5" r="1" fill="{t["grid_dot"]}" opacity="{t["grid_opacity"]}"/>
    </pattern>
  </defs>

  <rect width="1160" height="400" fill="{t["bg_canvas"]}"/>
  <rect x="16" y="16" width="1128" height="368" rx="16" fill="{t["bg_surface"]}" stroke="{t["border"]}" stroke-width="1"/>
  <rect x="17" y="17" width="1126" height="366" rx="15" fill="url(#grid-{theme_name})"/>

  <!-- Left Editorial Column -->
  {shield_mark(44, 48, t, 42)}
  <text x="102" y="66" font-family="{SANS}" font-size="24" font-weight="700" letter-spacing="-0.02em" fill="{t["text_primary"]}">BlackBadHope</text>
  <text x="102" y="88" font-family="{SANS}" font-size="15" font-weight="600" fill="{t["accent"]}">Integrity Harness</text>

  <text x="44" y="132" font-family="{SANS}" font-size="14" fill="{t["text_secondary"]}">Mechanical OS-level safety, token forensics, and</text>
  <text x="44" y="154" font-family="{SANS}" font-size="14" fill="{t["text_secondary"]}">cryptographic evidence gates for AI coding agents.</text>
  <text x="44" y="182" font-family="{SANS}" font-size="13" fill="{t["text_muted"]}">Claude Code · Codex CLI · Cursor · Gemini CLI · Antigravity</text>

  {p1}
  {p2}
  {p3}

  <!-- Install Command Box -->
  <rect x="44" y="264" width="472" height="92" rx="12" fill="{t["bg_inset"]}" stroke="{t["border"]}" stroke-width="1"/>
  <text x="62" y="290" font-family="{MONO}" font-size="11.5" fill="{t["text_muted"]}"># Install zero-dependency MIT Python guardrails</text>
  <text x="62" y="314" font-family="{MONO}" font-size="12.5" font-weight="600" fill="{t["accent"]}">$</text>
  <text x="76" y="314" font-family="{MONO}" font-size="12.5" fill="{t["text_primary"]}">pip install integrity-killswitch \\</text>
  <text x="76" y="336" font-family="{MONO}" font-size="12.5" fill="{t["text_primary"]}">agent-token-forensics integrity-evidence-gate</text>

  <!-- Right 7-Repo Index Card -->
  <rect x="544" y="40" width="572" height="320" rx="12" fill="{t["bg_elevated"]}" stroke="{t["border"]}" stroke-width="1"/>
  <line x1="544" y1="80" x2="1116" y2="80" stroke="{t["border"]}" stroke-width="1"/>
  <text x="564" y="64" font-family="{MONO}" font-size="12" font-weight="600" fill="{t["text_secondary"]}">integrity-harness / 7 public repositories</text>
  <text x="1096" y="64" text-anchor="end" font-family="{MONO}" font-size="12" font-weight="600" fill="{t["accent"]}">integrityharness.dev</text>

  {''.join(rows_svg)}
</svg>
'''


def build_ecosystem(theme_name: str) -> str:
    t = THEMES[theme_name]

    tier1 = [
        ("agent-killswitch", "OS process-tree emergency stop", "Blocks LLM resume (exit 3)", "Python stdlib · 66 tests"),
        ("agent-token-forensics", "Read-only JSONL cost forensics", "Finds cache cliffs & retry loops", "Python stdlib · 39 tests"),
        ("evidence-gate", "SHA-256 digest-bound test gates", "Halts re-runs on unchanged trees", "Python stdlib · 35 tests"),
        ("integrity-web-gate", "Safe 3-tier web driver MCP", "Execution firewall for web UIs", "Python · MIT · MCP"),
    ]

    t1_cards: list[str] = []
    for idx, (title, l1, l2, tag) in enumerate(tier1):
        cx = 44 + idx * (256 + 16)
        tag_svg, _ = pill(cx + 16, 210, tag, t, width=224, height=24, font_size=11.5)
        t1_cards.append(
            f'<rect x="{cx}" y="114" width="256" height="136" rx="12" fill="{t["bg_elevated"]}" stroke="{t["border"]}" stroke-width="1"/>'
            f'<text x="{cx + 16}" y="142" font-family="{MONO}" font-size="13.5" font-weight="700" fill="{t["text_primary"]}">{escape(title)}</text>'
            f'<text x="{cx + 16}" y="168" font-family="{SANS}" font-size="12.5" fill="{t["text_secondary"]}">{escape(l1)}</text>'
            f'<text x="{cx + 16}" y="188" font-family="{SANS}" font-size="12.5" fill="{t["text_secondary"]}">{escape(l2)}</text>'
            f'{tag_svg}'
        )

    p_core, _ = pill(422, 302, "Platform 2.0 Core", t, variant="accent", width=134, height=24, font_size=11.5)
    p_core_meta, _ = pill(60, 384, "Go 1.23 + Node 24 · 34 tests · Ed25519 JWKS · 0 runtime deps", t, width=496, height=24, font_size=11.5)

    p_neon, _ = pill(984, 302, "Local Harness", t, width=116, height=24, font_size=11.5)
    p_neon_meta, _ = pill(604, 384, "MIT · v0.3.0 · Local Gemini API / CLI + optional Web UI", t, width=496, height=24, font_size=11.5)

    p_edge, _ = pill(228, 466, "integrityharness.dev", t, variant="accent", width=164, height=24, font_size=11.5)
    p_edge_meta, _ = pill(816, 480, "CF Pages + Functions · v1.3.0 · 38 tests", t, width=284, height=24, font_size=11.5)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1160 556" role="img" aria-label="Integrity Harness 7-Repository Ecosystem Architecture Map">
  <defs>
    <pattern id="eco-grid-{theme_name}" width="24" height="24" patternUnits="userSpaceOnUse">
      <circle cx="1.5" cy="1.5" r="1" fill="{t["grid_dot"]}" opacity="{t["grid_opacity"]}"/>
    </pattern>
    <marker id="arrow-{theme_name}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 1 1 L 9 5 L 1 9 z" fill="{t["accent"]}"/>
    </marker>
  </defs>

  <rect width="1160" height="556" fill="{t["bg_canvas"]}"/>
  <rect x="16" y="16" width="1128" height="524" rx="16" fill="{t["bg_surface"]}" stroke="{t["border"]}" stroke-width="1"/>
  <rect x="17" y="17" width="1126" height="522" rx="15" fill="url(#eco-grid-{theme_name})"/>

  <!-- Header -->
  <text x="44" y="54" font-family="{SANS}" font-size="22" font-weight="700" letter-spacing="-0.02em" fill="{t["text_primary"]}">Integrity Harness Ecosystem (7 Open-Source Repositories)</text>
  <text x="44" y="76" font-family="{SANS}" font-size="13.5" fill="{t["text_secondary"]}">Three defense tiers spanning local OS &amp; web guardrails, harness &amp; execution firewall core, and global edge control plane.</text>

  <!-- Tier 1 Label & Cards -->
  <text x="44" y="102" font-family="{MONO}" font-size="12" font-weight="600" fill="{t["accent"]}">Tier 1 · Local Guardrails &amp; Web Gate</text>
  {''.join(t1_cards)}

  <!-- Connectors Tier 1 -> Tier 2 -->
  <line x1="172" y1="250" x2="172" y2="268" stroke="{t["border_strong"]}" stroke-width="1.2"/>
  <line x1="444" y1="250" x2="444" y2="268" stroke="{t["border_strong"]}" stroke-width="1.2"/>
  <line x1="716" y1="250" x2="716" y2="268" stroke="{t["border_strong"]}" stroke-width="1.2"/>
  <line x1="988" y1="250" x2="988" y2="268" stroke="{t["border_strong"]}" stroke-width="1.2"/>
  <line x1="172" y1="268" x2="988" y2="268" stroke="{t["border_strong"]}" stroke-width="1.2"/>
  <line x1="308" y1="268" x2="308" y2="288" stroke="{t["accent"]}" stroke-width="1.5" marker-end="url(#arrow-{theme_name})"/>
  <line x1="852" y1="268" x2="852" y2="288" stroke="{t["accent"]}" stroke-width="1.5" marker-end="url(#arrow-{theme_name})"/>

  <!-- Tier 2 Cards -->
  <text x="44" y="284" font-family="{MONO}" font-size="12" font-weight="600" fill="{t["accent"]}">Tier 2 · Harness &amp; Platform Core</text>

  <rect x="44" y="292" width="528" height="128" rx="12" fill="{t["bg_elevated"]}" stroke="{t["accent_border"]}" stroke-width="1"/>
  <text x="60" y="320" font-family="{MONO}" font-size="14.5" font-weight="700" fill="{t["text_primary"]}">integrity-platform</text>
  {p_core}
  <text x="60" y="346" font-family="{SANS}" font-size="12.5" fill="{t["text_secondary"]}">Sub-2ms local Go execution firewall (integrityd), single-use Ed25519 JIT</text>
  <text x="60" y="366" font-family="{SANS}" font-size="12.5" fill="{t["text_secondary"]}">GO-Tokens, Cloudflare TenantDO SQLite &amp; offline JWKS witness audit trails.</text>
  {p_core_meta}

  <rect x="588" y="292" width="528" height="128" rx="12" fill="{t["bg_elevated"]}" stroke="{t["border"]}" stroke-width="1"/>
  <text x="604" y="320" font-family="{MONO}" font-size="14.5" font-weight="700" fill="{t["text_primary"]}">neon-studio</text>
  {p_neon}
  <text x="604" y="346" font-family="{SANS}" font-size="12.5" fill="{t["text_secondary"]}">Fail-closed local Gemini coding harness with atomic CAS patches,</text>
  <text x="604" y="366" font-family="{SANS}" font-size="12.5" fill="{t["text_secondary"]}">secret scrubber, scoped GO-gate enforcement &amp; 3-stage cross-review.</text>
  {p_neon_meta}

  <!-- Connectors Tier 2 -> Tier 3 -->
  <line x1="308" y1="420" x2="308" y2="448" stroke="{t["accent"]}" stroke-width="1.5" marker-end="url(#arrow-{theme_name})"/>
  <line x1="852" y1="420" x2="852" y2="448" stroke="{t["accent"]}" stroke-width="1.5" marker-end="url(#arrow-{theme_name})"/>

  <!-- Tier 3 Card -->
  <text x="44" y="444" font-family="{MONO}" font-size="12" font-weight="600" fill="{t["accent"]}">Tier 3 · Edge Control Plane</text>
  <rect x="44" y="452" width="1072" height="72" rx="12" fill="{t["bg_elevated"]}" stroke="{t["border"]}" stroke-width="1"/>
  <text x="60" y="482" font-family="{MONO}" font-size="14.5" font-weight="700" fill="{t["text_primary"]}">integrity-landing</text>
  {p_edge}
  <text x="60" y="506" font-family="{SANS}" font-size="12.5" fill="{t["text_secondary"]}">Global Cloudflare Pages UI, Edge Control Plane API (Fleet PANIC, Cloud Witness, Creem licensing) &amp; Platform 2.0 Strangler Proxy.</text>
  {p_edge_meta}
</svg>
'''


def build_banner(theme_name: str) -> str:
    t = THEMES[theme_name]
    p_right, _ = pill(796, 78, "7 open-source repos · integrityharness.dev", t, variant="accent", width=316, height=28, font_size=12.0)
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
    lw = max(56, int(len(label) * 6.9 + 20))
    rw = max(46, int(len(value) * 6.9 + 20))
    total = lw + rw
    val_color = "#58a6ff" if accent else "#e6edf3"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{total}" height="24" viewBox="0 0 {total} 24" role="img" aria-label="{escape(label)}: {escape(value)}">
  <rect x="0.5" y="0.5" width="{total - 1}" height="23" rx="6" fill="#161b22" stroke="#30363d" stroke-width="1"/>
  <rect x="{lw}" y="1" width="{rw - 1}" height="22" rx="5" fill="#0d1117"/>
  <rect x="{lw}" y="1" width="6" height="22" fill="#0d1117"/>
  <line x1="{lw}" y1="1" x2="{lw}" y2="23" stroke="#30363d" stroke-width="1"/>
  <text x="{lw / 2:.1f}" y="16" text-anchor="middle" font-family="{SANS}" font-size="11.5" font-weight="500" fill="#9198a1">{escape(label)}</text>
  <text x="{lw + rw / 2:.1f}" y="16" text-anchor="middle" font-family="{MONO}" font-size="11.5" font-weight="600" fill="{val_color}">{escape(value)}</text>
</svg>
'''


def main() -> None:
    for theme in ("dark", "light"):
        (OUT_DIR / f"hero-{theme}.svg").write_text(build_hero(theme), encoding="utf-8")
        (OUT_DIR / f"ecosystem-{theme}.svg").write_text(build_ecosystem(theme), encoding="utf-8")
        (OUT_DIR / f"banner-{theme}.svg").write_text(build_banner(theme), encoding="utf-8")

    badges = {
        "badge-site.svg": ("Control Plane", "integrityharness.dev", True),
        "badge-repos.svg": ("Open-Source", "7 public repos", True),
        "badge-os.svg": ("Platforms", "Windows · Linux · macOS", False),
        "badge-deps.svg": ("CLI Tools", "Python stdlib · 0 deps", False),
        "badge-license.svg": ("License", "MIT", False),
    }
    for filename, (k, v, acc) in badges.items():
        (OUT_DIR / filename).write_text(build_badge(k, v, accent=acc), encoding="utf-8")

    print(f"Generated {len(badges) + 6} SVGs in {OUT_DIR}")


if __name__ == "__main__":
    main()
