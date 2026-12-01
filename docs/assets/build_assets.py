#!/usr/bin/env python3
"""Deterministic SVG asset generator for BlackBadHope/BlackBadHope profile portal.

Stdlib-only Python 3.10+. Generates Dark/Light Hero Banners, 6-Repo Ecosystem
Architecture Maps, and self-hosted badges matching the Integrity Harness Design System.
"""

from __future__ import annotations

import xml.etree.ElementTree as ET
from pathlib import Path
from xml.sax.saxutils import escape

OUT_DIR = Path(__file__).resolve().parent

SANS = "ui-sans-serif, system-ui, -apple-system, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"
MONO = "ui-monospace, 'Cascadia Code', 'JetBrains Mono', 'Fira Code', SFMono-Regular, Menlo, Consolas, monospace"

THEMES = {
    "dark": {
        "bg0": "#090D13",
        "bg1": "#0D1726",
        "bg2": "#0D1B2A",
        "surface": "#10141C",
        "surface2": "#131822",
        "dot": "#1E293B",
        "dot_op": "0.65",
        "frame": "#263042",
        "border": "#222A38",
        "border2": "#323E52",
        "text": "#E6EDF5",
        "text_strong": "#F8FAFC",
        "muted": "#8B97A8",
        "dim": "#5C6778",
        "pill_bg": "#111A28",
        "pill_stroke": "#263448",
        "accent": "#58A6FF",
        "accent2": "#2DD4A8",
        "amber": "#F0B429",
        "violet": "#A78BFA",
        "crimson": "#EF4444",
        "glow_op": "0.24",
        "orbit": "#334155",
        "tag_bg": "#0F1E33",
        "tag_stroke": "#58A6FF",
        "tag_text": "#93C5FD",
    },
    "light": {
        "bg0": "#FFFFFF",
        "bg1": "#F6F9FC",
        "bg2": "#EBF4FF",
        "surface": "#FFFFFF",
        "surface2": "#F8FAFC",
        "dot": "#CBD5E1",
        "dot_op": "0.55",
        "frame": "#D0D7DE",
        "border": "#CBD5E1",
        "border2": "#94A3B8",
        "text": "#0F172A",
        "text_strong": "#020617",
        "muted": "#475569",
        "dim": "#64748B",
        "pill_bg": "#FFFFFF",
        "pill_stroke": "#CBD5E1",
        "accent": "#2563EB",
        "accent2": "#0D9488",
        "amber": "#D97706",
        "violet": "#7C3AED",
        "crimson": "#DC2626",
        "glow_op": "0.14",
        "orbit": "#94A3B8",
        "tag_bg": "#DBEAFE",
        "tag_stroke": "#2563EB",
        "tag_text": "#1D4ED8",
    },
}


