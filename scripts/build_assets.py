"""Generate the animated SVG assets used by the profile README.

Every colour lives in THEME, so the whole profile can be re-themed from one
place. Run from the repository root:

    python scripts/build_assets.py
"""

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

BASE_CSS = f"""
    text {{ font-family: {SANS}; }}
    .mono, .mono text {{ font-family: {MONO}; }}
    .in {{ opacity: 0; animation: fadeUp .9s cubic-bezier(.2,.8,.2,1) forwards; }}
    .fade {{ opacity: 0; animation: fadeIn .6s ease forwards; }}
    @keyframes fadeUp {{ from {{ opacity: 0; transform: translateY(14px); }} to {{ opacity: 1; transform: none; }} }}
    @keyframes fadeIn {{ to {{ opacity: 1; }} }}
    @keyframes spin {{ to {{ transform: rotate(360deg); }} }}
    @keyframes blink {{ 50% {{ opacity: 0; }} }}
"""

REDUCED_MOTION = """
    @media (prefers-reduced-motion: reduce) {
      * { animation: none !important; }
      .in, .fade, .r1 { opacity: 1 !important; }
    }
"""


def svg_open(w, h, title, desc):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" fill="none" role="img" aria-labelledby="title desc">\n'
        f'  <title id="title">{escape(title)}</title>\n'
        f'  <desc id="desc">{escape(desc)}</desc>\n'
    )


def card_bg_defs(w, h, rx=20):
    return f"""
    <linearGradient id="bg" x1="0" y1="0" x2="{w}" y2="{h}" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="{T['bg_from']}"/>
      <stop offset="0.6" stop-color="{T['bg_mid']}"/>
      <stop offset="1" stop-color="{T['bg_to']}"/>
    </linearGradient>
    <linearGradient id="edge" x1="0" y1="0" x2="{w}" y2="{h}" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="{T['indigo']}" stop-opacity="0.85"/>
      <stop offset="0.5" stop-color="#334155" stop-opacity="0.35"/>
      <stop offset="1" stop-color="{T['cyan']}" stop-opacity="0.85"/>
    </linearGradient>
    <clipPath id="clip"><rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="{rx}"/></clipPath>
    <filter id="soft" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="48"/></filter>
"""


def card_frame(w, h, rx=20):
    return f'  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="{rx}" stroke="url(#edge)" stroke-width="1.5"/>\n'


def write(name, content):
    path = ASSETS / name
    path.write_text(content, encoding="utf-8", newline="\n")
    print(f"wrote {path.relative_to(ASSETS.parent)}")


