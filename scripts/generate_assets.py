"""
Generates the README's SVG assets (stack badges, contact buttons, project cards)
in a dark and a light version, using the HaroldLab cyan/teal tokens.

Usage (from the repo root):
    python scripts/generate_assets.py

To add a technology, button or project, edit the lists below and run it again.
"""
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent / "assets"

# ---------------------------------------------------------------- tokens
# Same values as the "Semantic" collection in Figma (Dark / Light modes).
THEMES = {
    "dark": {
        "chip_bg": "#062E3A", "chip_border": "#22CFE3", "chip_border_op": 0.35,
        "chip_text": "#22CFE3", "dot": "#78DDBD",
        "btn_primary_bg": "#22CFE3", "btn_primary_text": "#070809",
        "btn_bg": "#0D0F11", "btn_border": "#22CFE3", "btn_text": "#22CFE3",
        "card_bg": "#0D0F11", "card_border": "#25282C", "title": "#FAFAFA",
        "body": "#C9CDD2", "muted": "#9AA0A8", "accent": "#22CFE3",
    },
    "light": {
        "chip_bg": "#ECFDFF", "chip_border": "#0B8299", "chip_border_op": 0.35,
        "chip_text": "#0F687C", "dot": "#12876D",
        "btn_primary_bg": "#0F687C", "btn_primary_text": "#FFFFFF",
        "btn_bg": "#FFFFFF", "btn_border": "#0B8299", "btn_text": "#0F687C",
        "card_bg": "#FFFFFF", "card_border": "#E1E3E6", "title": "#0D0F11",
        "body": "#4B5057", "muted": "#6E747C", "accent": "#0F687C",
    },
}

MONO = "'Geist Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"
SANS = "Geist, -apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO_CHAR = 0.6  # width of one monospace character, in em

# ---------------------------------------------------------------- content
# Stack badges: (file name, label)
BADGES = [
    ("angular", "Angular"), ("react", "React"), ("astro", "Astro"),
    ("typescript", "TypeScript"), ("tailwind", "Tailwind"), ("nestjs", "NestJS"),
    ("nodejs", "Node.js"), ("postgresql", "PostgreSQL"), ("docker", "Docker"),
    ("figma", "Figma"), ("claude", "Claude"), ("n8n", "n8n"),
]

# Contact buttons: (file name, label, text width in px measured in Figma, primary?)
# For a new button, start with ~7.3 px per character and adjust if it looks tight.
BUTTONS = [
    ("portfolio", "Portfolio ↗", 71, True),
    ("linkedin", "LinkedIn", 56, False),
    ("behance", "Behance", 58, False),
    ("email", "Email", 36, False),
]

# Project cards. Keep each description line under ~48 characters.
PROJECTS = [
    {
        "file": "portfolio",
        "title": "harold-rosado.github.io",
        "lines": [
            "Case studies, front-end work and free courses —",
            "designed in Figma, built with Astro.",
        ],
        "tags": ["Astro", "Tailwind", "Product design"],
        "footer": "Live on GitHub Pages",
        "cta": "View live ↗",
    },
]


# ---------------------------------------------------------------- helpers
def svg(w, h, label, body):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img" aria-label="{escape(label)}">\n'
        f"  <title>{escape(label)}</title>\n{body}</svg>\n"
    )


def mono_width(text, size):
    return round(len(text) * size * MONO_CHAR, 1)