def four_arc_crest(cx: int, cy: int, theme: str) -> str:
    """Full 4-Arc Ecosystem Command Hub Crest."""
    t = THEMES[theme]
    arc_tr = f"M {cx + 11} {cy - 67} A 68 68 0 0 1 {cx + 67} {cy - 11}"
    arc_br = f"M {cx + 67} {cy + 11} A 68 68 0 0 1 {cx + 11} {cy + 67}"
    arc_bl = f"M {cx - 11} {cy + 67} A 68 68 0 0 1 {cx - 67} {cy + 11}"
    arc_tl = f"M {cx - 67} {cy - 11} A 68 68 0 0 1 {cx - 11} {cy - 67}"

    return f"""
  <g id="integrity-crest">
    <circle cx="{cx}" cy="{cy}" r="112" fill="url(#crestGlow)" opacity="{t['glow_op']}" />
    <circle cx="{cx}" cy="{cy}" r="80" fill="none" stroke="{t['orbit']}" stroke-width="1.4" stroke-dasharray="3 5" opacity="0.85" />
    <circle cx="{cx}" cy="{cy}" r="52" fill="{t['surface2']}" stroke="{t['border2']}" stroke-width="1.2" />

    <!-- 4 Balanced Signature Quarter-Arcs -->
    <path d="{arc_tr}" fill="none" stroke="#58A6FF" stroke-width="12.5" stroke-linecap="round" />
    <path d="{arc_br}" fill="none" stroke="#F0B429" stroke-width="12.5" stroke-linecap="round" />
    <path d="{arc_bl}" fill="none" stroke="#A78BFA" stroke-width="12.5" stroke-linecap="round" />
    <path d="{arc_tl}" fill="none" stroke="#2DD4A8" stroke-width="12.5" stroke-linecap="round" />

    <!-- Centerpiece: 4-Quadrant Ecosystem Command Hub -->
    <rect x="{cx - 25}" y="{cy - 25}" width="21" height="21" rx="5" fill="{t['surface']}" stroke="#2DD4A8" stroke-width="2.2" />
    <rect x="{cx + 4}" y="{cy - 25}" width="21" height="21" rx="5" fill="{t['surface']}" stroke="#58A6FF" stroke-width="2.2" />
    <rect x="{cx - 25}" y="{cy + 4}" width="21" height="21" rx="5" fill="{t['surface']}" stroke="#A78BFA" stroke-width="2.2" />
    <rect x="{cx + 4}" y="{cy + 4}" width="21" height="21" rx="5" fill="{t['surface']}" stroke="#F0B429" stroke-width="2.2" />

    <!-- Central Core Lock Node -->
    <circle cx="{cx}" cy="{cy}" r="9" fill="{t['accent']}" stroke="{t['surface']}" stroke-width="2.4" />
    <circle cx="{cx}" cy="{cy}" r="3" fill="{t['surface']}" />
  </g>"""


def build_banner(theme: str) -> str:
    t = THEMES[theme]
    pills = [
        ("6 Public Repositories", t["accent"]),
        ("Windows (pwsh 7) + Linux + macOS", t["accent2"]),
        ("Python Stdlib (0 deps) + Go 1.23+", t["amber"]),
        ("integrityharness.dev", t["violet"]),
    ]

    pill_svg = []
    px = 290
    py = 258
    for label, dot_color in pills:
        w = int(len(label) * 7.4) + 34
        pill_svg.append(
            f'  <g transform="translate({px},{py})">'
            f'<rect width="{w}" height="32" rx="16" fill="{t["pill_bg"]}" stroke="{t["pill_stroke"]}" stroke-width="1.1" />'
            f'<circle cx="15" cy="16" r="4.2" fill="{dot_color}" />'
            f'<text x="27" y="20.5" font-family="{MONO}" font-size="12" font-weight="600" fill="{t["text"]}">{escape(label)}</text>'
            f"</g>"
        )
        px += w + 12

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 340" width="1280" height="340" role="img" aria-labelledby="title desc">
  <title id="title">BlackBadHope · Integrity Harness — Founder Command Hub</title>
  <desc id="desc">GitHub profile banner for BlackBadHope, creator of the Integrity Harness ecosystem for mechanical OS-level AI coding agent safety, token forensics, and cross-host governance.</desc>
  <defs>
    <linearGradient id="hero" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['bg0']}" />
      <stop offset="55%" stop-color="{t['bg1']}" />
      <stop offset="100%" stop-color="{t['bg2']}" />
    </linearGradient>
    <radialGradient id="crestGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#58A6FF" stop-opacity="0.95" />
      <stop offset="100%" stop-color="#58A6FF" stop-opacity="0" />
    </radialGradient>
    <pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="1.05" fill="{t['dot']}" opacity="{t['dot_op']}" />
    </pattern>
  </defs>

  <rect x="1" y="1" width="1278" height="338" rx="18" fill="url(#hero)" stroke="{t['frame']}" stroke-width="1.2" />
  <rect x="2" y="2" width="1276" height="336" rx="17" fill="url(#dots)" />

