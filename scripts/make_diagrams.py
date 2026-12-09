#!/usr/bin/env python3
"""Build the animated README diagrams (assets/crew-flow.svg) for all four repos.

    python3 scripts/make_diagrams.py

Pure SVG + CSS animation: GitHub renders it inside a README <img>, it follows
GitHub's light/dark theme, and it stops moving for people who prefer reduced
motion. Edit the PACKS table below when skills change, then re-run.
"""
import os

HUB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(HUB)

PACKS = {
    "creator-crew": {
        "title": "Creator Crew: one idea, every platform",
        "sub": "You bring the idea. The crew plans it, writes it natively for each platform, checks it, and learns from the results.",
        "research": ("Trend files", "what wins in your niche", "trends/*.md"),
        "plan": ("Week planner", "one anchor feeds the rest", "/crew-week"),
        "create_label": "CREW-EVERYWHERE",
        "create": [("Instagram Reel", "reel + caption"), ("LinkedIn post", "see-more checked"),
                   ("YouTube Short", "loops cleanly"), ("YouTube video", "titles paired"),
                   ("Carousel", "PDF + PNG")],
        "create_note": "one core idea, a scored hook per platform",
        "publish": ["Instagram", "LinkedIn", "YouTube"],
        "engage": [("Replies", "per platform"), ("Comments", "per platform"), ("DMs", "per platform"), ("Calendar", "plan.ics")],
        "measure": ("Cross report", "all platforms, one view", "/crew-report"),
    },
    "creator-crew-instagram": {
        "title": "Creator Crew for Instagram: how the team works",
        "sub": "One idea in. Agents plan it, write it, check it. You approve. They engage, measure, and feed next week.",
        "research": ("Niche + trends", "pick it, then track it", "/insta-niche"),
        "plan": ("Planner", "format, day and time", "/insta-plan"),
        "create_label": "CREATE",
        "create": [("Reel writer", "/insta-reel"), ("Caption", "/insta-caption"), ("Carousel", "/insta-carousel"),
                   ("Stories", "/insta-story"), ("Repurposer", "/insta-repurpose")],
        "create_note": "hooks scored, scripts timed",
        "publish": ["Feed", "Reels", "Stories"],
        "engage": [("Replies", "/insta-replies"), ("Comments", "/insta-comment"), ("DMs", "/insta-dm"), ("Profile", "/insta-profile")],
        "measure": ("Reviewer", "beats your own median?", "/insta-review"),
    },
    "creator-crew-linkedin": {
        "title": "Creator Crew for LinkedIn: how the team works",
        "sub": "One idea in. Agents plan it, write it, check it. You approve. They engage, measure, and feed next week.",
        "research": ("Trend scout", "openings that win", "/linkedin-trends"),
        "plan": ("Planner", "format, day and time", "/linkedin-plan"),
        "create_label": "CREATE",
        "create": [("Post writer", "/linkedin-post"), ("Carousel", "/linkedin-carousel"),
                   ("Repurposer", "/linkedin-repurpose"), ("Profile", "/linkedin-profile")],
        "create_note": "see-more preview checked",
        "publish": ["Feed", "Documents", "Profile"],
        "engage": [("Replies", "/linkedin-replies"), ("Comments", "/linkedin-comment"), ("DMs", "/linkedin-dm"), ("Inbox", "/linkedin-inbox")],
        "measure": ("Reviewer", "engagement vs median", "/linkedin-review"),
    },
    "creator-crew-youtube": {
        "title": "Creator Crew for YouTube: how the team works",
        "sub": "One idea in. Agents plan it, script it, package it. You approve. They cut, chapter, measure, and feed next week.",
        "research": ("Niche + trends", "pick it, then track it", "/youtube-niche"),
        "plan": ("Planner", "fits your hours", "/youtube-plan"),
        "create_label": "CREATE",
        "create": [("Scripter", "/youtube-script"), ("Packager", "/youtube-package"), ("SEO", "/youtube-seo"),
                   ("Chapters", "/youtube-chapters"), ("Edit list", "/youtube-cuts")],
        "create_note": "hooks scored, titles paired",
        "publish": ["Long-form", "Shorts", "Community"],
        "engage": [("Replies", "/youtube-replies"), ("Shorts finder", "/youtube-shorts"), ("Retention", "/youtube-retention"), ("Calendar", "plan.ics")],
        "measure": ("Reviewer", "one fix, not twenty", "/youtube-review"),
    },
}

