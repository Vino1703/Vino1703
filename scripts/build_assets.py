"""Generate the animated SVG assets used by the profile README.

Every colour lives in THEME and every piece of content lives in the data
blocks (CODE_LINES, STACK, AI_TOOLS, WORK, REPOS), so the profile can be
re-themed or updated from one place. Run from the repository root:

    python scripts/build_assets.py

Motion follows the "reduce, don't remove" approach: when a viewer has
prefers-reduced-motion enabled, movement (drift, spin, beams, waves) stops but
fades, cross-fades and text reveals still play.
"""

from math import pi
from pathlib import Path
from xml.sax.saxutils import escape

ASSETS = Path(__file__).resolve().parent.parent / "assets"

# ---------------------------------------------------------------- theme ----
THEME = {
    "bg_from": "#0B1120",
    "bg_mid": "#0D1430",
    "bg_to": "#150F2E",
    "surface": "#0F172A",
    "surface_2": "#111A2E",
    "border": "#1E293B",
    "grid": "#475569",
    "text": "#F1F5F9",
    "text_soft": "#CBD5E1",
    "muted": "#94A3B8",
    "dim": "#64748B",
    "indigo": "#6366F1",
    "indigo_soft": "#818CF8",
    "indigo_pale": "#A5B4FC",
    "cyan": "#22D3EE",
    "violet": "#A78BFA",
    "purple": "#A855F7",
    "blue": "#60A5FA",
    "green": "#34D399",
}
T = THEME

SANS = "'Segoe UI', -apple-system, BlinkMacSystemFont, Inter, Roboto, Helvetica, Arial, sans-serif"
MONO = "'SF Mono', 'Cascadia Code', 'JetBrains Mono', Consolas, Menlo, 'Liberation Mono', monospace"
MONO_CHAR = 0.6  # advance width of one monospace glyph, in em

# --------------------------------------------------------------- content ----
CODE_LINES = [  # (indent, [(text, colour key)]) — shown in the hero code card
    (0, [("const", "kw"), (" vinoth ", "id"), ("= {", "pun")]),
    (1, [("web", "key"), (": ", "pun"), ('"Next.js · React"', "str"), (",", "pun")]),
    (1, [("api", "key"), (": ", "pun"), ('"ASP.NET Core"', "str"), (",", "pun")]),
    (1, [("runtime", "key"), (": ", "pun"), ('"Node.js"', "str"), (",", "pun")]),
    (1, [("db", "key"), (": ", "pun"), ('"Postgres · MSSQL"', "str"), (",", "pun")]),
    (1, [("ai", "key"), (": ", "pun"), ('"Claude · Codex"', "str"), (",", "pun")]),
    (0, [("};", "pun")]),
]
CODE_COLOURS = {"kw": "#C792EA", "id": T["text_soft"], "key": "#82AAFF", "str": "#C3E88D", "pun": "#89DDFF"}

ROLES = [
    "Full Stack Engineer",
    "Backend Architect",
    "Next.js · ASP.NET Core · Node.js",
    "Building Scalable Systems",
]

STACK = [
    ("Frontend", "Web & desktop apps", "frontend", T["indigo_soft"],
     ["Next.js · App Router", "React", "TypeScript", "Tailwind CSS", "Electron Desktop", "Zod Validation"]),
    ("Backend", "APIs & services", "backend", T["cyan"],
     ["ASP.NET Core · C#", "EF Core", "Node.js", "Express.js", "REST · JWT Auth", "PHP · Laravel"]),
    ("Data", "Storage & caching", "database", T["violet"],
     ["PostgreSQL", "SQL Server", "MySQL", "Prisma ORM", "Drizzle ORM", "Redis"]),
    ("DevOps & Tools", "Ship & operate", "devops", T["blue"],
     ["Docker", "Nginx", "Linux · Ubuntu", "Git & GitHub", "Jenkins · CI/CD", "GitHub Actions"]),
]

# Platform architecture showcase. Deliberately high level: it shows the outcome
# (one product, many customers, no forks) and never the internal design.
ARCH = {
    "kicker": "// platform architecture",
    "title": "One product. Many customers. Zero forks.",
    "core": ("Standard Product", "single codebase", ["Web", "API", "Mobile"]),
    "config_title": "Configuration Layer",
    "switches": ["Screens & fields", "Workflows & approvals", "Reports & access"],
    "clients": [
        ("Client A", "Enterprise", T["indigo_soft"]),
        ("Client B", "Government", T["cyan"]),
        ("Client C", "Hospitality", T["violet"]),
        ("Client D", "Retail", T["blue"]),
    ],
    "outcomes": ["One codebase, many clients", "Per-client setup, no forks", "Dynamic screens & reports", "Tenant-isolated data"],
}

FEATURED = {  # wide product card
    "file": "work-dynamic-billing.svg",
    "name": "Dynamic Billing",
    "sub": "Product · Multi-industry GST billing",
    "badge": "Product",
    "accent": T["cyan"],
    "desc": [
        "One billing product for every industry — each business",
        "gets its own fields, invoice layout, taxes and reports",
        "through configuration, not separate builds.",
    ],
    "tags": [".NET 10", "Next.js", "React", "Electron", "PostgreSQL"],
    "industries": ["Café", "Retail", "Pharmacy", "Wholesale"],
}

AI_TOOLS = ["Claude Code", "OpenAI Codex", "Google Antigravity", "MCP & Agents"]

WORK = [  # client / professional projects (private source)
    {
        "file": "work-native-cow-bell.svg",
        "name": "Native Cow Bell",
        "sub": "Dairy · E-commerce",
        "icon": "bell",
        "accent": T["cyan"],
        "desc": ["Custom web platform for a native-cow dairy brand", "with product catalogue, orders & admin dashboard."],
        "tags": ["Full Stack", "Admin Panel"],
    },
    {
        "file": "work-coca-cola-attendance.svg",
        "name": "Coca-Cola Attendance Integration",
        "sub": "HR · Integration",
        "icon": "clock",
        "accent": T["indigo_soft"],
        "desc": ["Workforce attendance integration that syncs punch", "data from devices into central HR systems."],
        "tags": ["Attendance", "Integration"],
    },
    {
        "file": "work-erp-asset-management.svg",
        "name": "Custom ERP & Asset Management",
        "sub": "ERP · Enterprise",
        "icon": "grid",
        "accent": T["violet"],
        "desc": ["Tailor-made ERP with asset lifecycle tracking,", "procurement workflows and third-party integrations."],
        "tags": ["ERP", "Asset Tracking"],
    },
    {
        "file": "work-warehouse-management.svg",
        "name": "Warehouse Management",
        "sub": "Logistics · Inventory",
        "icon": "warehouse",
        "accent": T["blue"],
        "desc": ["Warehouse system for inbound & outbound flows,", "real-time stock levels and inventory reports."],
        "tags": ["Inventory", "Stock Control"],
    },
]

REPOS = [  # public repositories, shown as compact 3-up cards
    {
        "file": "project-vinoo-blog.svg",
        "name": "Vinoo-Blog",
        "sub": "Public repository",
        "accent": T["cyan"],
        "desc": ["Blogging platform with dynamic", "content and a responsive UI."],
        "lang": ("JavaScript", "#F1E05A"),
        "tags": ["Web App"],
    },
    {
        "file": "project-shc-attendance.svg",
        "name": "SHC-attendance",
        "sub": "Public repository",
        "accent": T["indigo_soft"],
        "desc": ["Attendance portal for academic", "institutions with role-based access."],
        "lang": ("MySQL", "#00A3C4"),
        "tags": ["Portal"],
    },
    {
        "file": "project-paypark.svg",
        "name": "Paypark",
        "sub": "Public repository",
        "accent": T["violet"],
        "desc": ["Parking slot booking and digital", "payment management app."],
        "lang": None,
        "tags": ["Payments", "Booking"],
    },
]