# ----------------------------------------------------------------- hero ----
def build_hero():
    w, h = 900, 280
    roles = [
        "Full Stack Engineer",
        "Backend Architect",
        "Next.js · Node.js · TypeScript",
        "Building Scalable Systems",
    ]
    role_svg = "\n".join(
        f'    <text class="role r{i + 1}" x="240" y="190" font-size="22" font-weight="600" fill="url(#accent)">{escape(r)}</text>'
        for i, r in enumerate(roles)
    )

    kw, key, st, pun, num = "#C792EA", "#82AAFF", "#C3E88D", "#89DDFF", T["dim"]
    code_lines = [
        f'<tspan fill="{kw}">const</tspan> <tspan fill="{T["text_soft"]}">vinoth</tspan> <tspan fill="{pun}">=</tspan> <tspan fill="{pun}">{{</tspan>',
        f'<tspan x="680" fill="{key}">role</tspan><tspan fill="{pun}">:</tspan> <tspan fill="{st}">"Full Stack"</tspan><tspan fill="{pun}">,</tspan>',
        f'<tspan x="680" fill="{key}">web</tspan><tspan fill="{pun}">:</tspan> <tspan fill="{st}">"Next.js"</tspan><tspan fill="{pun}">,</tspan>',
        f'<tspan x="680" fill="{key}">api</tspan><tspan fill="{pun}">:</tspan> <tspan fill="{st}">"Node · PHP"</tspan><tspan fill="{pun}">,</tspan>',
        f'<tspan x="680" fill="{key}">db</tspan><tspan fill="{pun}">:</tspan> <tspan fill="{st}">"PostgreSQL"</tspan><tspan fill="{pun}">,</tspan>',
        f'<tspan fill="{pun}">}};</tspan>',
    ]
    code_svg = []
    for i, line in enumerate(code_lines):
        y = 125 + i * 19
        delay = 1.0 + i * 0.18
        code_svg.append(
            f'        <g class="fade" style="animation-delay:{delay:.2f}s">'
            f'<text x="648" y="{y}" text-anchor="end" fill="{num}">{i + 1}</text>'
            f'<text x="662" y="{y}">{line}</text></g>'
        )
    code_svg = "\n".join(code_svg)

    svg = svg_open(
        w, h,
        "Vinoth Kumar — Full Stack Engineer & Backend Architect",
        "Animated profile banner: Vinoth Kumar, Full Stack Engineer and Backend Architect, "
        "Coimbatore, India, Abn Consultancy Services.",
    )
    svg += f"""  <defs>{card_bg_defs(w, h)}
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
      <animateTransform attributeName="gradientTransform" type="translate" values="-560 0;560 0" dur="7s" repeatCount="indefinite"/>
    </linearGradient>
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
  </defs>
  <style>{BASE_CSS}
    .d1 {{ animation-delay: .15s; }} .d2 {{ animation-delay: .3s; }} .d3 {{ animation-delay: .45s; }} .d4 {{ animation-delay: .6s; }}
    .grid {{ animation: drift 8s linear infinite; }}
    .orb-a {{ animation: floatA 14s ease-in-out infinite; }}
    .orb-b {{ animation: floatB 16s ease-in-out infinite; }}
    .orb-c {{ animation: floatA 18s ease-in-out infinite reverse; }}
    .ring {{ transform-box: fill-box; transform-origin: center; animation: spin 12s linear infinite; }}
    .ring-slow {{ transform-box: fill-box; transform-origin: center; animation: spin 28s linear infinite reverse; }}
    .ping {{ transform-box: fill-box; transform-origin: center; animation: ping 2s cubic-bezier(0,0,.2,1) infinite; }}
    .role {{ opacity: 0; animation: role 12s ease-in-out infinite; }}
    .r2 {{ animation-delay: 3s; }} .r3 {{ animation-delay: 6s; }} .r4 {{ animation-delay: 9s; }}
    .float {{ animation: bob 6s ease-in-out infinite; }}
    .caret {{ animation: blink 1s steps(1) infinite; }}
    .scan {{ animation: scan 7s ease-in-out infinite; }}
    @keyframes drift {{ to {{ transform: translate(-28px, -28px); }} }}
    @keyframes floatA {{ 50% {{ transform: translate(36px, 18px); }} }}
    @keyframes floatB {{ 50% {{ transform: translate(-40px, -16px); }} }}
    @keyframes ping {{ 0% {{ transform: scale(1); opacity: .75; }} 80%, 100% {{ transform: scale(2.8); opacity: 0; }} }}
    @keyframes role {{ 0% {{ opacity: 0; transform: translateY(10px); }} 4%, 22% {{ opacity: 1; transform: none; }} 26%, 100% {{ opacity: 0; transform: translateY(-10px); }} }}
    @keyframes bob {{ 50% {{ transform: translateY(-6px); }} }}
    @keyframes scan {{ to {{ transform: translateX(1100px); }} }}
{REDUCED_MOTION}  </style>

  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="20" fill="url(#bg)"/>
  <g clip-path="url(#clip)">
    <circle class="orb-a" cx="150" cy="40" r="130" fill="{T['indigo']}" opacity="0.35" filter="url(#soft)"/>
    <circle class="orb-b" cx="790" cy="270" r="140" fill="{T['cyan']}" opacity="0.2" filter="url(#soft)"/>
    <circle class="orb-c" cx="560" cy="0" r="100" fill="{T['purple']}" opacity="0.16" filter="url(#soft)"/>
    <g mask="url(#gridMask)"><rect class="grid" width="940" height="320" fill="url(#grid)"/></g>
    <rect class="scan" x="-180" y="{h - 4}" width="180" height="2" fill="url(#scan)"/>
  </g>
{card_frame(w, h)}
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
    <circle class="ring-slow" cx="130" cy="158" r="76" stroke="{T['indigo']}" stroke-opacity="0.5" stroke-dasharray="2 7" stroke-linecap="round"/>
    <circle class="ring" cx="130" cy="158" r="67" stroke="url(#ringGrad)" stroke-width="2.5" stroke-linecap="round" stroke-dasharray="150 60 40 171"/>
    <circle cx="130" cy="158" r="56" fill="{T['surface']}" stroke="{T['border']}"/>
    <circle cx="130" cy="158" r="56" fill="url(#monoGlow)"/>
    <text x="130" y="172" text-anchor="middle" font-size="40" font-weight="800" letter-spacing="1" fill="url(#accent)">VK</text>
  </g>

  <!-- name + rotating role -->
  <g class="in d2">
    <text x="240" y="100" class="mono" font-size="13" font-weight="600" letter-spacing="4" fill="{T['cyan']}">HELLO, I'M</text>
  </g>
  <g class="in d2">
    <text x="237" y="150" font-size="50" font-weight="800" letter-spacing="-1" fill="url(#nameGrad)">Vinoth Kumar</text>
  </g>
  <g class="in d3">
{role_svg}
  </g>
  <g class="in d4">
    <path d="M246 212a6 6 0 0 0-6 6c0 4.6 6 10.5 6 10.5s6-5.9 6-10.5a6 6 0 0 0-6-6zm0 8.4a2.4 2.4 0 1 1 0-4.8 2.4 2.4 0 0 1 0 4.8z" fill="{T['indigo_soft']}"/>
    <text x="258" y="227" font-size="14" fill="{T['muted']}">Coimbatore, India</text>
    <circle cx="392" cy="222" r="2" fill="#475569"/>
    <rect x="406" y="217" width="15" height="10.5" rx="2" stroke="{T['indigo_soft']}" stroke-width="1.6"/>
    <path d="M410.5 217v-1.6a1.4 1.4 0 0 1 1.4-1.4h3.2a1.4 1.4 0 0 1 1.4 1.4V217" stroke="{T['indigo_soft']}" stroke-width="1.6"/>
    <text x="430" y="227" font-size="14" fill="{T['muted']}">Abn Consultancy Services</text>
  </g>

  <!-- floating code card -->
  <g class="in d3">
    <g class="float">
      <rect x="632" y="76" width="228" height="160" rx="12" fill="#0A1020" fill-opacity="0.85" stroke="{T['border']}"/>
      <path d="M632 102h228" stroke="{T['border']}"/>
      <circle cx="648" cy="89" r="4" fill="#F87171" fill-opacity="0.85"/>
      <circle cx="662" cy="89" r="4" fill="#FBBF24" fill-opacity="0.85"/>
      <circle cx="676" cy="89" r="4" fill="{T['green']}" fill-opacity="0.85"/>
      <text x="846" y="93" text-anchor="end" class="mono" font-size="11" fill="{T['dim']}">profile.ts</text>
      <g class="mono" font-size="12">
{code_svg}
        <rect class="caret" x="682" y="211" width="7" height="14" rx="1" fill="{T['cyan']}"/>
      </g>
    </g>
  </g>
</svg>
"""
    write("hero.svg", svg)


