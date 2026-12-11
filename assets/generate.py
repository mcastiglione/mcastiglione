"""Generates the SVG assets for Marco's GitHub profile README (light + dark)."""
import os
from xml.sax.saxutils import escape

OUT = os.path.dirname(os.path.abspath(__file__))
os.makedirs(OUT, exist_ok=True)

SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace"
SERIF = "'Iowan Old Style', 'Palatino Linotype', Palatino, Georgia, serif"

THEMES = {
    "dark": dict(bg1="#0B0E14", bg2="#11161F", ink="#F2EEE8", sub="#A9B0BC", mute="#6B7380",
                 line="#232A36", card="#121821", chip="#1A212C", accent="#FF6A2B", accent2="#FFB38A"),
    "light": dict(bg1="#FBF8F3", bg2="#F3EEE6", ink="#16181D", sub="#4A505B", mute="#8A8F98",
                  line="#E2DBD0", card="#FFFDF9", chip="#F1ECE4", accent="#E8501A", accent2="#C2410C"),
}


def write(name, svg):
    with open(os.path.join(OUT, name), "w") as f:
        f.write(svg)


def wrap(text, n):
    words, lines, cur = text.split(), [], ""
    for w in words:
        if len(cur) + len(w) + (1 if cur else 0) > n:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}" if cur else w
    if cur:
        lines.append(cur)
    return lines


# ---------------------------------------------------------------- header
def header(t):
    W, H = 1200, 400
    # distributed-system node graph on the right
    nodes = [(820, 120), (930, 80), (1060, 130), (880, 220), (1010, 240), (1120, 210),
             (960, 320), (1090, 320), (800, 300)]
    edges = [(0, 1), (1, 2), (0, 3), (1, 3), (3, 4), (2, 4), (2, 5), (4, 5), (3, 6),
             (4, 6), (4, 7), (5, 7), (8, 3), (8, 6), (6, 7)]
    e_svg, pulses = [], []
    for i, (a, b) in enumerate(edges):
        (x1, y1), (x2, y2) = nodes[a], nodes[b]
        e_svg.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{t["line"]}" stroke-width="1.4"/>')
        if i % 2 == 0:
            dur = 2.6 + (i % 5) * 0.55
            begin = (i * 0.37) % 2.4
            path = f"M{x1},{y1} L{x2},{y2}" if i % 4 else f"M{x2},{y2} L{x1},{y1}"
            pulses.append(
                f'<circle r="3" fill="{t["accent"]}" opacity="0">'
                f'<animateMotion dur="{dur:.2f}s" begin="{begin:.2f}s" repeatCount="indefinite" path="{path}"/>'
                f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.15;0.85;1" dur="{dur:.2f}s" begin="{begin:.2f}s" repeatCount="indefinite"/>'
                f'</circle>')
    n_svg = []
    for i, (x, y) in enumerate(nodes):
        hub = i in (3, 4)
        r = 7 if hub else 5
        fill = t["accent"] if hub else t["bg2"]
        stroke = t["accent"] if hub else t["sub"]
        n_svg.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="1.6"/>')
        if hub:
            n_svg.append(
                f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{t["accent"]}" stroke-width="1.2">'
                f'<animate attributeName="r" values="{r};{r+16}" dur="2.8s" begin="{i*0.9}s" repeatCount="indefinite"/>'
                f'<animate attributeName="opacity" values="0.7;0" dur="2.8s" begin="{i*0.9}s" repeatCount="indefinite"/></circle>')

    term = "10+ years shipping Go, Python &amp; TypeScript in production"
    term_len = 58  # visible chars, for the typing reveal width
    term_w = term_len * 9.75

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Marco Castiglione — Senior backend and full-stack engineer">
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t["bg1"]}"/><stop offset="1" stop-color="{t["bg2"]}"/></linearGradient>
  <radialGradient id="glow" cx="0.78" cy="0.5" r="0.45"><stop offset="0" stop-color="{t["accent"]}" stop-opacity="0.14"/><stop offset="1" stop-color="{t["accent"]}" stop-opacity="0"/></radialGradient>
  <pattern id="dots" width="24" height="24" patternUnits="userSpaceOnUse"><circle cx="1.5" cy="1.5" r="1.1" fill="{t["line"]}"/></pattern>
  <clipPath id="r"><rect width="{W}" height="{H}" rx="20"/></clipPath>
  <clipPath id="type"><rect x="96" y="286" height="30" width="0">
    <animate attributeName="width" values="0;{term_w:.0f};{term_w:.0f};{term_w:.0f};0" keyTimes="0;0.35;0.8;0.95;1" dur="9s" repeatCount="indefinite" calcMode="spline" keySplines="0.4 0 0.2 1;0 0 1 1;0 0 1 1;0.4 0 0.2 1"/>
  </rect></clipPath>
  <style>
    .in {{ opacity:0; animation: up .9s cubic-bezier(.2,.7,.2,1) forwards; }}
    .d1 {{ animation-delay:.05s }} .d2 {{ animation-delay:.2s }} .d3 {{ animation-delay:.35s }} .d4 {{ animation-delay:.5s }}
    @keyframes up {{ from {{ opacity:0; transform: translateY(10px) }} to {{ opacity:1; transform: none }} }}
    .blink {{ animation: b 1.1s steps(1) infinite; }}
    @keyframes b {{ 50% {{ opacity:0 }} }}
    .graph {{ opacity:0; animation: fade 1.6s ease .3s forwards; }}
    @keyframes fade {{ to {{ opacity:1 }} }}
  </style>
