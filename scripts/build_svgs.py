"""Render the profile's SVG images (hero and project cards) in a dark and a light theme.

Run from the repository root:  python scripts/build_svgs.py
"""

from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "assets"

THEMES = {
    "dark": {
        "bg": "#0f1216",
        "border": "#262b33",
        "fg": "#e6e8eb",
        "muted": "#9aa3ad",
        "accent": "#f0a43a",
        "dot": "#252b33",
        "node": "#161b22",
    },
    "light": {
        "bg": "#fbfaf7",
        "border": "#e3e0d8",
        "fg": "#17191c",
        "muted": "#5b636d",
        "accent": "#b45f06",
        "dot": "#e4e0d6",
        "node": "#ffffff",
    },
}

SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, 'Liberation Mono', monospace"


def text(x, y, s, *, size, fill, family=SANS, weight=400, anchor="start", spacing=0):
    ls = f' letter-spacing="{spacing}"' if spacing else ""
    return (
        f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" font-weight="{weight}" '
        f'fill="{fill}" text-anchor="{anchor}"{ls}>{escape(s)}</text>'
    )


def frame(w, h, t, body, title):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title)}">
<title>{escape(title)}</title>
<defs>
  <pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse">
    <circle cx="2" cy="2" r="1.4" fill="{t['dot']}"/>
  </pattern>
  <linearGradient id="fade" x1="0" x2="1" y1="0" y2="0">
    <stop offset="0" stop-color="{t['bg']}" stop-opacity="1"/>
    <stop offset="0.55" stop-color="{t['bg']}" stop-opacity="0"/>
  </linearGradient>
</defs>
<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="16" fill="{t['bg']}" stroke="{t['border']}"/>
<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="16" fill="url(#dots)"/>
<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="16" fill="url(#fade)"/>
{body}
</svg>
"""


def chip(x, y, w, label, t, *, active=False):
    stroke = t["accent"] if active else t["border"]
    color = t["accent"] if active else t["fg"]
    return (
        f'<rect x="{x}" y="{y}" width="{w}" height="38" rx="8" fill="{t["node"]}" stroke="{stroke}"/>'
        + text(x + w / 2, y + 24, label, size=16, fill=color, family=MONO, anchor="middle")
    )


def hero(t):
    parts = [
        text(64, 84, "SOFTWARE ENGINEER", size=17, fill=t["accent"], family=MONO, weight=600, spacing=3),
        text(60, 156, "Yohannes Bekele", size=64, fill=t["fg"], weight=700, spacing=-1),
        text(64, 204, "I build backend systems and the infrastructure", size=24, fill=t["muted"]),
        text(64, 236, "AI agents run on.", size=24, fill=t["muted"]),
        text(64, 292, "agent security · context engineering · open-source fixes", size=19, fill=t["muted"], family=MONO),
    ]
    # A quiet motif on the right: agent -> gateway -> tool.
    x, w = 948, 180
    ys = [70, 150, 230]
    labels = ["agent", "gateway", "tool"]
    for i, (y, label) in enumerate(zip(ys, labels)):
        parts.append(chip(x, y, w, label, t, active=(i == 1)))
    for y0, y1 in ((ys[0] + 38, ys[1]), (ys[1] + 38, ys[2])):
        cx = x + w / 2
        parts.append(f'<line x1="{cx}" y1="{y0}" x2="{cx}" y2="{y1 - 6}" stroke="{t["muted"]}" stroke-width="1.5"/>')
        parts.append(f'<path d="M{cx - 5} {y1 - 10} L{cx} {y1 - 3} L{cx + 5} {y1 - 10}" fill="none" stroke="{t["muted"]}" stroke-width="1.5"/>')
    parts.append(text(x + w + 14, ys[1] + 24, "✓", size=16, fill=t["accent"], family=MONO))
    return frame(1200, 340, t, "\n".join(parts), "Yohannes Bekele, software engineer: backend systems and infrastructure for AI agents")


def card(t, *, index, label, name, lines, stack, right, title):
    parts = [
        text(48, 62, index, size=17, fill=t["accent"], family=MONO, weight=600),
        text(90, 62, label, size=16, fill=t["muted"], family=MONO, spacing=2.5),
        text(46, 116, name, size=42, fill=t["fg"], weight=700, spacing=-0.5),
    ]
    for i, line in enumerate(lines):
        parts.append(text(48, 154 + i * 30, line, size=22, fill=t["muted"]))
    parts.append(text(48, 236, stack, size=17, fill=t["muted"], family=MONO))
    parts.append(right(t))
    return frame(1200, 270, t, "\n".join(parts), title)


def shield_right(t):
    labels = ["verify", "policy", "budget", "audit"]
    w, gap, x0, y = 92, 22, 726, 100
    out = []
    for i, label in enumerate(labels):
        x = x0 + i * (w + gap)
        out.append(chip(x, y, w, label, t, active=(label == "policy")))
        if i < len(labels) - 1:
            ax = x + w + 4
            out.append(f'<path d="M{ax} {y + 19} L{ax + gap - 8} {y + 19} M{ax + gap - 13} {y + 14} L{ax + gap - 8} {y + 19} L{ax + gap - 13} {y + 24}" fill="none" stroke="{t["muted"]}" stroke-width="1.5"/>')
    out.append(text(1152, 170, "on every tool call, outside the agent", size=17, fill=t["muted"], family=MONO, anchor="end"))
    return "\n".join(out)


def context_right(t):
    return "\n".join([
        text(1152, 140, "86.6%", size=72, fill=t["accent"], weight=700, anchor="end", spacing=-1),
        text(1152, 176, "median token reduction", size=17, fill=t["muted"], family=MONO, anchor="end"),
        text(1152, 202, "every omitted byte recoverable", size=17, fill=t["muted"], family=MONO, anchor="end"),
    ])


def main():
    OUT.mkdir(exist_ok=True)
    for theme, t in THEMES.items():
        (OUT / f"hero-{theme}.svg").write_text(hero(t), encoding="utf-8")
        (OUT / f"agentshield-{theme}.svg").write_text(card(
            t,
            index="01",
            label="AI SECURITY",
            name="AgentShield",
            lines=["A security gateway for AI agents. Every tool call is", "signed, authorized, budgeted and audited."],
            stack="Go · TypeScript · Python · NestJS · Next.js · MCP",
            right=shield_right,
            title="AgentShield: a security gateway for AI agents",
        ), encoding="utf-8")
        (OUT / f"agentcontext-{theme}.svg").write_text(card(
            t,
            index="02",
            label="DEVELOPER TOOLS",
            name="AgentContext",
            lines=["A local MCP server that shrinks large tool output", "for agents, and can give back every byte it left out."],
            stack="TypeScript · Node.js · MCP · published on npm",
            right=context_right,
            title="AgentContext: reversible context optimization for AI agents, 86.6% median token reduction",
        ), encoding="utf-8")
    print("wrote", sorted(p.name for p in OUT.glob("*.svg")))


if __name__ == "__main__":
    main()