STYLE = """<style>
  svg { --bg:#ffffff; --panel:#f6f7fb; --ink:#1d1f2b; --muted:#666b80; --line:#d9dce6;
        --violet:#6d4aff; --violet-soft:#efeaff; --teal:#0f9d8a; --teal-soft:#e3f6f3;
        --amber:#c96a04; --amber-soft:#fdf1e1; --rose:#d93b62; --rose-soft:#fde8ee;
        --blue:#2f6fe4; --blue-soft:#e6eefc; }
  @media (prefers-color-scheme: dark) {
    svg { --bg:#0d1117; --panel:#161b22; --ink:#e6edf3; --muted:#8b93a1; --line:#30363d;
          --violet:#9d85ff; --violet-soft:#231d3d; --teal:#2fc7b1; --teal-soft:#10302c;
          --amber:#f0a43a; --amber-soft:#33240f; --rose:#ff6f91; --rose-soft:#3a1622;
          --blue:#6b9cff; --blue-soft:#15233d; } }
  .bg{fill:var(--bg);stroke:var(--line)} .title{fill:var(--ink);font-size:26px;font-weight:700}
  .sub{fill:var(--muted);font-size:14px} .h{fill:var(--ink);font-size:15px;font-weight:650}
  .t{fill:var(--muted);font-size:12px} .lbl{fill:var(--muted);font-size:11px;font-style:italic}
  .cmd{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:11.5px;font-weight:600}
  .gl{font-size:11px;font-weight:700;letter-spacing:1.5px}
  .card{fill:var(--panel);stroke:var(--line);stroke-width:1.2}
  .violet{fill:var(--violet-soft);stroke:var(--violet);stroke-width:1.6} .teal{fill:var(--teal-soft);stroke:var(--teal);stroke-width:1.6}
  .amber{fill:var(--amber-soft);stroke:var(--amber);stroke-width:1.6} .rose{fill:var(--rose-soft);stroke:var(--rose);stroke-width:1.6}
  .blue{fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.6} .group{fill:none;stroke-width:1.4;stroke-dasharray:4 5}
  .flow{fill:none;stroke-width:2.2;stroke-dasharray:7 7;animation:dash .9s linear infinite}
  .flow.slow{animation-duration:1.6s;stroke-width:1.6}
  @keyframes dash{to{stroke-dashoffset:-14}}
  .pulse{animation:pulse 2.4s ease-in-out infinite} @keyframes pulse{0%,100%{opacity:.25}50%{opacity:.9}}
  .scan{animation:scan 2.4s ease-in-out infinite}
  @keyframes scan{0%{transform:translateY(0);opacity:0}15%{opacity:1}85%{opacity:1}100%{transform:translateY(118px);opacity:0}}
  @media (prefers-reduced-motion: reduce){.flow,.pulse,.scan{animation:none}}
</style>"""


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def marker(name, color):
    return (f'<marker id="a-{name}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" '
            f'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="var(--{color})"/></marker>')