</defs>
<g clip-path="url(#r)">
  <rect width="{W}" height="{H}" fill="url(#bg)"/>
  <rect width="{W}" height="{H}" fill="url(#dots)" opacity="0.55"/>
  <rect width="{W}" height="{H}" fill="url(#glow)"/>
  <g class="graph">{''.join(e_svg)}{''.join(pulses)}{''.join(n_svg)}</g>

  <g class="in d1"><text x="64" y="92" font-family="{MONO}" font-size="14" letter-spacing="2.2" fill="{t["mute"]}">BUENOS AIRES, AR  ·  UTC−3</text>
  <rect x="64" y="108" width="36" height="3" rx="1.5" fill="{t["accent"]}"/></g>
  <text class="in d2" x="62" y="186" font-family="{SERIF}" font-size="68" fill="{t["ink"]}" letter-spacing="-1">Marco Castiglione</text>
  <g class="in d3" font-family="{SANS}" font-size="21" fill="{t["sub"]}">
    <text x="64" y="232">Senior backend &amp; full-stack engineer — distributed systems,</text>
    <text x="64" y="261">data pipelines and AI agent orchestration.</text>
  </g>
  <g class="in d4">
    <text x="64" y="307" font-family="{MONO}" font-size="16" fill="{t["accent"]}">❯</text>
    <g clip-path="url(#type)"><text x="96" y="307" font-family="{MONO}" font-size="16" fill="{t["ink"]}">{term}</text></g>
    <rect class="blink" x="{96 + term_w + 4:.0f}" y="292" width="9" height="19" fill="{t["accent"]}" opacity="0.9"/>
  </g>
</g>
<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="20" fill="none" stroke="{t["line"]}"/>
</svg>'''


# ---------------------------------------------------------------- section titles
def title(t, num, label, sub):
    W, H = 1200, 84
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{escape(label)}">
<text x="0" y="30" font-family="{MONO}" font-size="15" letter-spacing="2" fill="{t["accent"]}">{num}</text>
<text x="46" y="31" font-family="{SERIF}" font-size="32" fill="{t["ink"]}">{escape(label)}</text>
<text x="46" y="62" font-family="{SANS}" font-size="17" fill="{t["mute"]}">{escape(sub)}</text>
<line x1="0" y1="{H-2}" x2="{W}" y2="{H-2}" stroke="{t["line"]}" stroke-width="1.5"/>
<line x1="0" y1="{H-2}" x2="80" y2="{H-2}" stroke="{t["accent"]}" stroke-width="2.5"/>
</svg>'''


# ---------------------------------------------------------------- stack
STACK = [
    ("LANGUAGES", ["Go", "Python", "TypeScript", "Node.js", "SQL"]),
    ("DATA & MESSAGING", ["Kafka", "PostgreSQL", "Redis", "gRPC", "Event-driven pipelines"]),
    ("CLOUD & INFRA", ["AWS", "Kubernetes", "Docker", "Terraform", "Azure"]),
    ("AI & AUTOMATION", ["LLM agents", "MCP", "RAG", "Playwright", "Puppeteer"]),
]