{four_arc_crest(146, 170, theme)}

  <!-- Eyebrow Pill -->
  <g transform="translate(290, 56)">
    <rect width="346" height="28" rx="14" fill="{t['tag_bg']}" stroke="{t['tag_stroke']}" stroke-width="1.1" />
    <text x="16" y="18.5" font-family="{MONO}" font-size="11.5" font-weight="700" letter-spacing="1.4" fill="{t['tag_text']}">INTEGRITY HARNESS · FOUNDER COMMAND HUB</text>
  </g>

  <!-- Title + Ecosystem Pill -->
  <text x="290" y="142" font-family="{SANS}" font-size="48" font-weight="800" letter-spacing="-0.8" fill="{t['text_strong']}">BlackBadHope</text>
  <g transform="translate(652, 108)">
    <rect width="176" height="30" rx="8" fill="{t['pill_bg']}" stroke="{t['accent2']}" stroke-width="1.3" />
    <text x="88" y="20" text-anchor="middle" font-family="{MONO}" font-size="13" font-weight="700" fill="{t['accent2']}">Integrity Harness</text>
  </g>

  <!-- Tagline -->
  <text x="290" y="186" font-family="{SANS}" font-size="19" font-weight="500" fill="{t['muted']}">Mechanical OS-level safety, token forensics, cryptographic evidence gates &amp; cross-host</text>
  <text x="290" y="214" font-family="{SANS}" font-size="19" font-weight="500" fill="{t['muted']}">governance for autonomous AI coding agents (<tspan font-family="{MONO}" font-size="16" fill="{t['text']}">Claude · Codex · Cursor · Gemini · Antigravity</tspan>).</text>

  <!-- Telemetry Stat Pills -->
{chr(10).join(pill_svg)}
</svg>
"""


def build_ecosystem(theme: str) -> str:
    t = THEMES[theme]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 440" width="1280" height="440" role="img" aria-labelledby="title desc">
  <title id="title">Integrity Harness 6-Repository Ecosystem Architecture</title>
  <desc id="desc">Visual map showing how agent-killswitch, agent-token-forensics, evidence-gate, neon-studio, integrity-platform, and integrity-landing connect from local AI coding agents to the global Cloudflare edge control plane.</desc>
  <defs>
    <linearGradient id="ecoBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['bg0']}" />
      <stop offset="55%" stop-color="{t['bg1']}" />
      <stop offset="100%" stop-color="{t['bg2']}" />
    </linearGradient>
    <pattern id="ecoDots" width="22" height="22" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="1.05" fill="{t['dot']}" opacity="{t['dot_op']}" />
    </pattern>
    <marker id="arrowBlue" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="{t['accent']}" />
    </marker>
    <marker id="arrowMint" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="{t['accent2']}" />
    </marker>
    <marker id="arrowViolet" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="{t['violet']}" />
    </marker>
  </defs>

  <rect x="1" y="1" width="1278" height="438" rx="18" fill="url(#ecoBg)" stroke="{t['frame']}" stroke-width="1.2" />
  <rect x="2" y="2" width="1276" height="436" rx="17" fill="url(#ecoDots)" />

  <!-- Header -->
  <text x="36" y="42" font-family="{MONO}" font-size="12" font-weight="700" letter-spacing="1.4" fill="{t['accent']}">INTEGRITY HARNESS · 6-REPO ECOSYSTEM MAP</text>
  <text x="1244" y="42" text-anchor="end" font-family="{MONO}" font-size="11.5" fill="{t['dim']}">Local OS Enforcement → Execution Firewall → Global Edge Witness</text>
  <line x1="36" y1="56" x2="1244" y2="56" stroke="{t['border']}" stroke-width="1" />

  <!-- Column 1: Local OS Guardrails (3 Python stdlib MIT repos) -->
  <text x="36" y="82" font-family="{MONO}" font-size="11" font-weight="700" letter-spacing="1.2" fill="{t['muted']}">1. LOCAL GUARDRAILS &amp; TELEMETRY (PYTHON STDLIB · 0 DEPS)</text>

  <!-- Card 1: agent-killswitch -->
  <g transform="translate(36, 94)">
    <rect width="380" height="94" rx="12" fill="{t['surface']}" stroke="{t['crimson']}" stroke-width="1.4" />
    <circle cx="20" cy="26" r="5" fill="{t['crimson']}" />
    <text x="34" y="30" font-family="{MONO}" font-size="14" font-weight="700" fill="{t['text_strong']}">agent-killswitch</text>
    <text x="362" y="30" text-anchor="end" font-family="{MONO}" font-size="11.5" fill="{t['crimson']}">v0.3.1 · 66 tests</text>
    <text x="20" y="54" font-family="{SANS}" font-size="12.5" fill="{t['muted']}">OS process-tree PANIC, 5-IDE hooks &amp; firewall cutoff.</text>
    <text x="20" y="76" font-family="{MONO}" font-size="11" fill="{t['dim']}">PyPI: integrity-killswitch · Agent resume blocked (exit 3)</text>
  </g>

  <!-- Card 2: agent-token-forensics -->
  <g transform="translate(36, 202)">
    <rect width="380" height="94" rx="12" fill="{t['surface']}" stroke="{t['accent2']}" stroke-width="1.4" />
    <circle cx="20" cy="26" r="5" fill="{t['accent2']}" />
    <text x="34" y="30" font-family="{MONO}" font-size="14" font-weight="700" fill="{t['text_strong']}">agent-token-forensics</text>
    <text x="362" y="30" text-anchor="end" font-family="{MONO}" font-size="11.5" fill="{t['accent2']}">v0.1.1 · 39 tests</text>
    <text x="20" y="54" font-family="{SANS}" font-size="12.5" fill="{t['muted']}">Offline JSONL cache-bust cliffs, compaction &amp; retry loops.</text>
    <text x="20" y="76" font-family="{MONO}" font-size="11" fill="{t['dim']}">PyPI: agent-token-forensics · 0 network calls</text>
  </g>

  <!-- Card 3: evidence-gate -->
  <g transform="translate(36, 310)">
    <rect width="380" height="94" rx="12" fill="{t['surface']}" stroke="{t['amber']}" stroke-width="1.4" />
    <circle cx="20" cy="26" r="5" fill="{t['amber']}" />
    <text x="34" y="30" font-family="{MONO}" font-size="14" font-weight="700" fill="{t['text_strong']}">evidence-gate</text>
    <text x="362" y="30" text-anchor="end" font-family="{MONO}" font-size="11.5" fill="{t['amber']}">v0.1.1 · 35/36 tests</text>
    <text x="20" y="54" font-family="{SANS}" font-size="12.5" fill="{t['muted']}">SHA-256 digest-bound test ledger &amp; anti-loop FSM.</text>
    <text x="20" y="76" font-family="{MONO}" font-size="11" fill="{t['dim']}">PyPI: integrity-evidence-gate · Stops redundant re-runs</text>
  </g>

  <!-- Column 2: Harness & Platform 2.0 -->
  <text x="466" y="82" font-family="{MONO}" font-size="11" font-weight="700" letter-spacing="1.2" fill="{t['muted']}">2. FAIL-CLOSED HARNESS &amp; PLATFORM 2.0</text>

  <!-- Card 4: neon-studio -->
  <g transform="translate(466, 94)">
    <rect width="368" height="146" rx="12" fill="{t['surface2']}" stroke="{t['violet']}" stroke-width="1.5" />
    <circle cx="20" cy="26" r="5" fill="{t['violet']}" />
    <text x="34" y="30" font-family="{MONO}" font-size="14" font-weight="700" fill="{t['text_strong']}">neon-studio</text>
    <text x="350" y="30" text-anchor="end" font-family="{MONO}" font-size="11.5" fill="{t['violet']}">v0.3.0 · MIT</text>
    <text x="20" y="56" font-family="{SANS}" font-size="12.5" fill="{t['muted']}">Fail-closed local Gemini coding harness.</text>
    <text x="20" y="80" font-family="{MONO}" font-size="11.5" fill="{t['text']}">• Atomic CAS patch engine &amp; GO-gate</text>
    <text x="20" y="100" font-family="{MONO}" font-size="11.5" fill="{t['text']}">• 3-stage cross-review + secret scrubber</text>
    <text x="20" y="122" font-family="{MONO}" font-size="11" fill="{t['dim']}">Official Gemini API/CLI default · Optional Web UI</text>
  </g>

  <!-- Card 5: integrity-platform -->
  <g transform="translate(466, 258)">
    <rect width="368" height="146" rx="12" fill="{t['surface2']}" stroke="{t['accent']}" stroke-width="1.5" />
    <circle cx="20" cy="26" r="5" fill="{t['accent']}" />
    <text x="34" y="30" font-family="{MONO}" font-size="14" font-weight="700" fill="{t['text_strong']}">integrity-platform</text>
    <text x="350" y="30" text-anchor="end" font-family="{MONO}" font-size="11.5" fill="{t['accent']}">Platform 2.0 · Go 1.23+</text>
    <text x="20" y="56" font-family="{SANS}" font-size="12.5" fill="{t['muted']}">Multi-plane execution firewall &amp; witness core.</text>
    <text x="20" y="80" font-family="{MONO}" font-size="11.5" fill="{t['text']}">• integrityd local daemon (Win / Linux)</text>
    <text x="20" y="100" font-family="{MONO}" font-size="11.5" fill="{t['text']}">• Cloudflare Durable Object SQLite</text>
    <text x="20" y="122" font-family="{MONO}" font-size="11" fill="{t['dim']}">• Ed25519 JWKS offline-verifiable audit trail</text>
  </g>

  <!-- Column 3: Global Cloud Control Plane -->
  <text x="884" y="82" font-family="{MONO}" font-size="11" font-weight="700" letter-spacing="1.2" fill="{t['muted']}">3. GLOBAL EDGE CONTROL PLANE</text>

  <!-- Card 6: integrity-landing -->
  <g transform="translate(884, 94)">
    <rect width="360" height="310" rx="12" fill="{t['surface']}" stroke="{t['accent2']}" stroke-width="1.5" />
    <circle cx="20" cy="28" r="5.5" fill="{t['accent2']}" />
    <text x="34" y="32" font-family="{MONO}" font-size="14.5" font-weight="700" fill="{t['text_strong']}">integrity-landing</text>
    <text x="342" y="32" text-anchor="end" font-family="{MONO}" font-size="11.5" fill="{t['accent2']}">v1.3.0 · 38 tests</text>

    <rect x="20" y="48" width="320" height="28" rx="7" fill="{t['tag_bg']}" stroke="{t['tag_stroke']}" stroke-width="1" />
    <text x="180" y="66.5" text-anchor="middle" font-family="{MONO}" font-size="12" font-weight="700" fill="{t['tag_text']}">https://integrityharness.dev</text>

    <text x="20" y="102" font-family="{SANS}" font-size="12.5" font-weight="600" fill="{t['text']}">Cloudflare Pages + Functions API:</text>
    <text x="20" y="126" font-family="{MONO}" font-size="11.5" fill="{t['muted']}">• Fleet PANIC &amp; tighten-only killswitch</text>
    <text x="20" y="148" font-family="{MONO}" font-size="11.5" fill="{t['muted']}">• SHA-256 hash-chained Cloud Witness</text>
    <text x="20" y="170" font-family="{MONO}" font-size="11.5" fill="{t['muted']}">• Creem licensing + IHA/IHO key scoping</text>
    <text x="20" y="192" font-family="{MONO}" font-size="11.5" fill="{t['muted']}">• Strangler v2 proxy &amp; JWKS discovery</text>

    <line x1="20" y1="214" x2="340" y2="214" stroke="{t['border']}" stroke-width="1" />
    <text x="20" y="238" font-family="{MONO}" font-size="11.5" font-weight="700" fill="{t['amber']}">ZERO-TRUST BOUNDARY</text>
    <text x="20" y="260" font-family="{SANS}" font-size="12" fill="{t['muted']}">Only SHA-256 digests &amp; compact metadata</text>
    <text x="20" y="278" font-family="{SANS}" font-size="12" fill="{t['muted']}">(&lt;=16 KB) leave the host. Zero source code</text>
    <text x="20" y="296" font-family="{SANS}" font-size="12" fill="{t['muted']}">or secrets ever touch the cloud plane.</text>
  </g>

  <!-- Arrows Connecting Columns -->
  <line x1="416" y1="141" x2="462" y2="164" stroke="{t['violet']}" stroke-width="2" marker-end="url(#arrowViolet)" />
  <line x1="416" y1="249" x2="462" y2="306" stroke="{t['accent']}" stroke-width="2" marker-end="url(#arrowBlue)" />
  <line x1="416" y1="357" x2="462" y2="344" stroke="{t['accent']}" stroke-width="2" marker-end="url(#arrowBlue)" />
  <line x1="834" y1="167" x2="880" y2="196" stroke="{t['accent2']}" stroke-width="2" marker-end="url(#arrowMint)" />
  <line x1="834" y1="331" x2="880" y2="296" stroke="{t['accent2']}" stroke-width="2" marker-end="url(#arrowMint)" />
</svg>
"""


