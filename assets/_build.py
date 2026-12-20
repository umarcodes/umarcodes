"""Generates the animated SVGs used in the profile README.
Run:  python assets/_build.py
"""
from pathlib import Path
from html import escape

OUT = Path(__file__).parent
MONO = "ui-monospace, 'JetBrains Mono', 'Cascadia Code', SFMono-Regular, Consolas, Menlo, monospace"
SANS = "-apple-system, 'Segoe UI', 'Inter', Helvetica, Arial, sans-serif"

BG = "#0f0c1d"
PANEL = "#17132b"
LINE = "#2b2548"
INK = "#ece8ff"
MUTED = "#9a93bd"
PINK = "#ff5c9a"
CYAN = "#3ee0f0"
AMBER = "#ffc24b"
VIOLET = "#a78bfa"


def blobs(w, h):
    return f"""
  <filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="60"/></filter>
  <pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse">
    <circle cx="2" cy="2" r="1.1" fill="#ffffff" opacity=".07"/>
  </pattern>
  <clipPath id="frame"><rect width="{w}" height="{h}" rx="22"/></clipPath>"""


def blob_layer(w, h):
    return f"""
  <g clip-path="url(#frame)">
    <rect width="{w}" height="{h}" fill="{BG}"/>
    <g filter="url(#blur)" opacity=".55">
      <circle r="140" fill="{PINK}">
        <animate attributeName="cx" values="{w*.12};{w*.3};{w*.12}" dur="14s" repeatCount="indefinite"/>
        <animate attributeName="cy" values="{h*.2};{h*.8};{h*.2}" dur="18s" repeatCount="indefinite"/>
      </circle>
      <circle r="160" fill="{VIOLET}">
        <animate attributeName="cx" values="{w*.85};{w*.6};{w*.85}" dur="16s" repeatCount="indefinite"/>
        <animate attributeName="cy" values="{h*.9};{h*.15};{h*.9}" dur="20s" repeatCount="indefinite"/>
      </circle>
      <circle r="110" fill="{CYAN}" opacity=".7">
        <animate attributeName="cx" values="{w*.5};{w*.7};{w*.5}" dur="22s" repeatCount="indefinite"/>
        <animate attributeName="cy" values="{h*.5};{h*.1};{h*.5}" dur="15s" repeatCount="indefinite"/>
      </circle>
    </g>
    <rect width="{w}" height="{h}" fill="url(#dots)"/>
  </g>
  <rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="21.5" fill="none" stroke="#ffffff" stroke-opacity=".1"/>"""