def build(p):
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720" '
         'font-family="-apple-system,BlinkMacSystemFont,\'Segoe UI\',Helvetica,Arial,sans-serif" role="img" '
         f'aria-label="{esc(p["title"])}">', STYLE, "<defs>"]
    o += [marker(n, n) for n in ("violet", "teal", "amber", "rose", "blue", "muted")]
    o += ['<path id="journey" d="M230,162 C262,162 262,275 290,275 L540,275 L790,275 L850,250 L1020,250 L1070,245 L1155,245 L1155,330"/>',
          '<path id="loop" d="M1155,468 L1155,580 L1038,580 L540,580 L480,580 L385,580 L385,320"/>',
          '<clipPath id="gate"><rect x="850" y="170" width="170" height="164" rx="14"/></clipPath>', "</defs>",
          '<rect class="bg" x="1" y="1" width="1278" height="718" rx="18"/>',
          f'<text class="title" x="40" y="52">{esc(p["title"])}</text>',
          f'<text class="sub" x="40" y="76">{esc(p["sub"])}</text>']
    # flows
    o += ['<path class="flow slow" stroke="var(--muted)" d="M230,162 C262,162 262,268 288,268" marker-end="url(#a-muted)"/>',
          '<path class="flow slow" stroke="var(--muted)" d="M230,252 C258,252 258,275 288,275" marker-end="url(#a-muted)"/>',
          '<path class="flow slow" stroke="var(--muted)" d="M230,342 C262,342 262,282 288,282" marker-end="url(#a-muted)"/>',
          '<path class="flow" stroke="var(--teal)" d="M385,180 L385,226" marker-end="url(#a-teal)"/>',
          '<path class="flow" stroke="var(--violet)" d="M480,275 L536,275" marker-end="url(#a-violet)"/>',
          '<text class="lbl" x="488" y="265">brief</text>',
          '<path class="flow" stroke="var(--violet)" d="M790,250 L846,250" marker-end="url(#a-violet)"/>',
          '<text class="lbl" x="797" y="240">drafts</text>',
          '<path class="flow" stroke="var(--amber)" d="M1020,245 L1066,245" marker-end="url(#a-amber)"/>',
          '<path class="flow" stroke="var(--rose)" d="M1155,290 L1155,326" marker-end="url(#a-rose)"/>',
          '<text class="lbl" x="1163" y="314">only after yes</text>',
          '<path class="flow" stroke="var(--blue)" d="M1155,468 L1155,580 L1042,580" marker-end="url(#a-blue)"/>',
          '<text class="lbl" x="1072" y="572">reactions</text>',
          '<path class="flow" stroke="var(--teal)" d="M540,580 L484,580" marker-end="url(#a-teal)"/>',
          '<path class="flow" stroke="var(--teal)" d="M385,540 L385,324" marker-end="url(#a-teal)"/>',
          '<text class="lbl" x="393" y="440">what worked</text><text class="lbl" x="393" y="455">shapes next week</text>',
          '<path class="flow slow" stroke="var(--muted)" opacity=".7" d="M135,284 L135,440 C135,470 160,470 200,470 L900,470 C935,470 935,440 935,334" marker-end="url(#a-muted)"/>',
          '<text class="lbl" x="560" y="462">profile.md: every draft is checked against how you actually talk, in your language</text>']
    # inputs
    o.append('<text class="gl" x="40" y="118" fill="var(--muted)">YOU BRING</text>')
    for y, (h, t) in zip((130, 220, 310), [("Your idea", "a topic, a story, a link"), ("profile.md", "voice, language, timezone"),
                                           ("Your stats", "exports from each app")]):
        o.append(f'<rect class="card" x="40" y="{y}" width="190" height="64" rx="12"/>'
                 f'<text class="h" x="58" y="{y + 27}">{esc(h)}</text><text class="t" x="58" y="{y + 47}">{esc(t)}</text>')
    r, pl, ms = p["research"], p["plan"], p["measure"]
    o += ['<text class="gl" x="290" y="98" fill="var(--teal)">RESEARCH</text>',
          '<rect class="teal" x="290" y="110" width="190" height="70" rx="12"/>',
          f'<text class="h" x="306" y="136">{esc(r[0])}</text><text class="t" x="306" y="154">{esc(r[1])}</text>',
          f'<text class="cmd" x="306" y="171" fill="var(--teal)">{esc(r[2])}</text>',
          '<rect class="violet" x="290" y="230" width="190" height="90" rx="14"/>',
          '<rect class="pulse" x="286" y="226" width="198" height="98" rx="17" fill="none" stroke="var(--violet)" stroke-width="2"/>',
          f'<text class="h" x="306" y="260">{esc(pl[0])}</text><text class="t" x="306" y="280">{esc(pl[1])}</text>',
          f'<text class="cmd" x="306" y="308" fill="var(--violet)">{esc(pl[2])}</text>']
    # create group
    o += [f'<text class="gl" x="540" y="98" fill="var(--violet)">{esc(p["create_label"])}</text>',
          '<rect class="group" x="540" y="108" width="250" height="294" rx="14" stroke="var(--violet)"/>']
    items = p["create"]
    step = 52 if len(items) >= 5 else 64
    y0 = 124 if len(items) >= 5 else 132
    for i, (h, c) in enumerate(items):
        y = y0 + i * step
        is_cmd = c.startswith("/")
        o.append(f'<rect class="card" x="558" y="{y}" width="214" height="44" rx="10"/>'
                 f'<text class="h" x="572" y="{y + 19}" font-size="13.5">{esc(h)}</text>'
                 f'<text class="{"cmd" if is_cmd else "t"}" x="572" y="{y + 35}" font-size="11" '
                 f'fill="var(--{"violet" if is_cmd else "muted"})">{esc(c)}</text>')
    o.append(f'<text class="t" x="558" y="392">{esc(p["create_note"])}</text>')
    # gate, approve, publish
    o += ['<text class="gl" x="850" y="158" fill="var(--amber)">QUALITY GATE</text>',
          '<rect class="amber" x="850" y="170" width="170" height="164" rx="14"/>',
          '<g clip-path="url(#gate)"><rect class="scan" x="850" y="190" width="170" height="3" fill="var(--amber)" opacity=".8"/></g>',
          '<text class="h" x="866" y="198">Polish + check</text>',
          '<text class="t" x="866" y="222">cuts AI filler words</text><text class="t" x="866" y="240">fixes hidden characters</text>',
          '<text class="t" x="866" y="258">keeps emoji and scripts</text><text class="t" x="866" y="276">scores 0-100, must PASS</text>',
          '<text class="cmd" x="866" y="318" fill="var(--amber)">crew.py polish</text>',
          '<text class="gl" x="1070" y="188" fill="var(--rose)">YOU DECIDE</text>',
          '<rect class="rose" x="1070" y="200" width="170" height="90" rx="14"/>',
          '<text class="h" x="1086" y="228">You say yes</text><text class="t" x="1086" y="248">nothing is posted</text>'
          '<text class="t" x="1086" y="264">without your approval</text>']
    for i, name in enumerate(p["publish"]):
        y = 330 + i * 50
        o.append(f'<rect class="blue" x="1070" y="{y}" width="170" height="38" rx="19"/>'
                 f'<text class="h" x="1155" y="{y + 24}" font-size="13.5" text-anchor="middle">{esc(name)}</text>')
    # engage
    o += ['<text class="gl" x="540" y="520" fill="var(--blue)">ENGAGE</text>',
          '<rect class="group" x="540" y="530" width="498" height="100" rx="14" stroke="var(--blue)"/>']
    for i, (h, c) in enumerate(p["engage"]):
        x = 552 + i * 120
        is_cmd = c.startswith("/")
        o.append(f'<rect class="card" x="{x}" y="546" width="114" height="68" rx="10"/>'
                 f'<text class="h" x="{x + 10}" y="572" font-size="13">{esc(h)}</text>'
                 f'<text class="{"cmd" if is_cmd else "t"}" x="{x + 10}" y="596" style="font-size:9.4px" '
                 f'fill="var(--{"blue" if is_cmd else "muted"})">{esc(c)}</text>')
    o += ['<text class="gl" x="290" y="532" fill="var(--teal)">MEASURE</text>',
          '<rect class="teal" x="290" y="544" width="190" height="72" rx="12"/>',
          f'<text class="h" x="306" y="570">{esc(ms[0])}</text><text class="t" x="306" y="588">{esc(ms[1])}</text>',
          f'<text class="cmd" x="306" y="605" fill="var(--teal)">{esc(ms[2])}</text>',
          '<circle r="6" fill="var(--violet)"><animateMotion dur="5s" repeatCount="indefinite"><mpath href="#journey"/></animateMotion></circle>',
          '<circle r="6" fill="var(--violet)" opacity=".45"><animateMotion dur="5s" begin="2.5s" repeatCount="indefinite"><mpath href="#journey"/></animateMotion></circle>',
          '<circle r="5" fill="var(--teal)"><animateMotion dur="5s" begin="1s" repeatCount="indefinite"><mpath href="#loop"/></animateMotion></circle>',
          '<text class="t" x="40" y="690">Runs inside Claude. Plain Python tools, no API keys, nothing uploaded, any language.</text>',
          '<text class="t" x="1240" y="690" text-anchor="end">Creator Crew</text>', "</svg>"]
    return "\n".join(o)


def main():
    for repo, spec in PACKS.items():
        path = os.path.join(ROOT, repo, "assets")
        if not os.path.isdir(os.path.join(ROOT, repo)):
            continue
        os.makedirs(path, exist_ok=True)
        with open(os.path.join(path, "crew-flow.svg"), "w", encoding="utf-8") as fh:
            fh.write(build(spec))
        print(f"wrote {repo}/assets/crew-flow.svg")


if __name__ == "__main__":
    main()