def stack(t):
    W, row_h, top = 1200, 74, 14
    H = top + row_h * len(STACK) + 6
    out = []
    for i, (label, items) in enumerate(STACK):
        y = top + i * row_h
        out.append(f'<text x="0" y="{y+33}" font-family="{MONO}" font-size="13" letter-spacing="1.8" fill="{t["mute"]}">{escape(label)}</text>')
        x = 250
        for j, it in enumerate(items):
            w = len(it) * 10.4 + 40
            delay = 0.1 + i * 0.12 + j * 0.05
            out.append(
                f'<g class="c" style="animation-delay:{delay:.2f}s">'
                f'<rect x="{x}" y="{y+8}" width="{w:.0f}" height="40" rx="20" fill="{t["chip"]}" stroke="{t["line"]}"/>'
                f'<circle cx="{x+18}" cy="{y+28}" r="3.5" fill="{t["accent"]}"/>'
                f'<text x="{x+30}" y="{y+34}" font-family="{SANS}" font-size="17" fill="{t["ink"]}">{escape(it)}</text></g>')
            x += w + 12
        if i < len(STACK) - 1:
            out.append(f'<line x1="0" y1="{y+row_h-6}" x2="{W}" y2="{y+row_h-6}" stroke="{t["line"]}" stroke-dasharray="2 6"/>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Tech stack: {escape('; '.join(l + ': ' + ', '.join(i) for l, i in STACK))}">
<style>.c {{ opacity:0; animation: f .7s cubic-bezier(.2,.7,.2,1) forwards; }} @keyframes f {{ from {{ opacity:0; transform: translateY(6px) }} to {{ opacity:1; transform:none }} }}</style>
{''.join(out)}
</svg>'''


# ---------------------------------------------------------------- project cards
PROJECTS = [
    ("control-room", "Control Room", "AI DEV ENVIRONMENT",
     "Loop-first AI dev environment: a virtual team of role-specific agents (Planner, Builder, Reviewer, Verifier, Cost Controller) working in closed define → build → verify cycles. Safe by default.",
     ["AI agents", "Guardrails", "Cost control"]),
    ("seeder", "Seeder", "SPEC REVIEW TOOL",
     "Great software starts with a great specification. Local-first tool to explore and review specs: weak spots, ordered structure, the rationale behind each decision, and inline feedback.",
     ["Local-first", "MCP", "Specs"]),
    ("jurta", "JURTA", "REAL ESTATE CRM",
     "Mobile-first real estate CRM built for the Kazakhstan market, running as Go microservices on on-premise infrastructure.",
     ["Go", "Microservices", "On-prem"]),
    ("photowiz", "PhotoWiz", "GENERATIVE AI",
     "AI photo studio that turns a few selfies into professional portraits, using InstantID and FLUX on serverless GPUs.",
     ["FLUX", "InstantID", "RunPod", "Supabase"]),
    ("hafiz", "Hafiz", "KNOWLEDGE PLATFORM",
     "AI-assisted platform for preserving and exploring Sufi literature: corpus ingestion, multilingual text processing and source-grounded retrieval.",
     ["RAG", "Multilingual NLP", "LLMs"]),
    ("celestial-almanac", "Celestial Almanac", "IOS WIDGETS",
     "Personal iPhone widgets that show the sun, moon phases, seasons and the sky for your current location.",
     ["Scriptable", "JavaScript", "Astronomy"]),
]


def card(t, idx, p):
    slug, name, kind, desc, tags = p
    W, H = 580, 300
    lines = wrap(desc, 56)
    assert len(lines) <= 4, (name, len(lines))
    desc_svg = "".join(
        f'<text x="32" y="{136 + k*25}" font-family="{SANS}" font-size="17" fill="{t["sub"]}">{escape(l)}</text>'
        for k, l in enumerate(lines))
    x, chips = 32, []
    for tg in tags:
        w = len(tg) * 8.4 + 26
        chips.append(f'<rect x="{x}" y="{H-58}" width="{w:.0f}" height="30" rx="15" fill="{t["chip"]}"/>'
                     f'<text x="{x+13}" y="{H-38}" font-family="{MONO}" font-size="13.5" fill="{t["sub"]}">{escape(tg)}</text>')
        x += w + 8
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{escape(name)} — {escape(desc)}">
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t["card"]}"/><stop offset="1" stop-color="{t["bg2"]}"/></linearGradient>
<style>.s {{ animation: s 3.2s ease-in-out infinite; transform-origin: 534px 46px; }} @keyframes s {{ 50% {{ opacity:.35; transform: scale(.82) }} }}</style></defs>
<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="18" fill="url(#g)" stroke="{t["line"]}" stroke-width="1.5"/>
<rect x="1" y="30" width="3" height="56" rx="1.5" fill="{t["accent"]}"/>
<text x="32" y="50" font-family="{MONO}" font-size="12.5" letter-spacing="1.8" fill="{t["accent"]}">{idx:02d} · {escape(kind)}</text>
<text x="32" y="92" font-family="{SERIF}" font-size="31" fill="{t["ink"]}">{escape(name)}</text>
<g class="s"><circle cx="534" cy="46" r="5" fill="{t["accent"]}"/></g>
<circle cx="534" cy="46" r="11" fill="none" stroke="{t["line"]}"/>
{desc_svg}
{''.join(chips)}
</svg>'''


# ---------------------------------------------------------------- experience path
EXPERIENCE = [
    ("ailabs.lat", "AI agent orchestration"),
    ("Bloxtel", ""),
    ("Really.com", "Web automation at scale"),
    ("Ethernity.live", ""),
    ("Globant", "JP Morgan · Go & Kafka"),
    ("SouthX", ""),
    ("Banco Hipotecario", ""),
]


def experience(t):
    W, H = 1200, 200
    n = len(EXPERIENCE)
    x0, x1, y = 40, W - 96, 70
    step = (x1 - x0) / (n - 1)
    out = [f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{t["line"]}" stroke-width="2"/>',
           f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{t["accent"]}" stroke-width="2" stroke-dasharray="{x1-x0}" stroke-dashoffset="{x1-x0}">'
           f'<animate attributeName="stroke-dashoffset" from="{x1-x0}" to="0" dur="2.4s" fill="freeze" calcMode="spline" keySplines="0.3 0 0.2 1" keyTimes="0;1"/></line>']
    for i, (co, note) in enumerate(EXPERIENCE):
        x = x0 + i * step
        anchor = "start" if i == 0 else "middle"
        now = i == 0
        out.append(f'<circle cx="{x:.0f}" cy="{y}" r="{8 if now else 6}" fill="{t["accent"] if now else t["bg1"]}" stroke="{t["accent"]}" stroke-width="2"/>')
        if now:
            out.append(f'<circle cx="{x:.0f}" cy="{y}" r="8" fill="none" stroke="{t["accent"]}"><animate attributeName="r" values="8;22" dur="2.4s" repeatCount="indefinite"/><animate attributeName="opacity" values=".8;0" dur="2.4s" repeatCount="indefinite"/></circle>')
            out.append(f'<text x="{x:.0f}" y="{y-26}" font-family="{MONO}" font-size="12.5" letter-spacing="1.8" fill="{t["accent"]}" text-anchor="{anchor}">NOW</text>')
        out.append(f'<text x="{x:.0f}" y="{y+42}" font-family="{SANS}" font-size="18" font-weight="600" fill="{t["ink"]}" text-anchor="{anchor}">{escape(co)}</text>')
        if note:
            for k, ln in enumerate(wrap(note, 22)):
                out.append(f'<text x="{x:.0f}" y="{y+66+k*19}" font-family="{SANS}" font-size="14.5" fill="{t["mute"]}" text-anchor="{anchor}">{escape(ln)}</text>')
    out.append(f'<text x="{x0}" y="{H-12}" font-family="{MONO}" font-size="12.5" letter-spacing="1.6" fill="{t["mute"]}">10+ YEARS  ·  FINTECH · BANKING · AI · WEB AUTOMATION · BLOCKCHAIN</text>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Experience: {escape(', '.join(c for c, _ in EXPERIENCE))}">
{''.join(out)}
</svg>'''


# ---------------------------------------------------------------- footer
def footer(t):
    W, H = 1200, 120
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Hablo español · Falo português · I speak English">
<line x1="0" y1="20" x2="{W}" y2="20" stroke="{t["line"]}"/>
<text x="{W/2}" y="72" text-anchor="middle" font-family="{SERIF}" font-size="26" fill="{t["ink"]}">Hablo español <tspan fill="{t["accent"]}">·</tspan> Falo português <tspan fill="{t["accent"]}">·</tspan> I speak English</text>
<text x="{W/2}" y="104" text-anchor="middle" font-family="{MONO}" font-size="13" letter-spacing="2" fill="{t["mute"]}">REMOTE-FRIENDLY  ·  BASED IN BUENOS AIRES</text>
</svg>'''


SECTIONS = [
    ("about", "01", "What I do", "Backends that stay up, pipelines that don't lose data."),
    ("stack", "02", "Toolbox", "What I reach for day to day."),
    ("projects", "03", "Selected work", "Things I've built and am building."),
    ("experience", "04", "Path so far", "From banking to AI agents."),
]

for mode, t in THEMES.items():
    write(f"header-{mode}.svg", header(t))
    write(f"stack-{mode}.svg", stack(t))
    write(f"experience-{mode}.svg", experience(t))
    write(f"footer-{mode}.svg", footer(t))
    for slug, num, label, sub in SECTIONS:
        write(f"title-{slug}-{mode}.svg", title(t, num, label, sub))
    for i, p in enumerate(PROJECTS, 1):
        write(f"project-{p[0]}-{mode}.svg", card(t, i, p))
print("ok", len(os.listdir(OUT)))