# ---------------------------------------------------------------- hero
def hero():
    W, H = 1000, 360
    code = [
        [(".umar", PINK), (" {", MUTED)],
        [("  role", CYAN), (": ", MUTED), ("multimedia + web dev", AMBER), (";", MUTED)],
        [("  loves", CYAN), (": ", MUTED), ("css, efficiency", AMBER), (";", MUTED)],
        [("  stack", CYAN), (": ", MUTED), ("vue, astro, ts, kotlin", AMBER), (";", MUTED)],
        [("  details", CYAN), (": ", MUTED), ("!important", PINK), (";", MUTED)],
        [("  status", CYAN), (": ", MUTED), ("building", AMBER), (";", MUTED)],
        [("}", MUTED)],
    ]
    cw = 9.35  # approx char width at 16px mono
    total = 16.0  # loop length in seconds
    t = 0.6
    x0, y0, lh = 548, 128, 27
    lines_svg, clips = [], []
    for i, segs in enumerate(code):
        n = sum(len(s) for s, _ in segs)
        width = n * cw + 14
        dur = max(0.25, n * 0.045)
        a, b = t / total, (t + dur) / total
        t += dur + 0.18
        y = y0 + i * lh
        clips.append(
            f'<clipPath id="l{i}"><rect x="{x0-2}" y="{y-19}" height="26" width="{width:.0f}">'
            f'<animate attributeName="width" values="0;0;{width:.0f};{width:.0f};0" '
            f'keyTimes="0;{a:.4f};{b:.4f};0.93;1" dur="{total}s" repeatCount="indefinite"/></rect></clipPath>'
        )
        tspans = "".join(f'<tspan fill="{c}">{escape(s)}</tspan>' for s, c in segs)
        lines_svg.append(
            f'<text x="{x0}" y="{y}" clip-path="url(#l{i})" xml:space="preserve">{tspans}</text>'
        )
    # line numbers
    nums = "".join(
        f'<text x="{x0-22}" y="{y0+i*lh}" text-anchor="end" fill="#4b4470">{i+1}</text>'
        for i in range(len(code))
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Umar Taufiq — multimedia and web developer">
<defs>{blobs(W, H)}
  <linearGradient id="name" x1="0" x2="1" y1="0" y2="0" gradientUnits="objectBoundingBox" spreadMethod="repeat">
    <stop offset="0" stop-color="{PINK}"/><stop offset=".35" stop-color="{AMBER}"/>
    <stop offset=".7" stop-color="{CYAN}"/><stop offset="1" stop-color="{PINK}"/>
    <animateTransform attributeName="gradientTransform" type="translate" values="-1 0;0 0" dur="6s" repeatCount="indefinite"/>
  </linearGradient>
  {''.join(clips)}
</defs>
{blob_layer(W, H)}

<!-- left: intro -->
<g font-family="{SANS}">
  <text x="56" y="98" fill="{MUTED}" font-size="20" font-family="{MONO}">&lt;hello world /&gt; I'm</text>
  <text x="50" y="196" font-size="112" font-weight="800" letter-spacing="-4" fill="url(#name)">Umar</text>
  <text x="56" y="240" fill="{INK}" font-size="23" font-weight="600">Multimedia &amp; Web Developer</text>
  <text x="56" y="272" fill="{MUTED}" font-size="17">Efficient builds, fancy CSS, tiny details.</text>
  <g transform="translate(56 300)" font-family="{MONO}" font-size="14">
    <rect width="104" height="30" rx="15" fill="{PINK}" fill-opacity=".14" stroke="{PINK}" stroke-opacity=".5"/>
    <text x="52" y="20" text-anchor="middle" fill="{PINK}">umar.app</text>
    <rect x="116" width="120" height="30" rx="15" fill="{CYAN}" fill-opacity=".12" stroke="{CYAN}" stroke-opacity=".45"/>
    <text x="176" y="20" text-anchor="middle" fill="{CYAN}">@umarcodes</text>
  </g>
</g>

<!-- right: editor -->
<g>
  <animateTransform attributeName="transform" type="translate" values="0 0;0 -6;0 0" dur="7s" repeatCount="indefinite" calcMode="spline" keySplines=".45 0 .55 1;.45 0 .55 1"/>
  <rect x="500" y="44" width="452" height="272" rx="16" fill="{PANEL}" fill-opacity=".92" stroke="{LINE}"/>
  <path d="M500 60a16 16 0 0 1 16-16h420a16 16 0 0 1 16 16v20H500z" fill="#1e1937"/>
  <circle cx="524" cy="62" r="6" fill="#ff5f57"/><circle cx="544" cy="62" r="6" fill="#febc2e"/><circle cx="564" cy="62" r="6" fill="#28c840"/>
  <text x="726" y="67" text-anchor="middle" fill="{MUTED}" font-family="{MONO}" font-size="13">umar.css</text>
  <g font-family="{MONO}" font-size="16">{nums}{''.join(lines_svg)}</g>
</g>
</svg>
"""


# ---------------------------------------------------------------- section title
def title(name, text, accent):
    W, H = 1000, 70
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{escape(text)}">
<defs><linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="{accent}"/><stop offset="1" stop-color="{accent}" stop-opacity="0"/></linearGradient></defs>
<g font-family="{MONO}">
  <text x="4" y="44" font-size="26" font-weight="700" fill="{accent}">#</text>
  <text x="30" y="44" font-size="26" font-weight="700" fill="#8b84ad">{escape(text)}</text>
  <rect x="4" y="58" height="3" rx="1.5" width="420" fill="url(#g)">
    <animate attributeName="width" values="0;420;420" keyTimes="0;.25;1" dur="6s" repeatCount="indefinite"/>
  </rect>
  <text x="996" y="44" text-anchor="end" font-size="14" fill="#6f6894">/* {escape(name)} */</text>
</g>
</svg>
"""


# ---------------------------------------------------------------- project cards
def card(slug, name, desc, lang, lang_color, glyph, accent):
    W, H = 488, 150
    words, rows, cur = desc.split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 > 52:
            rows.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    rows.append(cur)
    desc_svg = "".join(
        f'<text x="96" y="{78 + i*21}" fill="{MUTED}" font-size="14.5">{escape(r)}</text>' for i, r in enumerate(rows[:2])
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{escape(name)}: {escape(desc)}">
<defs>
  <clipPath id="c"><rect width="{W}" height="{H}" rx="18"/></clipPath>
  <linearGradient id="shine" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".07"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
  <radialGradient id="glow" cx="0" cy="0" r="1"><stop offset="0" stop-color="{accent}" stop-opacity=".35"/><stop offset="1" stop-color="{accent}" stop-opacity="0"/></radialGradient>
</defs>
<g clip-path="url(#c)">
  <rect width="{W}" height="{H}" fill="{PANEL}"/>
  <circle cx="40" cy="30" r="200" fill="url(#glow)"/>
  <rect y="0" width="160" height="{H}" fill="url(#shine)" transform="skewX(-20)">
    <animate attributeName="x" values="-300;700;700" keyTimes="0;.35;1" dur="7s" begin="{(sum(map(ord, slug))%5)*0.8:.1f}s" repeatCount="indefinite"/>
  </rect>
  <rect width="5" height="{H}" fill="{accent}"/>
</g>
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="17.5" fill="none" stroke="{LINE}"/>
<g font-family="{SANS}">
  <rect x="26" y="26" width="52" height="52" rx="14" fill="{accent}" fill-opacity=".14" stroke="{accent}" stroke-opacity=".5"/>
  <text x="52" y="61" text-anchor="middle" font-size="24" font-weight="800" fill="{accent}" font-family="{MONO}">{escape(glyph)}</text>
  <text x="96" y="50" fill="{INK}" font-size="21" font-weight="700">{escape(name)}</text>
  <text x="{W-26}" y="50" text-anchor="end" fill="{accent}" font-size="20">↗</text>
  {desc_svg}
  <circle cx="102" cy="{H-22}" r="5.5" fill="{lang_color}"/>
  <text x="114" y="{H-17}" fill="#c9c3e6" font-size="13.5" font-family="{MONO}">{escape(lang)}</text>
</g>
</svg>
"""


# ---------------------------------------------------------------- stack pills
def stack():
    items = [
        ("HTML", "#e34c26"), ("CSS", "#663399"), ("JavaScript", "#f1e05a"), ("TypeScript", "#3178c6"),
        ("Vue", "#41b883"), ("Astro", "#ff5d01"), ("Tailwind", "#38bdf8"), ("Node.js", "#5fa04e"),
        ("PHP", "#777bb4"), ("C#", "#9b4f96"), ("Kotlin", "#a97bff"), ("Linux + nginx", "#f5f5f5"),
    ]
    W, H = 1000, 128
    x, y, gap, ph = 0, 8, 12, 44
    pills = []
    for i, (name, col) in enumerate(items):
        w = len(name) * 9.4 + 52
        if x + w > W:
            x, y = 0, y + ph + 16
        d = i * 0.12
        pills.append(f"""<g transform="translate({x:.0f} {y})">
  <animate attributeName="opacity" values="0;0;1;1" keyTimes="0;{d/4:.3f};{d/4+.08:.3f};1" dur="4s" fill="freeze"/>
  <rect width="{w:.0f}" height="{ph}" rx="22" fill="{PANEL}" stroke="{LINE}"/>
  <circle cx="22" cy="22" r="6" fill="{col}"><animate attributeName="r" values="6;8;6" dur="2.4s" begin="{d*3:.2f}s" repeatCount="indefinite"/></circle>
  <text x="38" y="28" fill="{INK}" font-size="15.5" font-family="{MONO}">{escape(name)}</text>
</g>""")
        x += w + gap
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Stack: {', '.join(n for n,_ in items)}">
{''.join(pills)}
</svg>
"""


# ---------------------------------------------------------------- footer
def footer():
    W, H = 1000, 150
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Thanks for stopping by">
<defs><linearGradient id="w" x1="0" x2="1"><stop offset="0" stop-color="{PINK}"/><stop offset=".5" stop-color="{VIOLET}"/><stop offset="1" stop-color="{CYAN}"/></linearGradient></defs>
<g fill="none" stroke="url(#w)" stroke-width="2.5" stroke-linecap="round" opacity=".8">
  <path d="M0 60 Q 125 20 250 60 T 500 60 T 750 60 T 1000 60">
    <animate attributeName="d" dur="6s" repeatCount="indefinite" values="M0 60 Q 125 20 250 60 T 500 60 T 750 60 T 1000 60;M0 60 Q 125 100 250 60 T 500 60 T 750 60 T 1000 60;M0 60 Q 125 20 250 60 T 500 60 T 750 60 T 1000 60"/>
  </path>
  <path d="M0 60 Q 125 90 250 60 T 500 60 T 750 60 T 1000 60" opacity=".4">
    <animate attributeName="d" dur="8s" repeatCount="indefinite" values="M0 60 Q 125 90 250 60 T 500 60 T 750 60 T 1000 60;M0 60 Q 125 30 250 60 T 500 60 T 750 60 T 1000 60;M0 60 Q 125 90 250 60 T 500 60 T 750 60 T 1000 60"/>
  </path>
</g>
<text x="500" y="128" text-anchor="middle" font-family="{MONO}" font-size="15" fill="#8b84ad">/* thanks for scrolling. now go make something fancy. */</text>
</svg>
"""


def main():
    (OUT / "projects").mkdir(exist_ok=True)
    (OUT / "hero.svg").write_text(hero(), encoding="utf-8")
    (OUT / "stack.svg").write_text(stack(), encoding="utf-8")
    (OUT / "footer.svg").write_text(footer(), encoding="utf-8")
    for slug, text, accent in [
        ("projects", "things i've built", PINK),
        ("stack", "tools of the trade", CYAN),
        ("now", "currently", AMBER),
    ]:
        (OUT / f"title-{slug}.svg").write_text(title(slug, text, accent), encoding="utf-8")
    cards = [
        ("linkdrop", "Linkdrop", "A self-hosted bio link manager. Your own Linktree, on your own server.", "Vue", "#41b883", "↯", PINK),
        ("countries", "Countries", "Country lookup app built with TypeScript and Tailwind CSS.", "TypeScript", "#3178c6", "⚑", CYAN),
        ("web-basics-tutorials", "Web Basics", "Code from my video series: HTML and CSS for absolute beginners.", "HTML", "#e34c26", "</>", AMBER),
        ("flexbox-video-background", "Flexbox Video BG", "A video as a responsive full-page background, laid out with flexbox.", "CSS", "#663399", "▶", VIOLET),
    ]
    for c in cards:
        (OUT / "projects" / f"{c[0]}.svg").write_text(card(*c), encoding="utf-8")
    print("done")


if __name__ == "__main__":
    main()