# ---------------------------------------------------------------- shared ----
BASE_CSS = f"""
    text {{ font-family: {SANS}; }}
    .mono, .mono text {{ font-family: {MONO}; }}
    .in {{ opacity: 0; animation: fadeUp .9s cubic-bezier(.2,.8,.2,1) forwards; }}
    .fade {{ opacity: 0; animation: fadeIn .6s ease forwards; }}
    .beam {{ animation: beam linear infinite; }}
    @keyframes fadeUp {{ from {{ opacity: 0; transform: translateY(14px); }} to {{ opacity: 1; transform: none; }} }}
    @keyframes fadeIn {{ to {{ opacity: 1; }} }}
    @keyframes spin {{ to {{ transform: rotate(360deg); }} }}
    @keyframes blink {{ 0% {{ opacity: 1; }} 50% {{ opacity: 0; }} }}
"""

# Movement stops for reduced-motion users; fades and cross-fades remain.
REDUCED_MOTION = """
    @media (prefers-reduced-motion: reduce) {
      .grid, .orb, .ring, .ping, .float, .scan, .wave, .beam, .sheen, .arrow, .twinkle, .spot { animation: none !important; }
      .beam, .scan, .sheen, .spot { opacity: 0 !important; }
      .in { animation-name: fadeIn !important; }
      .role { animation-name: roleFade !important; }
    }
"""


def svg_open(w, h, title, desc):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" fill="none" role="img" aria-labelledby="title desc">\n'
        f'  <title id="title">{escape(title)}</title>\n'
        f'  <desc id="desc">{escape(desc)}</desc>\n'
    )


def card_defs(w, h, rx):
    return f"""
    <linearGradient id="bg" x1="0" y1="0" x2="{w}" y2="{h}" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="{T['bg_from']}"/>
      <stop offset="0.6" stop-color="{T['bg_mid']}"/>
      <stop offset="1" stop-color="{T['bg_to']}"/>
    </linearGradient>
    <linearGradient id="edge" x1="0" y1="0" x2="{w}" y2="{h}" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="{T['indigo']}" stop-opacity="0.55"/>
      <stop offset="0.5" stop-color="#334155" stop-opacity="0.35"/>
      <stop offset="1" stop-color="{T['cyan']}" stop-opacity="0.55"/>
    </linearGradient>
    <clipPath id="clip"><rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="{rx}"/></clipPath>
    <filter id="soft" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="48"/></filter>
    <filter id="glow" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="3"/></filter>
"""


def perimeter(w, h, rx):
    return 2 * (w + h) - 8 * rx + 2 * pi * rx


def border_beams(w, h, rx, colours, dur=9.0, length=170):
    """Light that travels around the card edge (the 'border beam' effect)."""
    bw, bh = w - 2, h - 2
    p = perimeter(bw, bh, rx)
    out = [f'  <style>@keyframes beam {{ to {{ stroke-dashoffset: -{p:.1f}; }} }}</style>']
    for i, colour in enumerate(colours):
        delay = -dur * i / len(colours)
        rect = f'x="1" y="1" width="{bw}" height="{bh}" rx="{rx}"'
        style = f'animation-duration:{dur}s;animation-delay:{delay:.2f}s'
        out.append(
            f'  <rect class="beam" {rect} stroke="{colour}" stroke-width="4" stroke-opacity="0.55" '
            f'stroke-linecap="round" stroke-dasharray="{length * 1.4:.0f} {p - length * 1.4:.1f}" '
            f'filter="url(#glow)" style="{style}"/>'
        )
        out.append(
            f'  <rect class="beam" {rect} stroke="{colour}" stroke-width="1.6" '
            f'stroke-linecap="round" stroke-dasharray="{length} {p - length:.1f}" style="{style}"/>'
        )
    return "\n".join(out) + "\n"


def card_base(w, h, rx):
    return (
        f'  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="{rx}" fill="url(#bg)"/>\n'
    )


def card_edge(w, h, rx):
    return f'  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="{rx}" stroke="url(#edge)" stroke-width="1.2"/>\n'


def text_w(s, size, k=0.56):
    """Rough proportional-font width estimate, for laying out chips."""
    return len(s) * size * k


def write(name, content):
    path = ASSETS / name
    path.write_text(content, encoding="utf-8", newline="\n")
    print(f"wrote {path.relative_to(ASSETS.parent)}")