# ------------------------------------------------------------ tech stack ----
ICONS = {
    # each icon is drawn around (0, 0), roughly 20x20
    "frontend": '<rect x="-10" y="-8" width="20" height="14" rx="2"/><path d="M-4 10h8M0 6v4"/><path d="M-3.5 -3.5l-2.5 2.5 2.5 2.5M3.5 -3.5l2.5 2.5-2.5 2.5"/>',
    "backend": '<rect x="-10" y="-9" width="20" height="8" rx="2"/><rect x="-10" y="1" width="20" height="8" rx="2"/><path d="M-6 -5h.01M-6 5h.01M-2 -5h.01M-2 5h.01" stroke-width="2.4" stroke-linecap="round"/>',
    "database": '<ellipse cx="0" cy="-6.5" rx="9" ry="3.5"/><path d="M-9 -6.5v13c0 1.9 4 3.5 9 3.5s9-1.6 9-3.5v-13"/><path d="M-9 0c0 1.9 4 3.5 9 3.5s9-1.6 9-3.5"/>',
    "devops": '<rect x="-10" y="-8" width="20" height="16" rx="2.5"/><path d="M-5.5 -3l3.5 3-3.5 3M1 3.5h5"/>',
}

STACK = [
    ("Frontend", "UI & web apps", "frontend", T["indigo_soft"],
     ["Next.js · App Router", "React", "TypeScript", "JavaScript", "HTML & CSS"]),
    ("Backend", "APIs & services", "backend", T["cyan"],
     ["Node.js", "Express.js", "PHP · Laravel", "ASP.NET Web API", "REST · JWT Auth"]),
    ("Data", "Storage & caching", "database", T["violet"],
     ["PostgreSQL", "MySQL", "Prisma ORM", "Redis", "Zod Validation"]),
    ("DevOps & Tools", "Ship & operate", "devops", T["blue"],
     ["Docker", "Nginx", "Linux · Ubuntu", "Git & GitHub", "Postman"]),
]