def chip(x, y, label, t, size=13, h=31, pad=12):
    """Pill with a teal dot and monospace label. Returns (svg, width)."""
    tw = mono_width(label, size)
    w = pad + 6 + 8 + tw + pad
    r = (h - 1) / 2
    cy = y + h / 2
    return (
        f'  <rect x="{x + 0.5}" y="{y + 0.5}" width="{w - 1}" height="{h - 1}" rx="{r}" '
        f'fill="{t["chip_bg"]}" stroke="{t["chip_border"]}" stroke-opacity="{t["chip_border_op"]}"/>\n'
        f'  <circle cx="{x + pad + 3}" cy="{cy}" r="3" fill="{t["dot"]}"/>\n'
        f'  <text x="{x + pad + 14}" y="{cy + size * 0.35:.1f}" fill="{t["chip_text"]}" font-family="{MONO}" '
        f'font-size="{size}" font-weight="500" textLength="{tw}" lengthAdjust="spacingAndGlyphs">{escape(label)}</text>\n',
        w,
    )


def write(kind, theme, name, content):
    out = ROOT / kind / theme / f"{name}.svg"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(content, encoding="utf-8")


# ---------------------------------------------------------------- builders
def build_badges(theme, t):
    for name, label in BADGES:
        body, w = chip(0, 0, label, t)
        write("badges", theme, name, svg(w, 31, label, body))


def build_buttons(theme, t):
    for name, label, tw, primary in BUTTONS:
        w, h = 16 + tw + 16, 38
        if primary:
            rect = f'  <rect width="{w}" height="{h}" rx="8" fill="{t["btn_primary_bg"]}"/>\n'
            fill, weight = t["btn_primary_text"], 600
        else:
            rect = (f'  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="7.5" fill="{t["btn_bg"]}" '
                    f'stroke="{t["btn_border"]}" stroke-opacity="0.5"/>\n')
            fill, weight = t["btn_text"], 500
        text = (f'  <text x="16" y="24" fill="{fill}" font-family="{SANS}" font-size="14" font-weight="{weight}" '
                f'textLength="{tw}" lengthAdjust="spacingAndGlyphs">{escape(label)}</text>\n')
        write("buttons", theme, name, svg(w, h, label, rect + text))


def build_projects(theme, t):
    w, pad = 415, 20
    for p in PROJECTS:
        y_lines = 62
        y_tags = y_lines + 21 * (len(p["lines"]) - 1) + 18
        y_footer = y_tags + 24 + 30
        h = y_footer + 22
        parts = [
            f'  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="12" fill="{t["card_bg"]}" stroke="{t["card_border"]}"/>\n',
            f'  <rect x="{pad}" y="24" width="8" height="8" rx="2" fill="{t["accent"]}"/>\n',
            f'  <text x="{pad + 16}" y="33" fill="{t["title"]}" font-family="{SANS}" font-size="16" font-weight="600">{escape(p["title"])}</text>\n',
        ]
        for i, line in enumerate(p["lines"]):
            parts.append(f'  <text x="{pad}" y="{y_lines + 21 * i}" fill="{t["body"]}" font-family="{SANS}" font-size="14">{escape(line)}</text>\n')
        x = pad
        for tag in p["tags"]:
            body, cw = chip(x, y_tags, tag, t, size=12, h=24, pad=10)
            parts.append(body)
            x += cw + 8
        parts.append(f'  <line x1="{pad}" y1="{y_footer - 18}" x2="{w - pad}" y2="{y_footer - 18}" stroke="{t["card_border"]}"/>\n')
        parts.append(f'  <text x="{pad}" y="{y_footer + 4}" fill="{t["muted"]}" font-family="{MONO}" font-size="12">{escape(p["footer"])}</text>\n')
        parts.append(f'  <text x="{w - pad}" y="{y_footer + 4}" text-anchor="end" fill="{t["accent"]}" font-family="{SANS}" font-size="13" font-weight="600">{escape(p["cta"])}</text>\n')
        write("projects", theme, p["file"], svg(w, h, p["title"], "".join(parts)))


if __name__ == "__main__":
    for theme, tokens in THEMES.items():
        build_badges(theme, tokens)
        build_buttons(theme, tokens)
        build_projects(theme, tokens)
    print(f"{len(BADGES)} badges, {len(BUTTONS)} buttons, {len(PROJECTS)} projects x {len(THEMES)} themes -> {ROOT}")