# ----------------------------------------------------------------- hero ----
def build_hero():
    w, h, rx = 900, 280, 20

    roles = "\n".join(
        f'    <text class="role r{i + 1}" x="240" y="190" font-size="22" font-weight="600" fill="url(#accent)">{escape(r)}</text>'
        for i, r in enumerate(ROLES)
    )

    # code card: each line is revealed character by character (SMIL, discrete steps)
    font, cw = 12, 12 * MONO_CHAR
    x0, indent_px, clip_x = 662, 2 * cw, 655
    t, per_char, gap = 1.1, 0.04, 0.12
    code, clips = [], []
    for i, (indent, parts) in enumerate(CODE_LINES):
        y = 116 + i * 19
        x = x0 + indent * indent_px
        n = sum(len(s) for s, _ in parts)
        widths = [0] + [x - clip_x + k * cw + (6 if k == n else 0) for k in range(1, n + 1)]
        dur = per_char * len(widths)
        clips.append(
            f'    <clipPath id="type{i}"><rect x="{clip_x}" y="{y - 14}" width="0" height="19">'
            f'<animate attributeName="width" values="{";".join(f"{v:.1f}" for v in widths)}" '
            f'calcMode="discrete" begin="{t:.2f}s" dur="{dur:.2f}s" fill="freeze"/></rect></clipPath>'
        )
        spans = "".join(f'<tspan fill="{CODE_COLOURS[c]}">{escape(s)}</tspan>' for s, c in parts)
        code.append(
            f'        <text x="648" y="{y}" text-anchor="end" fill="{T["dim"]}">{i + 1}</text>'
            f'<text x="{x}" y="{y}" clip-path="url(#type{i})" xml:space="preserve">{spans}</text>'
        )
        t += dur + gap
        last = (x, y, n)
    caret_x = last[0] + last[2] * cw + 3
    caret_y = last[1] - 11
    code = "\n".join(code)
    clips = "\n".join(clips)

    svg = svg_open(
        w, h,
        "Vinoth Kumar — Full Stack Engineer & Backend Architect",
        "Animated profile banner: Vinoth Kumar, Full Stack Engineer and Backend Architect, "
        "Coimbatore, India, Abn Consultancy Services. Stack: Next.js, React, ASP.NET Core, Node.js, "
        "PostgreSQL, SQL Server.",
    )
    svg += f"""  <defs>{card_defs(w, h, rx)}
    <linearGradient id="accent" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{T['indigo_pale']}"/>
      <stop offset="0.5" stop-color="{T['indigo_soft']}"/>
      <stop offset="1" stop-color="{T['cyan']}"/>
    </linearGradient>
    <linearGradient id="ringGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{T['indigo']}"/>
      <stop offset="1" stop-color="{T['cyan']}"/>
    </linearGradient>
    <radialGradient id="monoGlow" cx="0.5" cy="0.35" r="0.7">
      <stop offset="0" stop-color="{T['indigo']}" stop-opacity="0.35"/>
      <stop offset="1" stop-color="{T['indigo']}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="nameGrad" x1="0" y1="0" x2="560" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#F8FAFC"/>
      <stop offset="0.42" stop-color="#F8FAFC"/>
      <stop offset="0.5" stop-color="{T['indigo_pale']}"/>
      <stop offset="0.58" stop-color="#F8FAFC"/>
      <stop offset="1" stop-color="#F8FAFC"/>
      <animateTransform attributeName="gradientTransform" type="translate" values="-560 0;560 0" dur="7s" begin="1.5s" repeatCount="indefinite"/>
    </linearGradient>
    <clipPath id="nameWipe"><rect x="228" y="98" width="0" height="66">
      <animate attributeName="width" values="0;440" keyTimes="0;1" calcMode="spline" keySplines=".2 .8 .2 1" begin="0.35s" dur="1.1s" fill="freeze"/>
    </rect></clipPath>
    <linearGradient id="scan" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{T['cyan']}" stop-opacity="0"/>
      <stop offset="0.5" stop-color="{T['cyan']}"/>
      <stop offset="1" stop-color="{T['cyan']}" stop-opacity="0"/>
    </linearGradient>
    <pattern id="grid" width="28" height="28" patternUnits="userSpaceOnUse">
      <path d="M28 0H0V28" stroke="{T['grid']}" stroke-opacity="0.22"/>
    </pattern>
    <radialGradient id="gridFade" cx="0.3" cy="0.45" r="0.75">
      <stop offset="0" stop-color="#fff" stop-opacity="0.9"/>
      <stop offset="1" stop-color="#fff" stop-opacity="0"/>
    </radialGradient>
    <mask id="gridMask" maskUnits="userSpaceOnUse" x="0" y="0" width="{w}" height="{h}">
      <rect width="{w}" height="{h}" fill="url(#gridFade)"/>
    </mask>
{clips}
  </defs>
  <style>{BASE_CSS}
    .d1 {{ animation-delay: .15s; }} .d2 {{ animation-delay: .3s; }} .d3 {{ animation-delay: .45s; }} .d4 {{ animation-delay: .6s; }}
    .grid {{ animation: drift 8s linear infinite; }}
    .orb {{ animation: floatA 14s ease-in-out infinite; }}
    .orb.b {{ animation-name: floatB; animation-duration: 16s; }}
    .orb.c {{ animation-duration: 18s; animation-direction: reverse; }}
    .ring {{ transform-box: fill-box; transform-origin: center; animation: spin 12s linear infinite; }}
    .ring.slow {{ animation-duration: 28s; animation-direction: reverse; }}
    .ping {{ transform-box: fill-box; transform-origin: center; animation: ping 2s cubic-bezier(0,0,.2,1) infinite; }}
    .role {{ opacity: 0; animation: role 12s ease-in-out infinite; }}
    .r1 {{ animation-delay: .6s; }} .r2 {{ animation-delay: 3.6s; }} .r3 {{ animation-delay: 6.6s; }} .r4 {{ animation-delay: 9.6s; }}
    .float {{ animation: bob 6s ease-in-out infinite; }}
    .caret {{ opacity: 0; animation: blink 1s steps(1) infinite; animation-delay: {t:.2f}s; }}
    .scan {{ animation: scan 7s ease-in-out infinite; }}
    @keyframes drift {{ to {{ transform: translate(-28px, -28px); }} }}
    @keyframes floatA {{ 50% {{ transform: translate(36px, 18px); }} }}
    @keyframes floatB {{ 50% {{ transform: translate(-40px, -16px); }} }}
    @keyframes ping {{ 0% {{ transform: scale(1); opacity: .75; }} 80%, 100% {{ transform: scale(2.8); opacity: 0; }} }}
    @keyframes role {{ 0% {{ opacity: 0; transform: translateY(10px); }} 4%, 22% {{ opacity: 1; transform: none; }} 26%, 100% {{ opacity: 0; transform: translateY(-10px); }} }}
    @keyframes roleFade {{ 0% {{ opacity: 0; }} 4%, 22% {{ opacity: 1; }} 26%, 100% {{ opacity: 0; }} }}
    @keyframes bob {{ 50% {{ transform: translateY(-6px); }} }}
    @keyframes scan {{ to {{ transform: translateX(1100px); }} }}
{REDUCED_MOTION}  </style>

{card_base(w, h, rx)}  <g clip-path="url(#clip)">
    <circle class="orb" cx="150" cy="40" r="130" fill="{T['indigo']}" opacity="0.35" filter="url(#soft)"/>
    <circle class="orb b" cx="790" cy="270" r="140" fill="{T['cyan']}" opacity="0.2" filter="url(#soft)"/>
    <circle class="orb c" cx="560" cy="0" r="100" fill="{T['purple']}" opacity="0.16" filter="url(#soft)"/>
    <g mask="url(#gridMask)"><rect class="grid" width="940" height="320" fill="url(#grid)"/></g>
    <rect class="scan" x="-180" y="{h - 4}" width="180" height="2" fill="url(#scan)"/>
  </g>
{card_edge(w, h, rx)}{border_beams(w, h, rx, [T['cyan'], T['indigo_soft']], dur=10)}
  <!-- top row -->
  <g class="in">
    <text x="48" y="44" class="mono" font-size="12" fill="{T['dim']}" letter-spacing="0.5">github.com/<tspan fill="{T['muted']}">Vino1703</tspan></text>
  </g>
  <g class="in d1">
    <rect x="690" y="24" width="170" height="30" rx="15" fill="#052E2B" fill-opacity="0.55" stroke="{T['green']}" stroke-opacity="0.35"/>
    <circle class="ping" cx="710" cy="39" r="4" fill="{T['green']}"/>
    <circle cx="710" cy="39" r="4" fill="{T['green']}"/>
    <text x="723" y="43.5" font-size="12.5" font-weight="600" fill="#A7F3D0">Open to collaborate</text>
  </g>

  <!-- monogram -->
  <g class="in d1">
    <circle class="ring slow" cx="130" cy="158" r="76" stroke="{T['indigo']}" stroke-opacity="0.5" stroke-dasharray="2 7" stroke-linecap="round"/>
    <circle class="ring" cx="130" cy="158" r="67" stroke="url(#ringGrad)" stroke-width="2.5" stroke-linecap="round" stroke-dasharray="150 60 40 171"/>
    <circle cx="130" cy="158" r="56" fill="{T['surface']}" stroke="{T['border']}"/>
    <circle cx="130" cy="158" r="56" fill="url(#monoGlow)"/>
    <text x="130" y="172" text-anchor="middle" font-size="40" font-weight="800" letter-spacing="1" fill="url(#accent)">VK</text>
  </g>

  <!-- name + rotating role -->
  <g class="in d2">
    <text x="240" y="100" class="mono" font-size="13" font-weight="600" letter-spacing="4" fill="{T['cyan']}">HELLO, I'M</text>
  </g>
  <g clip-path="url(#nameWipe)">
    <text x="237" y="150" font-size="50" font-weight="800" letter-spacing="-1" fill="url(#nameGrad)">Vinoth Kumar</text>
  </g>
  <g>
{roles}
  </g>
  <g class="in d4">
    <path d="M246 212a6 6 0 0 0-6 6c0 4.6 6 10.5 6 10.5s6-5.9 6-10.5a6 6 0 0 0-6-6zm0 8.4a2.4 2.4 0 1 1 0-4.8 2.4 2.4 0 0 1 0 4.8z" fill="{T['indigo_soft']}"/>
    <text x="258" y="227" font-size="14" fill="{T['muted']}">Coimbatore, India</text>
    <circle cx="392" cy="222" r="2" fill="#475569"/>
    <rect x="406" y="217" width="15" height="10.5" rx="2" stroke="{T['indigo_soft']}" stroke-width="1.6"/>
    <path d="M410.5 217v-1.6a1.4 1.4 0 0 1 1.4-1.4h3.2a1.4 1.4 0 0 1 1.4 1.4V217" stroke="{T['indigo_soft']}" stroke-width="1.6"/>
    <text x="430" y="227" font-size="14" fill="{T['muted']}">Abn Consultancy Services</text>
  </g>

  <!-- floating code card (typed in) -->
  <g class="in d3">
    <g class="float">
      <rect x="632" y="68" width="228" height="182" rx="12" fill="#0A1020" fill-opacity="0.88" stroke="{T['border']}"/>
      <path d="M632 94h228" stroke="{T['border']}"/>
      <circle cx="648" cy="81" r="4" fill="#F87171" fill-opacity="0.85"/>
      <circle cx="662" cy="81" r="4" fill="#FBBF24" fill-opacity="0.85"/>
      <circle cx="676" cy="81" r="4" fill="{T['green']}" fill-opacity="0.85"/>
      <text x="846" y="85" text-anchor="end" class="mono" font-size="11" fill="{T['dim']}">profile.ts</text>
      <g class="mono" font-size="{font}">
{code}
        <rect class="caret" x="{caret_x:.1f}" y="{caret_y}" width="7" height="14" rx="1" fill="{T['cyan']}"/>
      </g>
    </g>
  </g>
</svg>
"""
    write("hero.svg", svg)