def build_tech_stack():
    w, h = 900, 320
    col_w, gap, pad = 202, 14, 24
    cols = []
    clips = []
    for ci, (title, sub, icon, color, items) in enumerate(STACK):
        x = pad + ci * (col_w + gap)
        y = 24
        ch = h - 48
        clips.append(f'    <clipPath id="col{ci}"><rect x="{x}" y="{y}" width="{col_w}" height="{ch}" rx="14"/></clipPath>')
        rows = []
        for ii, item in enumerate(items):
            ry = 112 + ii * 36
            delay = 0.5 + ci * 0.12 + ii * 0.08
            rows.append(
                f'      <g class="in" style="animation-delay:{delay:.2f}s">'
                f'<rect x="{x + 18}" y="{ry}" width="{col_w - 36}" height="28" rx="8" fill="{T["surface_2"]}" stroke="{T["border"]}"/>'
                f'<circle cx="{x + 32}" cy="{ry + 14}" r="3.5" fill="{color}"/>'
                f'<text x="{x + 44}" y="{ry + 18.5}" font-size="13" font-weight="500" fill="{T["text_soft"]}">{escape(item)}</text></g>'
            )
        rows = "\n".join(rows)
        cols.append(f"""
  <g class="in" style="animation-delay:{0.1 + ci * 0.12:.2f}s">
    <rect x="{x}" y="{y}" width="{col_w}" height="{ch}" rx="14" fill="{T['surface']}" fill-opacity="0.75" stroke="{T['border']}"/>
    <g clip-path="url(#col{ci})">
      <rect x="{x}" y="{y}" width="{col_w}" height="3" fill="{color}" fill-opacity="0.35"/>
      <rect class="sheen" style="animation-delay:{ci * 0.6:.1f}s" x="{x - 90}" y="{y}" width="90" height="3" fill="url(#sheen{ci})"/>
    </g>
    <rect x="{x + 18}" y="44" width="38" height="38" rx="10" fill="{color}" fill-opacity="0.12" stroke="{color}" stroke-opacity="0.4"/>
    <g transform="translate({x + 37} 63)" stroke="{color}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{ICONS[icon]}</g>
    <text x="{x + 68}" y="60" font-size="16" font-weight="700" fill="{T['text']}">{escape(title)}</text>
    <text x="{x + 68}" y="78" font-size="11.5" fill="{T['dim']}">{escape(sub)}</text>
    <path d="M{x + 18} 98H{x + col_w - 18}" stroke="{T['border']}"/>
{rows}
  </g>""")

    sheens = "\n".join(
        f'    <linearGradient id="sheen{ci}" x1="0" y1="0" x2="1" y2="0">'
        f'<stop offset="0" stop-color="{c}" stop-opacity="0"/><stop offset="0.5" stop-color="{c}"/>'
        f'<stop offset="1" stop-color="{c}" stop-opacity="0"/></linearGradient>'
        for ci, (_, _, _, c, _) in enumerate(STACK)
    )

    svg = svg_open(
        w, h, "Tech stack",
        "Frontend: Next.js, React, TypeScript, JavaScript, HTML and CSS. "
        "Backend: Node.js, Express, PHP and Laravel, ASP.NET Web API, REST with JWT auth. "
        "Data: PostgreSQL, MySQL, Prisma ORM, Redis, Zod. "
        "DevOps and tools: Docker, Nginx, Linux, Git and GitHub, Postman.",
    )
    svg += f"""  <defs>{card_bg_defs(w, h)}
{chr(10).join(clips)}
{sheens}
  </defs>
  <style>{BASE_CSS}
    .sheen {{ animation: sheen 4s ease-in-out infinite; }}
    @keyframes sheen {{ 0% {{ transform: translateX(0); }} 60%, 100% {{ transform: translateX({col_w + 90}px); }} }}
    .orb {{ animation: orb 16s ease-in-out infinite; }}
    @keyframes orb {{ 50% {{ transform: translate(-60px, 20px); }} }}
{REDUCED_MOTION}  </style>

  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="20" fill="url(#bg)"/>
  <g clip-path="url(#clip)">
    <circle class="orb" cx="760" cy="20" r="120" fill="{T['indigo']}" opacity="0.22" filter="url(#soft)"/>
    <circle cx="120" cy="320" r="120" fill="{T['cyan']}" opacity="0.12" filter="url(#soft)"/>
  </g>
{card_frame(w, h)}{''.join(cols)}
</svg>
"""
    write("tech-stack.svg", svg)