def build_badge(label: str, value: str, color: str) -> str:
    lw = int(len(label) * 6.8) + 18
    vw = int(len(value) * 6.8) + 20
    w = lw + vw
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="22" viewBox="0 0 {w} 22" role="img" aria-label="{escape(label)}: {escape(value)}">
  <title>{escape(label)}: {escape(value)}</title>
  <desc>Badge displaying {escape(label)} {escape(value)}</desc>
  <clipPath id="r"><rect width="{w}" height="22" rx="5" fill="#fff"/></clipPath>
  <g clip-path="url(#r)">
    <rect width="{lw}" height="22" fill="#1E293B"/>
    <rect x="{lw}" width="{vw}" height="22" fill="{color}"/>
  </g>
  <g fill="#FFFFFF" text-anchor="middle" font-family="{MONO}" font-size="11" font-weight="600">
    <text x="{lw / 2:.1f}" y="14.8">{escape(label)}</text>
    <text x="{lw + vw / 2:.1f}" y="14.8">{escape(value)}</text>
  </g>
</svg>
"""


def main() -> None:
    files = {
        "banner-dark.svg": build_banner("dark"),
        "banner-light.svg": build_banner("light"),
        "ecosystem-dark.svg": build_ecosystem("dark"),
        "ecosystem-light.svg": build_ecosystem("light"),
        "badge-site.svg": build_badge("control plane", "integrityharness.dev", "#2563EB"),
        "badge-repos.svg": build_badge("open-source", "6 public repos", "#0D9488"),
        "badge-os.svg": build_badge("platforms", "Windows · Linux · macOS", "#7C3AED"),
        "badge-deps.svg": build_badge("cli tools", "Python stdlib · 0 deps", "#D97706"),
        "badge-license.svg": build_badge("license", "MIT", "#059669"),
    }

    for name, content in files.items():
        path = OUT_DIR / name
        path.write_text(content, encoding="utf-8", newline="\n")
        ET.parse(path)
        print(f"OK {path.name} ({len(content)} bytes)")


if __name__ == "__main__":
    main()