# ------------------------------------------------------------ tech stack ----
ICONS = {
    # each icon is drawn around (0, 0), roughly 20x20, as strokes
    "frontend": '<rect x="-10" y="-8" width="20" height="14" rx="2"/><path d="M-4 10h8M0 6v4"/><path d="M-3.5 -3.5l-2.5 2.5 2.5 2.5M3.5 -3.5l2.5 2.5-2.5 2.5"/>',
    "backend": '<rect x="-10" y="-9" width="20" height="8" rx="2"/><rect x="-10" y="1" width="20" height="8" rx="2"/><path d="M-6 -5h.01M-6 5h.01M-2 -5h.01M-2 5h.01" stroke-width="2.4"/>',
    "database": '<ellipse cx="0" cy="-6.5" rx="9" ry="3.5"/><path d="M-9 -6.5v13c0 1.9 4 3.5 9 3.5s9-1.6 9-3.5v-13"/><path d="M-9 0c0 1.9 4 3.5 9 3.5s9-1.6 9-3.5"/>',
    "devops": '<rect x="-10" y="-8" width="20" height="16" rx="2.5"/><path d="M-5.5 -3l3.5 3-3.5 3M1 3.5h5"/>',
    "bell": '<path d="M-6.5 4.5V-1a6.5 6.5 0 0 1 13 0v5.5l2 2.5h-17z"/><path d="M-2.2 9.5a2.4 2.4 0 0 0 4.4 0M0 -9.5v2"/>',
    "clock": '<circle cx="0" cy="0" r="9"/><path d="M0 -5v5l3.5 2.5"/>',
    "grid": '<rect x="-9" y="-9" width="7.5" height="7.5" rx="1.8"/><rect x="1.5" y="-9" width="7.5" height="7.5" rx="1.8"/><rect x="-9" y="1.5" width="7.5" height="7.5" rx="1.8"/><rect x="1.5" y="1.5" width="7.5" height="7.5" rx="1.8"/>',
    "warehouse": '<path d="M-10 -1.5L0 -9l10 7.5V9h-20z"/><path d="M-5 9V2h10v7M-5 5.5h10"/>',
    "repo": '<path d="M-7 -8.5a1.5 1.5 0 0 1 1.5-1.5H8v15H-5.5A1.5 1.5 0 0 0 -7 6.5zM-7 6.5A1.5 1.5 0 0 1 -5.5 5H8"/><path d="M-3 -5h7"/>',
}

SPARKLE = "M0 -11C1.2 -3.5 3.5 -1.2 11 0 3.5 1.2 1.2 3.5 0 11-1.2 3.5-3.5 1.2-11 0-3.5-1.2-1.2-3.5 0-11Z"


def build_tech_stack():
    w, rx = 900, 20
    col_w, gap, pad = 202, 14, 24
    rows = max(len(c[4]) for c in STACK)
    col_y, item_y0, item_step = 24, 112, 36
    col_h = item_y0 + rows * item_step + 10 - col_y
    ai_y = col_y + col_h + 14
    ai_h = 72
    h = ai_y + ai_h + 24

    cols, clips, sheens = [], [], []
    for ci, (title, sub, icon, colour, items) in enumerate(STACK):
        x = pad + ci * (col_w + gap)
        clips.append(f'    <clipPath id="col{ci}"><rect x="{x}" y="{col_y}" width="{col_w}" height="{col_h}" rx="14"/></clipPath>')
        sheens.append(
            f'    <linearGradient id="sheen{ci}" x1="0" y1="0" x2="1" y2="0">'
            f'<stop offset="0" stop-color="{colour}" stop-opacity="0"/><stop offset="0.5" stop-color="{colour}"/>'
            f'<stop offset="1" stop-color="{colour}" stop-opacity="0"/></linearGradient>'
        )
        item_svg = []
        for ii, item in enumerate(items):
            ry = item_y0 + ii * item_step
            delay = 0.5 + ci * 0.12 + ii * 0.07
            item_svg.append(
                f'      <g class="in" style="animation-delay:{delay:.2f}s">'
                f'<rect x="{x + 18}" y="{ry}" width="{col_w - 36}" height="28" rx="8" fill="{T["surface_2"]}" stroke="{T["border"]}"/>'
                f'<circle cx="{x + 32}" cy="{ry + 14}" r="3.5" fill="{colour}"/>'
                f'<text x="{x + 44}" y="{ry + 18.5}" font-size="13" font-weight="500" fill="{T["text_soft"]}">{escape(item)}</text></g>'
            )
        cols.append(f"""
  <g class="in" style="animation-delay:{0.1 + ci * 0.12:.2f}s">
    <rect x="{x}" y="{col_y}" width="{col_w}" height="{col_h}" rx="14" fill="{T['surface']}" fill-opacity="0.75" stroke="{T['border']}"/>
    <g clip-path="url(#col{ci})">
      <rect x="{x}" y="{col_y}" width="{col_w}" height="3" fill="{colour}" fill-opacity="0.35"/>
      <rect class="sheen" style="animation-delay:{ci * 0.6:.1f}s" x="{x - 90}" y="{col_y}" width="90" height="3" fill="url(#sheen{ci})"/>
    </g>
    <rect x="{x + 18}" y="44" width="38" height="38" rx="10" fill="{colour}" fill-opacity="0.12" stroke="{colour}" stroke-opacity="0.4"/>
    <g transform="translate({x + 37} 63)" stroke="{colour}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{ICONS[icon]}</g>
    <text x="{x + 68}" y="60" font-size="16" font-weight="700" fill="{T['text']}">{escape(title)}</text>
    <text x="{x + 68}" y="78" font-size="11.5" fill="{T['dim']}">{escape(sub)}</text>
    <path d="M{x + 18} 98H{x + col_w - 18}" stroke="{T['border']}"/>
{chr(10).join(item_svg)}
  </g>""")

    # AI workflow strip: chips laid out from the right edge
    ai_w = w - 2 * pad
    chips, cx_right = [], pad + ai_w - 18
    widths = [text_w(t, 13) + 34 for t in AI_TOOLS]
    x = cx_right - sum(widths) - 10 * (len(widths) - 1)
    for i, (tool, cwid) in enumerate(zip(AI_TOOLS, widths)):
        cy = ai_y + ai_h / 2
        chips.append(
            f'    <g class="in" style="animation-delay:{1.0 + i * 0.1:.2f}s">'
            f'<rect x="{x:.1f}" y="{cy - 15}" width="{cwid:.1f}" height="30" rx="15" fill="{T["surface_2"]}" stroke="url(#aiEdge)"/>'
            f'<rect class="pulse" style="animation-delay:{i * 0.6:.1f}s" x="{x:.1f}" y="{cy - 15}" width="{cwid:.1f}" height="30" rx="15" stroke="{T["cyan"]}" stroke-opacity="0.9"/>'
            f'<path transform="translate({x + 16:.1f} {cy}) scale(0.42)" d="{SPARKLE}" fill="url(#aiGrad)"/>'
            f'<text x="{x + 27:.1f}" y="{cy + 4.5}" font-size="13" font-weight="600" fill="{T["text"]}">{escape(tool)}</text></g>'
        )
        x += cwid + 10
    chips = "\n".join(chips)

    svg = svg_open(
        w, h, "Tech stack",
        "Frontend: " + ", ".join(STACK[0][4]) + ". Backend: " + ", ".join(STACK[1][4]) +
        ". Data: " + ", ".join(STACK[2][4]) + ". DevOps and tools: " + ", ".join(STACK[3][4]) +
        ". AI-powered workflow: " + ", ".join(AI_TOOLS) + ".",
    )
    svg += f"""  <defs>{card_defs(w, h, rx)}
{chr(10).join(clips)}
{chr(10).join(sheens)}
    <linearGradient id="aiGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{T['indigo_pale']}"/><stop offset="0.5" stop-color="{T['purple']}"/><stop offset="1" stop-color="{T['cyan']}"/>
    </linearGradient>
    <linearGradient id="aiEdge" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{T['indigo']}" stop-opacity="0.6"/><stop offset="1" stop-color="{T['cyan']}" stop-opacity="0.6"/>
    </linearGradient>
    <linearGradient id="aiBg" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{T['indigo']}" stop-opacity="0.16"/><stop offset="0.6" stop-color="{T['purple']}" stop-opacity="0.08"/><stop offset="1" stop-color="{T['cyan']}" stop-opacity="0.12"/>
    </linearGradient>
    <linearGradient id="spot" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="0.5" stop-color="#fff" stop-opacity="0.05"/><stop offset="1" stop-color="#fff" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <style>{BASE_CSS}
    .sheen {{ animation: sheen 4s ease-in-out infinite; }}
    @keyframes sheen {{ 0% {{ transform: translateX(0); }} 60%, 100% {{ transform: translateX({col_w + 90}px); }} }}
    .orb {{ animation: orb 16s ease-in-out infinite; }}
    @keyframes orb {{ 50% {{ transform: translate(-60px, 20px); }} }}
    .spot {{ animation: spot 9s ease-in-out infinite; animation-delay: 1.5s; }}
    @keyframes spot {{ 0% {{ transform: translateX(0) skewX(-20deg); }} 45%, 100% {{ transform: translateX({w + 400}px) skewX(-20deg); }} }}
    .pulse {{ opacity: 0; animation: pulse 2.4s ease-in-out infinite; }}
    @keyframes pulse {{ 0%, 100% {{ opacity: 0; }} 25% {{ opacity: 1; }} 50% {{ opacity: 0; }} }}
    .twinkle {{ transform-box: fill-box; transform-origin: center; animation: twinkle 3s ease-in-out infinite; }}
    @keyframes twinkle {{ 50% {{ transform: scale(.8) rotate(45deg); }} }}
{REDUCED_MOTION}  </style>

{card_base(w, h, rx)}  <g clip-path="url(#clip)">
    <circle class="orb" cx="760" cy="20" r="120" fill="{T['indigo']}" opacity="0.22" filter="url(#soft)"/>
    <circle cx="120" cy="{h}" r="120" fill="{T['cyan']}" opacity="0.12" filter="url(#soft)"/>
    <rect class="spot" x="-300" y="0" width="200" height="{h}" fill="url(#spot)"/>
  </g>
{card_edge(w, h, rx)}{border_beams(w, h, rx, [T['cyan'], T['indigo_soft']], dur=12, length=200)}{''.join(cols)}

  <!-- AI-powered workflow -->
  <g class="in" style="animation-delay:.8s">
    <rect x="{pad}" y="{ai_y}" width="{ai_w}" height="{ai_h}" rx="14" fill="{T['surface']}" fill-opacity="0.8"/>
    <rect x="{pad}" y="{ai_y}" width="{ai_w}" height="{ai_h}" rx="14" fill="url(#aiBg)" stroke="url(#aiEdge)"/>
    <rect x="{pad + 18}" y="{ai_y + 17}" width="38" height="38" rx="10" fill="{T['purple']}" fill-opacity="0.14" stroke="{T['purple']}" stroke-opacity="0.45"/>
    <g transform="translate({pad + 37} {ai_y + 36})"><path class="twinkle" d="{SPARKLE}" fill="url(#aiGrad)"/></g>
    <text x="{pad + 70}" y="{ai_y + 33}" font-size="16" font-weight="700" fill="{T['text']}">AI-Powered Workflow</text>
    <text x="{pad + 70}" y="{ai_y + 51}" font-size="11.5" fill="{T['dim']}">AI pair programming &amp; agents</text>
  </g>
{chips}
</svg>
"""
    write("tech-stack.svg", svg)