# --------------------------------------------------------- project cards ----
REPO_ICON = (
    '<path d="M2 2.5A2.5 2.5 0 0 1 4.5 0h8.75a.75.75 0 0 1 .75.75v12.5a.75.75 0 0 1-.75.75h-2.5a.75.75 0 0 1 0-1.5h1.75v-2h-8a1 1 0 0 0-.714 1.7.75.75 0 1 1-1.072 1.05A2.495 2.495 0 0 1 2 11.5Zm10.5-1h-8a1 1 0 0 0-1 1v6.708A2.486 2.486 0 0 1 4.5 9h8ZM5 12.25a.25.25 0 0 1 .25-.25h3.5a.25.25 0 0 1 .25.25v3.25a.25.25 0 0 1-.4.2l-1.45-1.087a.249.249 0 0 0-.3 0L5.4 15.7a.25.25 0 0 1-.4-.2Z"/>'
)

PROJECTS = [
    {
        "file": "project-vinoo-blog.svg",
        "name": "Vinoo-Blog",
        "accent": T["cyan"],
        "desc": ["A modern blogging platform with dynamic content", "rendering and a responsive, mobile-first UI."],
        "lang": ("JavaScript", "#F1E05A"),
        "tags": ["Web App", "AWS Amplify"],
    },
    {
        "file": "project-shc-attendance.svg",
        "name": "SHC-attendance",
        "accent": T["indigo_soft"],
        "desc": ["Attendance management portal for academic", "institutions with role-based access & reports."],
        "lang": ("MySQL", "#00A3C4"),
        "tags": ["Role-Based Auth", "Reports"],
    },
    {
        "file": "project-paypark.svg",
        "name": "Paypark",
        "accent": T["violet"],
        "desc": ["Parking management & payment application for", "booking slots and handling digital payments."],
        "lang": None,
        "tags": ["Payments", "Booking", "Web App"],
    },
    {
        "file": "project-dotnet-webapi.svg",
        "name": ".NetWebApi_Sample",
        "accent": T["blue"],
        "desc": ["RESTful service built with ASP.NET Web API in C# —", "controllers, routing configuration & Bootstrap UI."],
        "lang": ("C#", "#178600"),
        "tags": ["ASP.NET", "REST API"],
    },
]