# ---------------------------------------------------------- project cards ----
LOCK = '<rect x="-5.5" y="-1.5" width="11" height="8.5" rx="2"/><path d="M-3.5 -1.5v-2.5a3.5 3.5 0 0 1 7 0v2.5"/>'
ARROW = '<path d="M-5 5L5 -5M-3 -5h8v8"/>'


def build_card(p, kind):
    # work cards sit 2-up, public repos 3-up
    w, h, rx = (440 if kind == "work" else 290), 170, 16
    dfs = 13.5 if kind == "work" else 13
    a = p["accent"]
    fy = 138  # footer centre line
    footer, x = [], 24
    if kind == "repo" and p.get("lang"):
        lname, lcol = p["lang"]
        footer.append(f'<circle cx="{x + 5}" cy="{fy}" r="5" fill="{lcol}"/>')
        footer.append(f'<text x="{x + 16}" y="{fy + 4.5}" font-size="13" fill="{T["text_soft"]}">{escape(lname)}</text>')
        x += 16 + text_w(lname, 13) + 16
    for tag in p["tags"]:
        cw = text_w(tag, 11.5, 0.6) + 20
        footer.append(
            f'<rect x="{x:.1f}" y="{fy - 12}" width="{cw:.1f}" height="24" rx="12" fill="{a}" fill-opacity="0.1" stroke="{a}" stroke-opacity="0.35"/>'
            f'<text x="{x + cw / 2:.1f}" y="{fy + 4}" text-anchor="middle" class="mono" font-size="11.5" fill="{a}">{escape(tag)}</text>'
        )
        x += cw + 8
    if kind == "work":
        pw = 96
        px = w - 24 - pw
        footer.append(
            f'<rect x="{px}" y="{fy - 12}" width="{pw}" height="24" rx="12" fill="{T["green"]}" fill-opacity="0.1" stroke="{T["green"]}" stroke-opacity="0.35"/>'
            f'<circle cx="{px + 14}" cy="{fy}" r="3.5" fill="{T["green"]}"/>'
            f'<text x="{px + 24}" y="{fy + 4}" font-size="11.5" font-weight="600" fill="#A7F3D0">Client Work</text>'
        )
    footer = "\n    ".join(footer)

    desc = "\n    ".join(
        f'<text x="24" y="{90 + i * 21}" font-size="{dfs}" fill="{T["muted"]}">{escape(line)}</text>'
        for i, line in enumerate(p["desc"])
    )
    corner = LOCK if kind == "work" else ARROW
    icon = ICONS[p.get("icon", "repo")]

    svg = svg_open(w, h, p["name"], f"{p['sub']}. " + " ".join(p["desc"]))
    svg += f"""  <defs>{card_defs(w, h, rx)}
  </defs>
  <style>{BASE_CSS}
    .orb {{ animation: orb 10s ease-in-out infinite; }}
    @keyframes orb {{ 50% {{ transform: translate(-30px, 20px); }} }}
    .arrow {{ animation: nudge 2.4s ease-in-out infinite; }}
    @keyframes nudge {{ 50% {{ transform: translate(2px, -2px); }} }}
{REDUCED_MOTION}  </style>

{card_base(w, h, rx)}  <g clip-path="url(#clip)">
    <circle class="orb" cx="{w - 20}" cy="10" r="90" fill="{a}" opacity="0.2" filter="url(#soft)"/>
  </g>
  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="{rx}" stroke="{T['border']}" stroke-width="1.5"/>
{border_beams(w, h, rx, [a], dur=7, length=120)}
  <g class="in">
    <rect x="24" y="22" width="36" height="36" rx="10" fill="{a}" fill-opacity="0.12" stroke="{a}" stroke-opacity="0.4"/>
    <g transform="translate(42 40) scale(0.9)" stroke="{a}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{icon}</g>
    <text x="72" y="38" font-size="16.5" font-weight="700" fill="{T['text']}">{escape(p['name'])}</text>
    <text x="72" y="55" class="mono" font-size="11" fill="{T['dim']}">{escape(p['sub'])}</text>
    <g class="{'' if kind == 'work' else 'arrow'}"><g transform="translate({w - 32} 34)" stroke="{T['dim']}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{corner}</g></g>
  </g>
  <g class="in" style="animation-delay:.15s">
    {desc}
  </g>
  <g class="in" style="animation-delay:.3s">
    {footer}
  </g>
</svg>
"""
    write(p["file"], svg)