def text_w(s, size, k=0.56):
    """Rough text width estimate for laying out chips."""
    return len(s) * size * k


def build_project(p):
    w, h = 440, 170
    a = p["accent"]
    footer = []
    x = 24
    if p["lang"]:
        lname, lcol = p["lang"]
        footer.append(f'<circle cx="{x + 5}" cy="137" r="5" fill="{lcol}"/>')
        footer.append(f'<text x="{x + 16}" y="141.5" font-size="13" fill="{T["text_soft"]}">{escape(lname)}</text>')
        x += 16 + text_w(lname, 13) + 16
    for t in p["tags"]:
        cw = text_w(t, 11.5, 0.6) + 20
        footer.append(
            f'<rect x="{x:.1f}" y="125" width="{cw:.1f}" height="24" rx="12" fill="{a}" fill-opacity="0.1" stroke="{a}" stroke-opacity="0.35"/>'
            f'<text x="{x + cw / 2:.1f}" y="141" text-anchor="middle" class="mono" font-size="11.5" fill="{a}">{escape(t)}</text>'
        )
        x += cw + 8
    footer = "\n    ".join(footer)

    desc = "\n    ".join(
        f'<text x="24" y="{78 + i * 21}" font-size="13.5" fill="{T["muted"]}">{escape(line)}</text>'
        for i, line in enumerate(p["desc"])
    )

    svg = svg_open(w, h, f"{p['name']} repository", " ".join(p["desc"]))
    svg += f"""  <defs>{card_bg_defs(w, h, 16)}
    <linearGradient id="sheen" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{a}" stop-opacity="0"/><stop offset="0.5" stop-color="{a}"/><stop offset="1" stop-color="{a}" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <style>{BASE_CSS}
    .sheen {{ animation: sheen 5s ease-in-out infinite; }}
    @keyframes sheen {{ 0% {{ transform: translateX(0); }} 55%, 100% {{ transform: translateX({w + 160}px); }} }}
    .orb {{ animation: orb 10s ease-in-out infinite; }}
    @keyframes orb {{ 50% {{ transform: translate(-30px, 20px); }} }}
    .arrow {{ animation: nudge 2.4s ease-in-out infinite; }}
    @keyframes nudge {{ 50% {{ transform: translate(2px, -2px); }} }}
{REDUCED_MOTION}  </style>

  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="16" fill="url(#bg)"/>
  <g clip-path="url(#clip)">
    <circle class="orb" cx="420" cy="10" r="90" fill="{a}" opacity="0.2" filter="url(#soft)"/>
    <rect class="sheen" x="-160" y="1" width="160" height="2" fill="url(#sheen)"/>
  </g>
  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="16" stroke="{T['border']}" stroke-width="1.5"/>
  <g class="in">
    <g transform="translate(24 28)" fill="{a}">{REPO_ICON}</g>
    <text x="50" y="42" font-size="17" font-weight="700" fill="{T['text']}">{escape(p['name'])}</text>
    <g class="arrow"><path d="M403 44l11-11M405 33h9v9" stroke="{T['dim']}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></g>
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


# ---------------------------------------------------------------- footer ----
def build_footer():
    w, h = 900, 150
    wave = "M0 70C150 40 300 40 450 70S750 100 900 70S1200 40 1350 70S1650 100 1800 70V160H0Z"
    svg = svg_open(w, h, "Thanks for visiting", "Animated wave footer with a thank-you note.")
    svg += f"""  <defs>{card_bg_defs(w, h)}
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

  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="20" fill="url(#bg)"/>
  <g clip-path="url(#clip)">
    <g transform="translate(0 34)"><path class="wave w-c" d="{wave}" fill="url(#w2)" opacity="0.18"/></g>
    <g transform="translate(0 46)"><path class="wave w-b" d="{wave}" fill="url(#w1)" opacity="0.22"/></g>
    <g transform="translate(0 60)"><path class="wave w-a" d="{wave}" fill="url(#w1)" opacity="0.35"/></g>
  </g>
{card_frame(w, h)}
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
    for project in PROJECTS:
        build_project(project)
    build_footer()