# ---------------------------------------------------------- architecture ----
LAYERS = '<path d="M0 -9l10 5-10 5-10-5z"/><path d="M-10 0.5l10 5 10-5"/><path d="M-10 5l10 5 10-5"/>'
CHECK = '<path d="M-3.5 0l2.5 2.5 4.5-5"/>'
ARCH_REDUCED = """
    @media (prefers-reduced-motion: reduce) {
      .packet { display: none; }
      .flow, .knob, .track, .glow { animation: none !important; }
    }
"""


def build_architecture():
    w, h, rx = 900, 340, 20
    A = ARCH
    core_x, core_y, core_w, core_h = 36, 112, 210, 128
    cfg_x, cfg_y, cfg_w, cfg_h = 318, 100, 236, 152
    cl_x, cl_w, cl_h, cl_y0, cl_step = 620, 244, 38, 96, 44
    mid_y = 176

    # core chips
    cx, core_chips = core_x + 20, []
    for c in A["core"][2]:
        cw = text_w(c, 11, 0.62) + 18
        core_chips.append(
            f'<rect x="{cx:.1f}" y="200" width="{cw:.1f}" height="22" rx="11" fill="{T["indigo"]}" fill-opacity="0.12" stroke="{T["indigo"]}" stroke-opacity="0.4"/>'
            f'<text x="{cx + cw / 2:.1f}" y="215" text-anchor="middle" class="mono" font-size="11" fill="{T["indigo_pale"]}">{escape(c)}</text>'
        )
        cx += cw + 6
    core_chips = "".join(core_chips)

    # configuration switches
    switches = []
    for i, label in enumerate(A["switches"]):
        sy = 170 + i * 28
        d = 1.2 + i * 0.7
        switches.append(
            f'    <text x="{cfg_x + 20}" y="{sy + 4.5}" font-size="12.5" fill="{T["text_soft"]}">{escape(label)}</text>'
            f'<rect class="track" style="animation-delay:{d:.1f}s" x="{cfg_x + cfg_w - 48}" y="{sy - 7}" width="28" height="14" rx="7"/>'
            f'<circle class="knob" style="animation-delay:{d:.1f}s" cx="{cfg_x + cfg_w - 27}" cy="{sy}" r="5" fill="#F8FAFC"/>'
        )
    switches = "\n".join(switches)

    # client nodes + connectors + packets
    clients, wires, packets = [], [], []
    sig = [(46, 30, 38), (30, 44, 24), (40, 22, 46), (24, 40, 34)]
    for i, (name, sector, colour) in enumerate(A["clients"]):
        y = cl_y0 + i * cl_step
        cy = y + cl_h / 2
        path = f"M{cfg_x + cfg_w} {mid_y}C{cfg_x + cfg_w + 36} {mid_y} {cl_x - 36} {cy} {cl_x} {cy}"
        wires.append(f'  <path id="wire{i}" class="flow" d="{path}" stroke="#334155" stroke-width="1.5" stroke-dasharray="4 5"/>')
        packets.append(
            f'  <circle class="packet" r="3.5" fill="{colour}" opacity="0">'
            f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.1;.85;1" dur="2.4s" begin="{1.6 + i * 0.6:.1f}s" repeatCount="indefinite"/>'
            f'<animateMotion dur="2.4s" begin="{1.6 + i * 0.6:.1f}s" repeatCount="indefinite"><mpath xlink:href="#wire{i}"/></animateMotion></circle>'
        )
        bars = "".join(
            f'<rect x="{cl_x + 150}" y="{y + 9 + k * 7.5}" width="{bw}" height="4" rx="2" fill="{colour}" fill-opacity="{0.75 - k * 0.2:.2f}"/>'
            for k, bw in enumerate(sig[i % len(sig)])
        )
        clients.append(
            f'  <g class="in" style="animation-delay:{0.7 + i * 0.12:.2f}s">'
            f'<rect x="{cl_x}" y="{y}" width="{cl_w}" height="{cl_h}" rx="10" fill="{T["surface"]}" fill-opacity="0.85" stroke="{T["border"]}"/>'
            f'<rect x="{cl_x + 1}" y="{y + 9}" width="3" height="20" rx="1.5" fill="{colour}"/>'
            f'<text x="{cl_x + 16}" y="{y + 17}" font-size="13" font-weight="700" fill="{T["text"]}">{escape(name)}</text>'
            f'<text x="{cl_x + 16}" y="{y + 31}" class="mono" font-size="10.5" fill="{T["dim"]}">{escape(sector)}</text>'
            f'{bars}'
            f'<circle class="ping" style="animation-delay:{i * 0.5:.1f}s" cx="{cl_x + cl_w - 18}" cy="{cy}" r="3.5" fill="{T["green"]}"/>'
            f'<circle cx="{cl_x + cl_w - 18}" cy="{cy}" r="3.5" fill="{T["green"]}"/></g>'
        )
    core_wire = f"M{core_x + core_w} {mid_y}H{cfg_x}"
    packets.append(
        f'  <circle class="packet" r="4" fill="{T["cyan"]}" opacity="0">'
        f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.1;.85;1" dur="1.4s" begin="1.2s" repeatCount="indefinite"/>'
        f'<animateMotion dur="1.4s" begin="1.2s" repeatCount="indefinite"><mpath xlink:href="#coreWire"/></animateMotion></circle>'
    )

    # outcome chips, centred
    widths = [text_w(o, 12.5, 0.55) + 42 for o in A["outcomes"]]
    total = sum(widths) + 10 * (len(widths) - 1)
    ox, outcomes = (w - total) / 2, []
    for i, (o, ow) in enumerate(zip(A["outcomes"], widths)):
        outcomes.append(
            f'  <g class="in" style="animation-delay:{1.1 + i * 0.1:.2f}s">'
            f'<rect x="{ox:.1f}" y="288" width="{ow:.1f}" height="30" rx="15" fill="{T["surface_2"]}" stroke="{T["border"]}"/>'
            f'<circle cx="{ox + 17:.1f}" cy="303" r="7.5" fill="{T["green"]}" fill-opacity="0.15"/>'
            f'<g transform="translate({ox + 17:.1f} 303)" stroke="{T["green"]}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{CHECK}</g>'
            f'<text x="{ox + 31:.1f}" y="307.5" font-size="12.5" font-weight="500" fill="{T["text_soft"]}">{escape(o)}</text></g>'
        )
        ox += ow + 10

    svg = svg_open(
        w, h, "Configuration-driven platform architecture",
        "One standard product serves many customers. A configuration layer tailors screens, workflows, "
        "reports and access for each client, with no code forks.",
    )
    svg += f"""  <defs>{card_defs(w, h, rx)}
    <path id="coreWire" d="{core_wire}"/>
    <linearGradient id="coreFill" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{T['indigo']}" stop-opacity="0.22"/><stop offset="1" stop-color="{T['surface']}" stop-opacity="0.9"/>
    </linearGradient>
    <linearGradient id="cfgFill" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{T['purple']}" stop-opacity="0.16"/><stop offset="1" stop-color="{T['surface']}" stop-opacity="0.9"/>
    </linearGradient>
  </defs>
  <style>{BASE_CSS}
    .orb {{ animation: orb 16s ease-in-out infinite; }}
    @keyframes orb {{ 50% {{ transform: translate(-50px, 25px); }} }}
    .flow {{ animation: flow 1.2s linear infinite; }}
    @keyframes flow {{ to {{ stroke-dashoffset: -9; }} }}
    .ping {{ transform-box: fill-box; transform-origin: center; animation: ping 2.2s cubic-bezier(0,0,.2,1) infinite; }}
    @keyframes ping {{ 0% {{ transform: scale(1); opacity: .7; }} 80%, 100% {{ transform: scale(2.6); opacity: 0; }} }}
    .track {{ fill: {T['cyan']}; fill-opacity: .55; animation: track 7s ease-in-out infinite; }}
    @keyframes track {{ 0%, 8% {{ fill: #334155; }} 16%, 88% {{ fill: {T['cyan']}; }} 96%, 100% {{ fill: #334155; }} }}
    .knob {{ animation: knob 7s ease-in-out infinite; }}
    @keyframes knob {{ 0%, 8% {{ transform: translateX(-14px); }} 16%, 88% {{ transform: none; }} 96%, 100% {{ transform: translateX(-14px); }} }}
    .glow {{ animation: glow 3.2s ease-in-out infinite; }}
    @keyframes glow {{ 50% {{ stroke-opacity: .9; }} }}
{REDUCED_MOTION}{ARCH_REDUCED}  </style>

{card_base(w, h, rx)}  <g clip-path="url(#clip)">
    <circle class="orb" cx="780" cy="30" r="130" fill="{T['indigo']}" opacity="0.2" filter="url(#soft)"/>
    <circle cx="420" cy="{h}" r="130" fill="{T['purple']}" opacity="0.12" filter="url(#soft)"/>
  </g>
{card_edge(w, h, rx)}{border_beams(w, h, rx, [T['indigo_soft'], T['cyan']], dur=12, length=200)}
  <g class="in">
    <text x="36" y="46" class="mono" font-size="12" letter-spacing="2" fill="{T['cyan']}">{escape(A['kicker'])}</text>
    <text x="36" y="76" font-size="22" font-weight="800" fill="{T['text']}">{escape(A['title'])}</text>
  </g>

  <!-- wires -->
  <path class="flow" d="{core_wire}" stroke="#334155" stroke-width="1.5" stroke-dasharray="4 5"/>
{chr(10).join(wires)}

  <!-- core -->
  <g class="in" style="animation-delay:.3s">
    <rect x="{core_x}" y="{core_y}" width="{core_w}" height="{core_h}" rx="16" fill="url(#coreFill)" stroke="{T['indigo']}" stroke-opacity="0.45"/>
    <rect class="glow" x="{core_x}" y="{core_y}" width="{core_w}" height="{core_h}" rx="16" stroke="{T['indigo_soft']}" stroke-opacity="0.15" stroke-width="2"/>
    <rect x="{core_x + 20}" y="{core_y + 20}" width="40" height="40" rx="11" fill="{T['indigo']}" fill-opacity="0.15" stroke="{T['indigo']}" stroke-opacity="0.45"/>
    <g transform="translate({core_x + 40} {core_y + 40})" stroke="{T['indigo_pale']}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{LAYERS}</g>
    <text x="{core_x + 72}" y="{core_y + 37}" font-size="14" font-weight="700" fill="{T['text']}">{escape(A['core'][0])}</text>
    <text x="{core_x + 72}" y="{core_y + 54}" class="mono" font-size="11" fill="{T['dim']}">{escape(A['core'][1])}</text>
    {core_chips}
  </g>

  <!-- configuration layer -->
  <g class="in" style="animation-delay:.5s">
    <rect x="{cfg_x}" y="{cfg_y}" width="{cfg_w}" height="{cfg_h}" rx="16" fill="url(#cfgFill)" stroke="{T['purple']}" stroke-opacity="0.45"/>
    <text x="{cfg_x + 20}" y="{cfg_y + 30}" font-size="14" font-weight="700" fill="{T['text']}">{escape(A['config_title'])}</text>
    <text x="{cfg_x + 20}" y="{cfg_y + 47}" class="mono" font-size="10.5" fill="{T['dim']}">tailored per client</text>
{switches}
  </g>

  <!-- clients -->
{chr(10).join(clients)}

  <!-- data packets -->
{chr(10).join(packets)}

  <!-- outcomes -->
{chr(10).join(outcomes)}
</svg>
"""
    write("architecture.svg", svg)


# ------------------------------------------------------- featured product ----
RECEIPT = '<path d="M-7 -10h14v20l-3.5-2-3.5 2-3.5-2-3.5 2z"/><path d="M-3.5 -5h7M-3.5 -1h7M-3.5 3h4"/>'


def build_featured():
    w, h, rx = 900, 224, 20
    p = FEATURED
    a = p["accent"]
    bx = round(92 + text_w(p["name"], 22, 0.6) + 16)  # badge sits after the title

    tags, x = [], 32
    for tag in p["tags"]:
        cw = text_w(tag, 11.5, 0.6) + 22
        tags.append(
            f'<rect x="{x:.1f}" y="178" width="{cw:.1f}" height="26" rx="13" fill="{a}" fill-opacity="0.1" stroke="{a}" stroke-opacity="0.35"/>'
            f'<text x="{x + cw / 2:.1f}" y="195" text-anchor="middle" class="mono" font-size="11.5" fill="{a}">{escape(tag)}</text>'
        )
        x += cw + 8
    tags = "".join(tags)
    desc = "\n    ".join(
        f'<text x="32" y="{114 + i * 21}" font-size="14" fill="{T["muted"]}">{escape(line)}</text>'
        for i, line in enumerate(p["desc"])
    )

    # invoice mock
    ix, iy, iw, ih = 576, 22, 292, 180
    n = len(p["industries"])
    cyc = 2.5 * n
    inds = "\n".join(
        f'    <text class="ind" style="animation-delay:{0.8 + i * 2.5:.1f}s" x="{ix + iw - 52}" y="{iy + 30}" text-anchor="middle" font-size="11.5" font-weight="600" fill="{a}">{escape(name)}</text>'
        for i, name in enumerate(p["industries"])
    )
    rows = [(96, "₹ 240.00"), (70, "₹ 560.00"), (118, "₹ 200.00")]
    row_svg = "\n".join(
        f'    <g class="fade" style="animation-delay:{0.9 + i * 0.25:.2f}s">'
        f'<rect class="grow" style="animation-delay:{0.9 + i * 0.25:.2f}s" x="{ix + 18}" y="{iy + 58 + i * 22}" width="{bw}" height="8" rx="4" fill="#334155"/>'
        f'<rect x="{ix + 158}" y="{iy + 58 + i * 22}" width="18" height="8" rx="4" fill="#273349"/>'
        f'<text x="{ix + iw - 18}" y="{iy + 66 + i * 22}" text-anchor="end" class="mono" font-size="11" fill="{T["text_soft"]}">{amt}</text></g>'
        for i, (bw, amt) in enumerate(rows)
    )
    qr_cells = [(0, 0), (1, 0), (3, 0), (0, 1), (2, 1), (3, 1), (1, 2), (2, 2), (0, 3), (2, 3), (3, 3)]
    qr = "".join(
        f'<rect x="{ix + 18 + cx * 7}" y="{iy + 136 + cy * 7}" width="6" height="6" rx="1" fill="{T["text_soft"]}" fill-opacity="0.7"/>'
        for cx, cy in qr_cells
    )

    svg = svg_open(w, h, p["name"], f"{p['sub']}. " + " ".join(p["desc"]) + " Stack: " + ", ".join(p["tags"]) + ".")
    svg += f"""  <defs>{card_defs(w, h, rx)}
    <linearGradient id="totalGrad" x1="0" y1="0" x2="120" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="{a}"/><stop offset="0.45" stop-color="{a}"/><stop offset="0.5" stop-color="#F8FAFC"/><stop offset="0.55" stop-color="{a}"/><stop offset="1" stop-color="{a}"/>
      <animateTransform attributeName="gradientTransform" type="translate" values="{ix + 100} 0;{ix + 400} 0" dur="4s" begin="2s" repeatCount="indefinite"/>
    </linearGradient>
  </defs>
  <style>{BASE_CSS}
    .orb {{ animation: orb 14s ease-in-out infinite; }}
    @keyframes orb {{ 50% {{ transform: translate(-60px, 20px); }} }}
    .ind {{ opacity: 0; animation: ind {cyc:.1f}s ease-in-out infinite; }}
    @keyframes ind {{ 0% {{ opacity: 0; }} {100 / n * 0.12:.1f}%, {100 / n * 0.88:.1f}% {{ opacity: 1; }} {100 / n:.1f}%, 100% {{ opacity: 0; }} }}
    .grow {{ transform-box: fill-box; transform-origin: left; animation: grow .8s cubic-bezier(.2,.8,.2,1) both; }}
    @keyframes grow {{ from {{ transform: scaleX(0); }} }}
    .float {{ animation: bob 7s ease-in-out infinite; }}
    @keyframes bob {{ 50% {{ transform: translateY(-5px); }} }}
    .ping {{ transform-box: fill-box; transform-origin: center; animation: ping 2s cubic-bezier(0,0,.2,1) infinite; }}
    @keyframes ping {{ 0% {{ transform: scale(1); opacity: .75; }} 80%, 100% {{ transform: scale(2.6); opacity: 0; }} }}
{REDUCED_MOTION}    @media (prefers-reduced-motion: reduce) {{ .grow {{ animation: none !important; }} }}
  </style>

{card_base(w, h, rx)}  <g clip-path="url(#clip)">
    <circle class="orb" cx="720" cy="20" r="140" fill="{a}" opacity="0.16" filter="url(#soft)"/>
    <circle cx="80" cy="{h}" r="120" fill="{T['indigo']}" opacity="0.2" filter="url(#soft)"/>
  </g>
{card_edge(w, h, rx)}{border_beams(w, h, rx, [a, T['indigo_soft']], dur=11, length=190)}
  <g class="in">
    <rect x="32" y="28" width="46" height="46" rx="12" fill="{a}" fill-opacity="0.12" stroke="{a}" stroke-opacity="0.45"/>
    <g transform="translate(55 51) scale(1.1)" stroke="{a}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{RECEIPT}</g>
    <text x="92" y="52" font-size="22" font-weight="800" fill="{T['text']}">{escape(p['name'])}</text>
    <text x="92" y="70" class="mono" font-size="11.5" fill="{T['dim']}">{escape(p['sub'])}</text>
    <rect x="{bx}" y="34" width="84" height="24" rx="12" fill="{T['green']}" fill-opacity="0.1" stroke="{T['green']}" stroke-opacity="0.35"/>
    <circle class="ping" cx="{bx + 15}" cy="46" r="3.5" fill="{T['green']}"/><circle cx="{bx + 15}" cy="46" r="3.5" fill="{T['green']}"/>
    <text x="{bx + 25}" y="50" font-size="11.5" font-weight="600" fill="#A7F3D0">{escape(p['badge'])}</text>
  </g>
  <g class="in" style="animation-delay:.15s">
    {desc}
  </g>
  <g class="in" style="animation-delay:.3s">{tags}</g>

  <!-- invoice mock: the industry label rotates to show per-business configuration -->
  <g class="in" style="animation-delay:.4s">
   <g class="float">
    <rect x="{ix}" y="{iy}" width="{iw}" height="{ih}" rx="12" fill="#0A1020" fill-opacity="0.92" stroke="{T['border']}"/>
    <text x="{ix + 18}" y="{iy + 30}" class="mono" font-size="11" font-weight="700" letter-spacing="1.5" fill="{T['text_soft']}">TAX INVOICE</text>
    <rect x="{ix + iw - 92}" y="{iy + 15}" width="80" height="22" rx="11" fill="{a}" fill-opacity="0.1" stroke="{a}" stroke-opacity="0.35"/>
{inds}
    <path d="M{ix + 18} {iy + 44}H{ix + iw - 18}" stroke="{T['border']}"/>
{row_svg}
    <path d="M{ix + 18} {iy + 124}H{ix + iw - 18}" stroke="{T['border']}"/>
    {qr}
    <g class="fade" style="animation-delay:1.8s">
      <text x="{ix + 150}" y="{iy + 145}" class="mono" font-size="11" fill="{T['dim']}">GST 18%</text>
      <text x="{ix + iw - 18}" y="{iy + 145}" text-anchor="end" class="mono" font-size="11" fill="{T['text_soft']}">₹ 180.00</text>
      <text x="{ix + 150}" y="{iy + 166}" font-size="13" font-weight="700" fill="{T['text']}">Total</text>
      <text x="{ix + iw - 18}" y="{iy + 166}" text-anchor="end" class="mono" font-size="13" font-weight="700" fill="url(#totalGrad)">₹ 1,180.00</text>
    </g>
   </g>
  </g>
</svg>
"""
    write(p["file"], svg)


# ---------------------------------------------------------------- footer ----
def build_footer():
    w, h, rx = 900, 150, 20
    wave = "M0 70C150 40 300 40 450 70S750 100 900 70S1200 40 1350 70S1650 100 1800 70V160H0Z"
    svg = svg_open(w, h, "Thanks for stopping by", "Animated wave footer with a thank-you note.")
    svg += f"""  <defs>{card_defs(w, h, rx)}
    <linearGradient id="w1" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{T['indigo']}"/><stop offset="1" stop-color="{T['cyan']}"/>
    </linearGradient>
    <linearGradient id="w2" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{T['purple']}"/><stop offset="1" stop-color="{T['indigo']}"/>
    </linearGradient>
  </defs>
  <style>{BASE_CSS}
    .wave {{ animation: wave linear infinite; }}
    .w-a {{ animation-duration: 14s; }}
    .w-b {{ animation-duration: 20s; animation-direction: reverse; }}
    .w-c {{ animation-duration: 26s; }}
    @keyframes wave {{ to {{ transform: translateX(-900px); }} }}
{REDUCED_MOTION}  </style>

{card_base(w, h, rx)}  <g clip-path="url(#clip)">
    <g transform="translate(0 34)"><path class="wave w-c" d="{wave}" fill="url(#w2)" opacity="0.18"/></g>
    <g transform="translate(0 46)"><path class="wave w-b" d="{wave}" fill="url(#w1)" opacity="0.22"/></g>
    <g transform="translate(0 60)"><path class="wave w-a" d="{wave}" fill="url(#w1)" opacity="0.35"/></g>
  </g>
{card_edge(w, h, rx)}
  <g class="in">
    <text x="450" y="56" text-anchor="middle" font-size="20" font-weight="700" fill="{T['text']}">Thanks for stopping by</text>
  </g>
  <g class="in" style="animation-delay:.2s">
    <text x="450" y="82" text-anchor="middle" class="mono" font-size="12.5" letter-spacing="1" fill="{T['muted']}">let's build something reliable together</text>
  </g>
</svg>
"""
    write("footer-wave.svg", svg)


if __name__ == "__main__":
    ASSETS.mkdir(exist_ok=True)
    build_hero()
    build_tech_stack()
    build_architecture()
    build_featured()
    for project in WORK:
        build_card(project, "work")
    for project in REPOS:
        build_card(project, "repo")
    build_footer()
