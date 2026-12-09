#!/usr/bin/env python3
"""Build the animated README visuals for all four Creator Crew repos.

    python3 scripts/make_visuals.py

Writes into each repo's assets/:
  hero.svg    animated banner
  demo.svg    animated chat showing the crew at work (scores computed live by crew.py)
  steps.svg   install -> set up -> ask -> post
  crew.svg    the skills as grouped cards
  polish.svg  before / after, with real human scores

Everything is plain SVG with CSS and SMIL animation, so GitHub renders it in a
README <img>. Panels that sit on the page follow GitHub's light/dark theme;
the banner and the terminal are always dark. Motion stops for people who
prefer reduced motion.
"""
import json
import os
import sys

HUB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(HUB)
sys.path.insert(0, os.path.join(HUB, "skills", "crew", "bin"))
os.environ.setdefault("CREATOR_CREW_HOME", os.path.join(HUB, ".visuals-home"))
from crewlib import textkit, writing  # noqa: E402

FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"


def hs(line, platform):
    """Real hook score from crew.py, rounded for display."""
    return round(writing.score_hook(line, platform)["overall"])


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


THEME = """
  svg { --bg:#ffffff; --panel:#f6f7fb; --ink:#171923; --muted:#5f6577; --line:#dfe2ea; --soft:#eef0f6; }
  @media (prefers-color-scheme: dark) {
    svg { --bg:#0d1117; --panel:#161b22; --ink:#e6edf3; --muted:#9aa3b2; --line:#30363d; --soft:#1c222b; } }
  @media (prefers-reduced-motion: reduce) { * { animation: none !important; } }
"""

# --------------------------------------------------------------------------- packs

PACKS = {
    "creator-crew-instagram": {
        "name": "Instagram", "grad": ("#f58529", "#dd2a7b", "#8134af"), "accent": "#dd2a7b", "icon": "camera",
        "tagline": "Your AI content team for Instagram.",
        "sub": "Finds your niche. Writes Reels you can film in one take. Checks every word. You just post.",
        "stats": [("13", "skills"), ("18", "built-in tools"), ("0", "API keys")],
        "mock": "reel",
        "ask": "write me a reel about how I cut my editing time",
        "hook_platform": "reel",
        "hooks": ["Stop scrubbing your timeline. It's costing you 5 hours a video.",
                  "Editing took me 6 hours. Now it's 40 minutes. Here's why.",
                  "Hey guys, today let's talk about editing."],
        "after_hooks": ["script    timed beat by beat at your speaking pace: CLEAN", "screen    captions checked, none over 6 words"],
        "ready": "REEL READY. Film this, or change something?",
        "groups": [
            ("PLAN", [("insta-niche", "find what to post about"), ("insta-plan", "your week + calendar"),
                      ("insta-trends", "what wins in your niche")]),
            ("CREATE", [("insta-reel", "scored hooks, timed script"), ("insta-caption", "checked feed preview"),
                        ("insta-carousel", "slides to PNG"), ("insta-story", "a day of Stories"),
                        ("insta-repurpose", "1 video, 7 posts")]),
            ("ENGAGE", [("insta-replies", "answer comments"), ("insta-comment", "comment like a pro"),
                        ("insta-dm", "DMs that get replies"), ("insta-profile", "profile scored /100")]),
            ("MEASURE", [("insta-review", "what beat your median")]),
        ],
        "step3": "write me a reel about...",
        "step4": "film it, post it",
    },
    "creator-crew-linkedin": {
        "name": "LinkedIn", "grad": ("#0a66c2", "#2f8cff", "#00a0dc"), "accent": "#0a66c2", "icon": "briefcase",
        "tagline": "Your AI content team for LinkedIn.",
        "sub": "Plans the week. Writes posts whose first line survives the cut. Checks every word. You just post.",
        "stats": [("11", "skills"), ("18", "built-in tools"), ("0", "API keys")],
        "mock": "post",
        "ask": "write a post about what my first 10 clients taught me",
        "hook_platform": "linkedin",
        "hooks": ["Nobody warns you that client 1 sets your price for the next 10.",
                  "10 clients taught me more than 4 years of school. Number 3 hurt.",
                  "I'm excited to share some thoughts on freelancing."],
        "after_hooks": ["preview   first line fits before \"see more\"", "format    short paragraphs, ends on a question"],
        "ready": "POST READY. Publish this, or change something?",
        "groups": [
            ("PLAN", [("linkedin-plan", "your week + calendar"), ("linkedin-trends", "openings that win")]),
            ("CREATE", [("linkedin-post", "scored opening, full draft"), ("linkedin-carousel", "slides to PDF"),
                        ("linkedin-repurpose", "1 talk, a week of posts"), ("linkedin-profile", "profile scored /100")]),
            ("ENGAGE", [("linkedin-replies", "answer comments"), ("linkedin-comment", "comments that build trust"),
                        ("linkedin-dm", "notes + follow-ups"), ("linkedin-inbox", "inbox sorted for you")]),
            ("MEASURE", [("linkedin-review", "what beat your median")]),
        ],
        "step3": "write a post about...",
        "step4": "approve, publish",
    },
    "creator-crew-youtube": {
        "name": "YouTube", "grad": ("#ff0033", "#ff4e45", "#b5179e"), "accent": "#ff0033", "icon": "play",
        "tagline": "Your AI content team for YouTube.",
        "sub": "Finds your niche, writes the script, pairs titles, builds chapters. All checked by real tools.",
        "stats": [("12", "skills"), ("18", "built-in tools"), ("0", "API keys")],
        "mock": "video",
        "ask": "write the hook for my video on growing a channel",
        "hook_platform": "youtube",
        "hooks": ["Here is the mistake that cost me two thousand subscribers, and how you can avoid it.",
                  "Stop posting every day. Post twice and reply to every comment for an hour.",
                  "Hey everyone, welcome back to my channel."],
        "after_hooks": ["title     \"I Cut My Editing Time From 6 Hours to 40 Minutes\"  STRONG",
                        "chapters  4 found, valid for YouTube   shorts  3 hiding inside"],
        "ready": "SCRIPT READY. Record this, or change something?",
        "groups": [
            ("PLAN", [("youtube-niche", "find your channel idea"), ("youtube-plan", "a week that fits"),
                      ("youtube-trends", "outliers in your niche")]),
            ("CREATE", [("youtube-script", "scored hooks, re-hooks"), ("youtube-package", "title + thumbnail"),
                        ("youtube-seo", "description that ranks"), ("youtube-chapters", "valid chapters"),
                        ("youtube-shorts", "Shorts inside videos")]),
            ("EDIT", [("youtube-cuts", "edit list, timecoded"), ("youtube-replies", "answer + pin")]),
            ("MEASURE", [("youtube-retention", "where viewers left"), ("youtube-review", "the one fix")]),
        ],
        "step3": "write my video script...",
        "step4": "record, upload",
    },
    "creator-crew-video": {
        "name": "Video", "title2": "Video", "grad": ("#7c3aed", "#ec4899", "#f59e0b"), "accent": "#ec4899", "icon": "play",
        "tagline": "Any script in. A finished video out.",
        "sub": "Natural voice, captions that pop as you speak, every format at once. Runs on your computer.",
        "stats": [("54", "natural voices"), ("4", "formats"), ("0", "API keys")],
        "mock": "formats",
        "skip": ["polish"],
        "demo_lines": [("you", "make the video", None),
                       ("crew", "found your approved script: joke, 3 scenes", None),
                       ("head", "VOICE  af_heart at 0.88 (your pick)   CAPTIONS  word pop", None),
                       ("ok", "short    1080x1920   8.5s   -13.8 LUFS   joke-short.mp4", "#22c55e"),
                       ("ok", "square   1080x1080   8.5s   -13.8 LUFS   joke-square.mp4", "#22c55e"),
                       ("dim", "thumbnail + captions file written, loudness checked", None)],
        "ready": "VIDEO READY. Upload this, or change something?",
        "groups": [
            ("SCRIPT FROM", [("crew skills", "approved script, picked up"), ("pasted text", "any script you have"),
                             ("a quick idea", "joke, tip, story, quote"), ("your recording", "auto-edit it")]),
            ("TEMPLATES", [("joke", "punchline pops"), ("tips", "numbered cards"), ("story", "captions low"),
                           ("quote", "calm fade"), ("explainer", "section titles")]),
            ("FORMATS", [("short", "1080x1920 Reels, Shorts"), ("wide", "1920x1080 YouTube"),
                         ("square", "1080x1080 feed"), ("portrait", "1080x1350 feed")]),
            ("VOICE + CAPTIONS", [("54 voices", "9 languages, free"), ("word pop", "lights up as spoken"),
                                  ("phrase", "clean chunks"), ("pronunciation", "fix any word")]),
        ],
        "step3": "make the video",
        "step4": "upload it",
        "steps_override": [("1", "Install", "one command", "/plugin install ..."),
                           ("2", "Pick a voice", "hear 3, choose 1", "video.py sample"),
                           ("3", "Give a script", "any source", "make the video"),
                           ("4", "Get the video", "every format", "upload it")],
    },
    "creator-crew": {
        "name": "every platform", "grad": ("#6d4aff", "#dd2a7b", "#0a66c2"), "accent": "#6d4aff", "icon": "spark",
        "tagline": "Your AI content team for Instagram, LinkedIn and YouTube.",
        "sub": "One idea in. Native posts for every platform out, checked by real tools. You approve. You post.",
        "stats": [("40", "skills"), ("3", "platforms"), ("0", "API keys")],
        "mock": "hub",
        "ask": "post this everywhere: recording in one take saves me hours",
        "hook_platform": None,
        "hooks": [("reel", "Instagram", "Stop scrubbing your timeline. It's costing you 5 hours a video."),
                  ("linkedin", "LinkedIn", "Nobody warns you that 1 take can save you 5 hours a week."),
                  ("short", "YouTube", "Here is the mistake that cost me two thousand subscribers.")],
        "after_hooks": ["same core facts, a different hook and format per platform",
                        "calendar  3 posts added to plan.ics, staggered by day"],
        "ready": "EVERYWHERE READY. Ship all three, or change one?",
        "groups": [
            ("ACROSS PLATFORMS", [("crew-everywhere", "1 idea, every platform"), ("crew-week", "one plan, one calendar"),
                                  ("crew-report", "all your numbers, one view"), ("crew", "your profile + polish")]),
            ("INSTAGRAM", [("13 skills", "niche, reels, captions"), ("", "carousels, stories, DMs")]),
            ("LINKEDIN", [("11 skills", "posts, PDF carousels"), ("", "inbox, comments, reviews")]),
            ("YOUTUBE", [("12 skills", "niche, scripts, titles"), ("", "chapters, Shorts, retention")]),
            ("VIDEO", [("1 skill", "any script into an MP4"), ("", "voice, captions, formats")]),
        ],
        "step3": "post this everywhere...",
        "step4": "approve, post",
    },
}

BEFORE_TEXT = ("In today's fast-paced world, leveraging the right tools is crucial — it’s truly a game-changer "
               "for creators. Furthermore, a robust workflow empowers you to elevate your content and unlock the power "
               "of consistency. Moreover, it is important to note that seamless editing plays a pivotal role in your growth journey.")
AFTER_TEXT = ("I used to edit for 6 hours a video. Six. Now it takes me 40 minutes, and the videos are better. "
              "One change did it: I stopped scrubbing the timeline and started deleting pauses straight from the "
              "transcript. If you edit your own videos, you can copy this today. Want the checklist I use?")


# ------------------------------------------------------------------------ helpers

def gradient(gid, colors, x2="100%", y2="100%"):
    stops = "".join(f'<stop offset="{i / (len(colors) - 1):.2f}" stop-color="{c}"/>' for i, c in enumerate(colors))
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}">{stops}</linearGradient>'


def icon(kind, x, y, size, color):
    s = size
    if kind == "camera":
        return (f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="{s * .28}" fill="none" stroke="{color}" stroke-width="{s * .09}"/>'
                f'<circle cx="{x + s / 2}" cy="{y + s / 2}" r="{s * .22}" fill="none" stroke="{color}" stroke-width="{s * .09}"/>'
                f'<circle cx="{x + s * .76}" cy="{y + s * .24}" r="{s * .06}" fill="{color}"/>')
    if kind == "briefcase":
        return (f'<rect x="{x}" y="{y + s * .25}" width="{s}" height="{s * .68}" rx="{s * .12}" fill="none" stroke="{color}" stroke-width="{s * .09}"/>'
                f'<path d="M{x + s * .33},{y + s * .25} v-{s * .12} h{s * .34} v{s * .12}" fill="none" stroke="{color}" stroke-width="{s * .09}"/>'
                f'<line x1="{x}" y1="{y + s * .55}" x2="{x + s}" y2="{y + s * .55}" stroke="{color}" stroke-width="{s * .07}"/>')
    if kind == "play":
        return (f'<rect x="{x}" y="{y + s * .12}" width="{s}" height="{s * .76}" rx="{s * .22}" fill="none" stroke="{color}" stroke-width="{s * .09}"/>'
                f'<path d="M{x + s * .42},{y + s * .34} L{x + s * .68},{y + s * .5} L{x + s * .42},{y + s * .66} z" fill="{color}"/>')
    # spark (hub)
    cx, cy = x + s / 2, y + s / 2
    return (f'<path d="M{cx},{y} L{cx + s * .14},{cy - s * .14} L{x + s},{cy} L{cx + s * .14},{cy + s * .14} '
            f'L{cx},{y + s} L{cx - s * .14},{cy + s * .14} L{x},{cy} L{cx - s * .14},{cy - s * .14} z" fill="{color}"/>')


def fade_in(begin, dur, total, hold_to=0.97):
    """SMIL opacity animation: invisible until `begin`, fades in over 0.4s, holds, resets at the end of the loop."""
    a, b = begin / total, min((begin + 0.4) / total, hold_to - 0.001)
    return (f'<animate attributeName="opacity" dur="{total}s" repeatCount="indefinite" '
            f'values="0;0;1;1;0" keyTimes="0;{a:.4f};{b:.4f};{hold_to};1"/>')


# --------------------------------------------------------------------------- hero

def hero(spec):
    W, H = 1280, 440
    g = spec["grad"]
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="{FONT}" '
         f'role="img" aria-label="Creator Crew for {esc(spec["name"])}: {esc(spec["tagline"])}">',
         "<style>", THEME,
         ".orb{animation:float 9s ease-in-out infinite} .orb2{animation:float 11s ease-in-out infinite reverse}"
         "@keyframes float{0%,100%{transform:translate(0,0)}50%{transform:translate(18px,-14px)}}"
         ".blink{animation:blink 1s steps(2) infinite}@keyframes blink{50%{opacity:0}}",
         "</style><defs>", gradient("hg", g), gradient("hgt", g, "100%", "0"),
         '<radialGradient id="glow" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#fff" stop-opacity=".35"/>'
         '<stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>',
         f'<clipPath id="card"><rect x="0" y="0" width="{W}" height="{H}" rx="26"/></clipPath>',
         '<filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="70"/></filter></defs>',
         '<g clip-path="url(#card)">',
         f'<rect width="{W}" height="{H}" fill="#0c0d14"/>',
         '<g filter="url(#blur)">',
         f'<circle class="orb" cx="1000" cy="70" r="200" fill="{g[0]}" opacity=".55"/>',
         f'<circle class="orb2" cx="1190" cy="380" r="190" fill="{g[2]}" opacity=".6"/>',
         f'<circle class="orb" cx="720" cy="440" r="160" fill="{g[1]}" opacity=".4"/>',
         '</g>',
         # pill
         '<rect x="64" y="58" width="326" height="34" rx="17" fill="#ffffff" fill-opacity=".08" stroke="#ffffff" stroke-opacity=".18"/>',
         icon(spec["icon"], 80, 66, 18, "url(#hgt)"),
         '<text x="108" y="81" font-size="13" font-weight="700" fill="#e8e9f2" letter-spacing="1.6">CLAUDE SKILLS  ·  FREE  ·  ANY LANGUAGE</text>',
         '<text x="62" y="170" font-size="76" font-weight="850" fill="#ffffff" letter-spacing="-2">Creator Crew</text>',
         f'<text x="66" y="222" font-size="40" font-weight="750" fill="url(#hgt)">{esc(spec.get("title2", "for " + spec["name"]))}</text>',
         f'<text x="66" y="270" font-size="21" fill="#d9dbe6">{esc(spec["tagline"])}</text>']
    # wrap subline
    sub = spec["sub"]
    words, lines, cur = sub.split(), [], ""
    for w in words:
        if len(cur) + len(w) > 62:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    lines.append(cur)
    for i, l in enumerate(lines):
        o.append(f'<text x="66" y="{302 + i * 24}" font-size="16" fill="#a7abbd">{esc(l)}</text>')
    # stats
    x = 66
    for big, small in spec["stats"]:
        o.append(f'<text x="{x}" y="{388}" font-size="34" font-weight="800" fill="#ffffff">{esc(big)}</text>')
        o.append(f'<text x="{x}" y="{410}" font-size="13" fill="#a7abbd">{esc(small)}</text>')
        x += 150
    o.append(MOCKS[spec["mock"]](spec))
    o.append("</g></svg>")
    return "\n".join(o)


def _phone(x, y, w, h):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="34" fill="#15161f" stroke="#ffffff" stroke-opacity=".22" stroke-width="2"/>'
            f'<rect x="{x + w / 2 - 40}" y="{y + 12}" width="80" height="16" rx="8" fill="#000"/>')


def mock_reel(spec):
    T = 10
    x, y, w, h = 900, 34, 250, 372
    o = [_phone(x, y, w, h),
         f'<rect x="{x + 14}" y="{y + 40}" width="{w - 28}" height="{h - 54}" rx="22" fill="url(#hg)" opacity=".9"/>',
         f'<rect x="{x + 14}" y="{y + 40}" width="{w - 28}" height="{h - 54}" rx="22" fill="#0c0d14" opacity=".45"/>',
         f'<text x="{x + 30}" y="{y + 72}" font-size="11" font-weight="700" fill="#fff" opacity=".8" letter-spacing="1.4">REEL SCRIPT</text>']
    lines = [("HOOK", "Stop scrubbing your timeline."), ("", "It costs you 5 hours a video."),
             ("BODY", "Record in one take."), ("", "Cut pauses from the transcript."),
             ("PAYOFF", "6 hours became 40 minutes.")]
    for i, (tag, text) in enumerate(lines):
        yy = y + 104 + i * 36 + (8 if i >= 2 else 0) + (8 if i >= 4 else 0)
        o.append(f'<g opacity="0">{fade_in(0.6 + i * 0.8, 0.4, T)}'
                 + (f'<text x="{x + 30}" y="{yy - 13}" font-size="9" font-weight="800" fill="#fff" opacity=".65" letter-spacing="1.2">{tag}</text>' if tag else "")
                 + f'<text x="{x + 30}" y="{yy + 2}" font-size="13.5" font-weight="650" fill="#fff">{esc(text)}</text></g>')
    o.append(f'<g opacity="0">{fade_in(5.0, 0.4, T)}<rect x="{x + 30}" y="{y + 300}" width="190" height="40" rx="12" fill="#fff"/>'
             f'<text x="{x + 46}" y="{y + 326}" font-size="15" font-weight="800" fill="#0c0d14">{hs(spec["hooks"][0], "reel")} STRONG</text>'
             f'<text x="{x + 204}" y="{y + 326}" font-size="12" font-weight="700" fill="{spec["accent"]}" text-anchor="end">hook score</text></g>')
    o.append(f'<g opacity="0">{fade_in(6.2, 0.4, T)}<rect x="{x - 150}" y="{y + 296}" width="132" height="34" rx="17" fill="#22c55e"/>'
             f'<text x="{x - 132}" y="{y + 318}" font-size="13" font-weight="800" fill="#05230f">✓ human {round(textkit.check(AFTER_TEXT)["overall"])}</text></g>')
    return "\n".join(o)


def mock_post(spec):
    T = 10
    x, y, w, h = 800, 70, 410, 300
    o = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="20" fill="#ffffff"/>',
         f'<circle cx="{x + 40}" cy="{y + 42}" r="18" fill="url(#hg)"/>',
         f'<rect x="{x + 68}" y="{y + 30}" width="120" height="10" rx="5" fill="#1d2230"/>',
         f'<rect x="{x + 68}" y="{y + 48}" width="80" height="8" rx="4" fill="#c9cdd8"/>']
    lines = ["Nobody warns you that client 1", "sets your price for the next 10.", "", "I charged $400 for my first project."]
    for i, l in enumerate(lines):
        if l:
            o.append(f'<g opacity="0">{fade_in(0.6 + i * 0.7, 0.4, T)}<text x="{x + 24}" y="{y + 98 + i * 26}" font-size="16" '
                     f'font-weight="{700 if i < 2 else 500}" fill="#1d2230">{esc(l)}</text></g>')
    o.append(f'<g opacity="0">{fade_in(3.4, 0.4, T)}<text x="{x + 24}" y="{y + 202}" font-size="15" fill="#6b7180">...see more</text>'
             f'<line x1="{x + 24}" y1="{y + 214}" x2="{x + w - 24}" y2="{y + 214}" stroke="{spec["accent"]}" stroke-width="2" stroke-dasharray="6 5"/>'
             f'<text x="{x + w - 24}" y="{y + 232}" font-size="11" font-weight="700" fill="{spec["accent"]}" text-anchor="end">'
             f'what shows before the cut</text></g>')
    o.append(f'<g opacity="0">{fade_in(4.8, 0.4, T)}<rect x="{x + 24}" y="{y + 246}" width="170" height="36" rx="10" fill="{spec["accent"]}"/>'
             f'<text x="{x + 40}" y="{y + 270}" font-size="14" font-weight="800" fill="#fff">{hs(spec["hooks"][0], "linkedin")} STRONG opener</text></g>')
    o.append(f'<g opacity="0">{fade_in(6.0, 0.4, T)}<rect x="{x + 210}" y="{y + 246}" width="150" height="36" rx="10" fill="#22c55e"/>'
             f'<text x="{x + 226}" y="{y + 270}" font-size="14" font-weight="800" fill="#05230f">✓ preview ok</text></g>')
    return "\n".join(o)


def mock_video(spec):
    T = 10
    x, y = 800, 50
    o = [f'<rect x="{x}" y="{y}" width="410" height="230" rx="18" fill="url(#hg)"/>',
         f'<rect x="{x}" y="{y}" width="410" height="230" rx="18" fill="#000" opacity=".25"/>',
         f'<text x="{x + 26}" y="{y + 88}" font-size="38" font-weight="900" fill="#fff">6 HRS</text>',
         f'<text x="{x + 26}" y="{y + 134}" font-size="38" font-weight="900" fill="#fff">→ 40 MIN</text>',
         f'<circle cx="{x + 330}" cy="{y + 115}" r="44" fill="#fff" opacity=".95"/>',
         f'<path d="M{x + 318},{y + 95} L{x + 350},{y + 115} L{x + 318},{y + 135} z" fill="{spec["accent"]}"/>',
         f'<rect x="{x + 340}" y="{y + 196}" width="54" height="22" rx="5" fill="#000" opacity=".8"/>',
         f'<text x="{x + 350}" y="{y + 212}" font-size="12" font-weight="700" fill="#fff">12:48</text>',
         f'<text x="{x}" y="{y + 262}" font-size="16" font-weight="700" fill="#fff">I Cut My Editing Time From 6 Hours to 40 Minutes</text>']
    chips = [("TITLE", f'{round(writing.score_title("I Cut My Editing Time From 6 Hours to 40 Minutes", "ONE TAKE?")["overall"])} STRONG', spec["accent"], "#fff"), ("CHAPTERS", "4 valid", "#ffffff", "#0c0d14"),
             ("SHORTS", "3 found", "#22c55e", "#05230f")]
    for i, (k, v, bg, fg) in enumerate(chips):
        cx = x + i * 140
        o.append(f'<g opacity="0">{fade_in(1.2 + i * 1.2, 0.4, T)}<rect x="{cx}" y="{y + 284}" width="128" height="50" rx="12" fill="{bg}"/>'
                 f'<text x="{cx + 14}" y="{y + 303}" font-size="10" font-weight="800" fill="{fg}" opacity=".7" letter-spacing="1.2">{k}</text>'
                 f'<text x="{cx + 14}" y="{y + 324}" font-size="16" font-weight="800" fill="{fg}">{v}</text></g>')
    return "\n".join(o)


def mock_hub(spec):
    T = 10
    o = [f'<rect x="730" y="176" width="180" height="70" rx="16" fill="#ffffff"/>',
         '<text x="748" y="204" font-size="11" font-weight="800" fill="#6d4aff" letter-spacing="1.2">ONE IDEA</text>',
         '<text x="748" y="228" font-size="14" font-weight="700" fill="#1d2230">one take saves hours</text>']
    sc = [hs(line, plat) for plat, _, line in spec["hooks"]]
    targets = [("Instagram", "#dd2a7b", "camera", f"Reel  ·  {sc[0]} STRONG", 70),
               ("LinkedIn", "#0a66c2", "briefcase", f"Post  ·  {sc[1]} STRONG", 180),
               ("YouTube", "#ff0033", "play", f"Short  ·  {sc[2]} STRONG", 290)]
    for i, (name, col, ic, txt, ty) in enumerate(targets):
        o.append(f'<path d="M910,211 C960,211 960,{ty + 30} 1000,{ty + 30}" fill="none" stroke="{col}" stroke-width="2.5" '
                 f'stroke-dasharray="7 7"><animate attributeName="stroke-dashoffset" from="0" to="-28" dur="1s" repeatCount="indefinite"/></path>')
        o.append(f'<g opacity="0">{fade_in(1.0 + i * 1.1, 0.4, T)}<rect x="1000" y="{ty}" width="230" height="62" rx="16" fill="#ffffff"/>'
                 + icon(ic, 1016, ty + 16, 30, col)
                 + f'<text x="1058" y="{ty + 28}" font-size="15" font-weight="800" fill="#1d2230">{name}</text>'
                 f'<text x="1058" y="{ty + 47}" font-size="12.5" font-weight="700" fill="{col}">{txt}</text></g>')
    return "\n".join(o)


def mock_formats(spec):
    T = 9
    o = []
    frames = [(1000, 40, 200, 356, "short"), (770, 110, 210, 210, "square"), (790, 336, 400, 225 * 0 + 0, "")]
    # vertical phone-shaped frame
    o.append('<rect x="1004" y="36" width="210" height="370" rx="26" fill="#15161f" stroke="#ffffff" stroke-opacity=".25" stroke-width="2"/>')
    o.append('<rect x="1016" y="56" width="186" height="336" rx="18" fill="url(#hg)"/><rect x="1016" y="56" width="186" height="336" rx="18" fill="#0c0d14" opacity=".55"/>')
    rows = [["They", "seem", "like"], ["nice", "people."]]
    i = 0
    for r, row in enumerate(rows):
        spans = []
        for w in row:
            spans.append(f'<tspan fill="#ffffff">{w} <animate attributeName="fill" dur="{T}s" repeatCount="indefinite" '
                         f'values="#ffffff;#ffffff;#ffd43b;#ffffff;#ffffff" keyTimes="0;{(0.6 + i * 0.6) / T:.3f};'
                         f'{(0.7 + i * 0.6) / T:.3f};{(1.2 + i * 0.6) / T:.3f};1"/></tspan>')
            i += 1
        o.append(f'<text x="1109" y="{214 + r * 32}" font-size="22" font-weight="850" text-anchor="middle" '
                 f'xml:space="preserve">{"".join(spans)}</text>')
    o.append('<rect x="1016" y="384" width="186" height="8" fill="#ec4899"><animate attributeName="width" dur="9s" repeatCount="indefinite" values="0;186"/></rect>')
    # square frame
    o.append('<rect x="770" y="70" width="200" height="200" rx="16" fill="url(#hg)" opacity=".85"/>')
    o.append('<text x="870" y="166" font-size="17" font-weight="850" fill="#fff" text-anchor="middle">So I had to talk</text>'
             '<text x="870" y="190" font-size="17" font-weight="850" fill="#fff" text-anchor="middle">to my <tspan fill="#ffd43b">family.</tspan></text>')
    o.append('<text x="770" y="60" font-size="12" font-weight="700" fill="#c9cbd8" letter-spacing="1.4">SQUARE</text>')
    o.append('<text x="1004" y="428" font-size="12" font-weight="700" fill="#c9cbd8" letter-spacing="1.4">SHORT / REEL</text>')
    # wide frame
    o.append('<rect x="736" y="310" width="234" height="118" rx="12" fill="url(#hg)" opacity=".7"/>')
    o.append('<text x="853" y="374" font-size="13" font-weight="800" fill="#fff" text-anchor="middle">My Wi-Fi went down</text>')
    o.append('<text x="736" y="300" font-size="12" font-weight="700" fill="#c9cbd8" letter-spacing="1.4">WIDE</text>')
    return "\n".join(o)


MOCKS = {"reel": mock_reel, "post": mock_post, "video": mock_video, "hub": mock_hub, "formats": mock_formats}


# --------------------------------------------------------------------------- demo

def demo_static(spec):
    W, T = 1280, 14
    lines = spec["demo_lines"]
    H = 120 + len(lines) * 40 + 80
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Creator Crew Video at work">',
         "<style>", THEME, ".caret{animation:blink 1s steps(2) infinite}@keyframes blink{50%{opacity:0}}</style>",
         "<defs>", gradient("dg", spec["grad"]), "</defs>",
         f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18" fill="#0d1017" stroke="#2a2f3a"/>',
         f'<rect x="1" y="1" width="{W - 2}" height="44" rx="18" fill="#161a23"/><rect x="1" y="30" width="{W - 2}" height="15" fill="#161a23"/>',
         '<circle cx="28" cy="23" r="7" fill="#ff5f57"/><circle cx="50" cy="23" r="7" fill="#febc2e"/><circle cx="72" cy="23" r="7" fill="#28c840"/>',
         f'<text x="{W / 2}" y="28" font-family="{FONT}" font-size="13" fill="#8b93a1" text-anchor="middle">Claude  \u2014  Creator Crew Video</text>',
         f'<g font-family="{MONO}" font-size="15" style="white-space:pre" xml:space="preserve">']
    y = 50
    for i, (kind, text, col) in enumerate(lines):
        y += 40
        t0 = 0.4 + i * 1.0
        if kind == "you":
            body = f'<text x="36" y="{y}" fill="url(#dg)" font-weight="800">you</text><text x="86" y="{y}" fill="#fff">{esc(text)}</text>'
        elif kind == "crew":
            body = f'<text x="36" y="{y}" fill="#7d8597">crew</text><text x="86" y="{y}" fill="#9aa3b2">{esc(text)}</text>'
        elif kind == "head":
            body = f'<text x="86" y="{y}" fill="#ffffff" font-weight="700">{esc(text)}</text>'
        elif kind == "ok":
            body = (f'<text x="86" y="{y}" fill="{col}" font-weight="800">[ ok ]</text>'
                    f'<text x="160" y="{y}" fill="#d7dbe4">{esc(text)}</text>')
        else:
            body = f'<text x="86" y="{y}" fill="#9aa3b2">{esc(text)}</text>'
        o.append(f'<g opacity="0">{fade_in(t0, 0.4, T)}{body}</g>')
    y += 52
    tr = 0.4 + len(lines) * 1.0 + 0.3
    o.append(f'<g opacity="0">{fade_in(tr, 0.4, T)}<rect x="80" y="{y - 26}" width="{len(spec["ready"]) * 9.4 + 30}" height="38" rx="10" fill="url(#dg)"/>'
             f'<text x="96" y="{y - 1}" fill="#ffffff" font-weight="800">{esc(spec["ready"])}</text>'
             f'<rect class="caret" x="{len(spec["ready"]) * 9.4 + 120}" y="{y - 20}" width="9" height="20" fill="#ffffff"/></g>')
    o.append("</g></svg>")
    return "\n".join(o)


def demo(spec):
    if spec.get("demo_lines"):
        return demo_static(spec)
    W = 1280
    T = 16
    rows = []
    if spec["hook_platform"]:
        scored = sorted((writing.score_hook(h, spec["hook_platform"]) for h in spec["hooks"]), key=lambda r: -r["overall"])
        for r in scored:
            rows.append((r["overall"], r["band"], r["formula"] if r["formula"] != "unclassified" else "no formula", r["line"]))
    else:
        for plat, label, line in spec["hooks"]:
            r = writing.score_hook(line, plat)
            rows.append((r["overall"], r["band"], label, line))
    human = textkit.check(AFTER_TEXT)["overall"]
    H = 170 + len(rows) * 40 + 4 * 30 + 70
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
         f'aria-label="Creator Crew at work: scoring hooks and checking a draft">',
         "<style>", THEME, ".caret{animation:blink 1s steps(2) infinite}@keyframes blink{50%{opacity:0}}</style>",
         "<defs>", gradient("dg", spec["grad"]), "</defs>",
         f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18" fill="#0d1017" stroke="#2a2f3a"/>',
         f'<rect x="1" y="1" width="{W - 2}" height="44" rx="18" fill="#161a23"/><rect x="1" y="30" width="{W - 2}" height="15" fill="#161a23"/>',
         '<circle cx="28" cy="23" r="7" fill="#ff5f57"/><circle cx="50" cy="23" r="7" fill="#febc2e"/><circle cx="72" cy="23" r="7" fill="#28c840"/>',
         f'<text x="{W / 2}" y="28" font-family="{FONT}" font-size="13" fill="#8b93a1" text-anchor="middle">Claude  —  Creator Crew</text>',
         f'<g font-family="{MONO}" font-size="15" style="white-space:pre" xml:space="preserve">']
    y = 90
    o.append(f'<g opacity="0">{fade_in(0.3, 0.4, T)}<text x="36" y="{y}" fill="url(#dg)" font-weight="800">you</text>'
             f'<text x="86" y="{y}" fill="#ffffff">{esc(spec["ask"])}</text></g>')
    y += 40
    o.append(f'<g opacity="0">{fade_in(1.3, 0.4, T)}<text x="36" y="{y}" fill="#7d8597">crew</text>'
             f'<text x="86" y="{y}" fill="#9aa3b2">reading your profile: language, voice, speaking pace...</text></g>')
    y += 34
    head = "HOOKS  scored before you post" if spec["hook_platform"] else "ONE IDEA, A HOOK PER PLATFORM"
    o.append(f'<g opacity="0">{fade_in(2.3, 0.4, T)}<text x="86" y="{y}" fill="#ffffff" font-weight="700">{head}</text></g>')
    y += 10
    for i, (score, bandname, formula, line) in enumerate(rows):
        y += 40
        t0 = 3.0 + i * 0.9
        col = "#22c55e" if score >= 75 else ("#eab308" if score >= 55 else "#ef4444")
        width = int(score * 1.6)
        short = line if len(line) <= 66 else line[:63] + "..."
        o.append(f'<g opacity="0">{fade_in(t0, 0.4, T)}'
                 f'<text x="86" y="{y}" fill="{col}" font-weight="800">{score:5.1f}</text>'
                 f'<rect x="150" y="{y - 12}" width="160" height="12" rx="6" fill="#232836"/>'
                 f'<rect x="150" y="{y - 12}" width="0" height="12" rx="6" fill="{col}">'
                 f'<animate attributeName="width" dur="{T}s" repeatCount="indefinite" values="0;0;{width};{width};0" '
                 f'keyTimes="0;{t0 / T:.4f};{(t0 + 0.8) / T:.4f};0.97;1"/></rect>'
                 f'<text x="324" y="{y}" fill="{col}" font-weight="700">{bandname:<8}</text>'
                 f'<text x="420" y="{y}" fill="#7d8597">[{esc(formula)}]</text>'
                 f'<text x="420" y="{y + 19}" fill="#d7dbe4" font-size="13.5">{esc(short)}</text></g>')
        y += 4
    y += 30
    extra = spec["after_hooks"] + [f"human     {human:.0f} PASS   (AI filler removed, emoji and scripts kept)"]
    for i, line in enumerate(extra):
        y += 30
        o.append(f'<g opacity="0">{fade_in(3.0 + len(rows) * 0.9 + 0.6 + i * 0.7, 0.4, T)}'
                 f'<text x="86" y="{y}" fill="#9aa3b2">{esc(line)}</text></g>')
    y += 46
    tr = 3.0 + len(rows) * 0.9 + 0.6 + len(extra) * 0.7 + 0.5
    o.append(f'<g opacity="0">{fade_in(tr, 0.4, T)}<rect x="80" y="{y - 26}" width="{len(spec["ready"]) * 9.4 + 30}" height="38" rx="10" fill="url(#dg)"/>'
             f'<text x="96" y="{y - 1}" fill="#ffffff" font-weight="800">{esc(spec["ready"])}</text>'
             f'<rect class="caret" x="{len(spec["ready"]) * 9.4 + 120}" y="{y - 20}" width="9" height="20" fill="#ffffff"/></g>')
    o.append("</g></svg>")
    return "\n".join(o)


# --------------------------------------------------------------------------- steps

def steps(spec):
    W, H = 1280, 250
    T = 8
    cards = spec.get("steps_override") or [("1", "Install", "one command", "/plugin install ..."),
                                           ("2", "Set up once", "5 quick questions", "/crew"),
                                           ("3", "Just ask", "plain English works", spec["step3"]),
                                           ("4", "You post", "nothing goes out alone", spec["step4"])]
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="{FONT}" '
         'role="img" aria-label="Get started in four steps: install, set up once, ask, you post">',
         "<style>", THEME,
         ".card{fill:var(--panel);stroke:var(--line);stroke-width:1.4} .t{fill:var(--ink);font-size:21px;font-weight:750}"
         ".s{fill:var(--muted);font-size:14px} .c{font-family:" + MONO + ";font-size:13px;fill:var(--ink)} .chip{fill:var(--soft)}",
         "</style><defs>", gradient("sg", spec["grad"]), "</defs>"]
    cw, gap, x0 = 290, 26, 18
    for i, (n, title, sub, code) in enumerate(cards):
        x = x0 + i * (cw + gap)
        o.append(f'<rect class="card" x="{x}" y="20" width="{cw}" height="200" rx="20"/>')
        a, b, c = i / 4, (i + 0.85) / 4, (i + 1) / 4
        o.append(f'<rect x="{x}" y="20" width="{cw}" height="200" rx="20" fill="none" stroke="url(#sg)" stroke-width="3" opacity="0">'
                 f'<animate attributeName="opacity" dur="{T}s" repeatCount="indefinite" values="0;0;1;1;0;0" '
                 f'keyTimes="0;{max(a - 0.001, 0):.3f};{a + 0.02:.3f};{b:.3f};{c:.3f};1"/></rect>')
        o.append(f'<circle cx="{x + 44}" cy="68" r="24" fill="url(#sg)"/>'
                 f'<text x="{x + 44}" y="76" font-size="22" font-weight="800" fill="#fff" text-anchor="middle">{n}</text>'
                 f'<text class="t" x="{x + 24}" y="126">{esc(title)}</text>'
                 f'<text class="s" x="{x + 24}" y="150">{esc(sub)}</text>'
                 f'<rect class="chip" x="{x + 24}" y="168" width="{cw - 48}" height="34" rx="9"/>'
                 f'<text class="c" x="{x + 38}" y="190">{esc(code)}</text>')
        if i < 3:
            ax = x + cw + 4
            o.append(f'<path d="M{ax},120 l14,0 m-6,-6 l6,6 l-6,6" fill="none" stroke="var(--muted)" stroke-width="2.4" '
                     'stroke-linecap="round" stroke-linejoin="round"/>')
    o.append("</svg>")
    return "\n".join(o)


# --------------------------------------------------------------------------- crew

def crew(spec):
    W = 1280
    groups = spec["groups"]
    rows_max = max(len(items) for _, items in groups)
    H = 96 + rows_max * 84 + 20
    colw = (W - 36 - (len(groups) - 1) * 18) / len(groups)
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="{FONT}" '
         f'role="img" aria-label="The Creator Crew skills, grouped by job">',
         "<style>", THEME,
         ".card{fill:var(--panel);stroke:var(--line);stroke-width:1.2} .n{fill:var(--ink);font-size:15.5px;font-weight:750;"
         "font-family:" + MONO + "} .d{fill:var(--muted);font-size:13.5px} .g{font-size:12px;font-weight:800;letter-spacing:1.8px}"
         ".shine{animation:shine 6s ease-in-out infinite}@keyframes shine{0%,100%{opacity:0}50%{opacity:.9}}",
         "</style><defs>", gradient("cg", spec["grad"]), "</defs>"]
    for gi, (gname, items) in enumerate(groups):
        x = 18 + gi * (colw + 18)
        o.append(f'<rect x="{x}" y="22" width="{colw}" height="6" rx="3" fill="url(#cg)"/>')
        o.append(f'<text class="g" x="{x}" y="62" fill="{spec["accent"]}">{esc(gname)}</text>')
        if not items[0][0][:1].isdigit():
            o.append(f'<text x="{x + colw}" y="62" font-size="12" fill="var(--muted)" text-anchor="end">{len(items)}</text>')
        for ii, (name, desc) in enumerate(items):
            y = 80 + ii * 84
            delay = (gi * 1.3 + ii * 0.6) % 6
            o.append(f'<rect class="card" x="{x}" y="{y}" width="{colw}" height="70" rx="14"/>')
            o.append(f'<rect class="shine" style="animation-delay:{delay:.1f}s" x="{x}" y="{y}" width="4" height="70" rx="2" fill="url(#cg)"/>')
            if name:
                label = name if (name[0].isdigit() or " " in name or spec.get("mock") == "formats") else "/" + name
                o.append(f'<text class="n" x="{x + 18}" y="{y + 30}">{esc(label)}</text>')
                o.append(f'<text class="d" x="{x + 18}" y="{y + 52}">{esc(desc)}</text>')
            else:
                o.append(f'<text class="d" x="{x + 18}" y="{y + 41}">{esc(desc)}</text>')
    o.append("</svg>")
    return "\n".join(o)


# -------------------------------------------------------------------------- polish

def _wrap(text, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 > width:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    lines.append(cur)
    return lines


def polish(spec):
    W, H = 1280, 380
    T = 9
    before = textkit.check(BEFORE_TEXT)["overall"]
    after = textkit.check(AFTER_TEXT)["overall"]
    flagged = ["In today's fast-paced world", "leveraging", "crucial", "—", "game-changer", "Furthermore", "robust",
               "empowers", "elevate", "unlock the power", "Moreover", "it is important to note that", "seamless", "pivotal"]
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="{FONT}" '
         f'role="img" aria-label="Before and after: an AI-sounding draft scores {before:.0f}, a human draft scores {after:.0f}">',
         "<style>", THEME,
         ".card{fill:var(--panel);stroke:var(--line);stroke-width:1.2} .h{fill:var(--ink);font-size:18px;font-weight:800}"
         ".tx{fill:var(--ink);font-size:15px} .m{fill:var(--muted);font-size:13px}"
         ".bad{fill:#e5484d;font-weight:700;text-decoration:line-through;animation:bad 9s ease-in-out infinite}"
         "@keyframes bad{0%,12%{fill:var(--ink)}25%,95%{fill:#e5484d}}",
         "</style><defs>", gradient("pg", spec["grad"]), "</defs>"]
    for side, (x, label, text, score, col) in enumerate([(18, "BEFORE: sounds like AI", BEFORE_TEXT, before, "#ef4444"),
                                                         (668, "AFTER: sounds like you", AFTER_TEXT, after, "#22c55e")]):
        o.append(f'<rect class="card" x="{x}" y="18" width="594" height="344" rx="20"/>')
        o.append(f'<rect x="{x}" y="18" width="594" height="6" rx="3" fill="{col}"/>')
        o.append(f'<text class="h" x="{x + 26}" y="64">{esc(label)}</text>')
        lines = _wrap(text, 62)
        for i, l in enumerate(lines[:7]):
            yy = 100 + i * 25
            if side == 0:
                parts = [l]
                for f in flagged:
                    nxt = []
                    for p in parts:
                        if isinstance(p, tuple):
                            nxt.append(p)
                            continue
                        bits = p.split(f)
                        for bi, b in enumerate(bits):
                            if b:
                                nxt.append(b)
                            if bi < len(bits) - 1:
                                nxt.append((f,))
                    parts = nxt
                spans = "".join(f'<tspan class="bad">{esc(p[0])}</tspan>' if isinstance(p, tuple) else esc(p) for p in parts)
                o.append(f'<text class="tx" x="{x + 26}" y="{yy}" style="white-space:pre">{spans}</text>')
            else:
                o.append(f'<text class="tx" x="{x + 26}" y="{yy}">{esc(l)}</text>')
        # meter
        my = 290
        o.append(f'<text class="m" x="{x + 26}" y="{my}">human score</text>')
        o.append(f'<rect x="{x + 26}" y="{my + 12}" width="400" height="16" rx="8" fill="var(--soft)"/>')
        w = max(score * 4, 6)
        o.append(f'<rect x="{x + 26}" y="{my + 12}" width="6" height="16" rx="8" fill="{col}">'
                 f'<animate attributeName="width" dur="{T}s" repeatCount="indefinite" values="6;6;{w:.0f};{w:.0f};6" '
                 f'keyTimes="0;{0.1 + side * 0.3:.2f};{0.3 + side * 0.3:.2f};0.95;1"/></rect>')
        verdict = "PASS" if score >= 68 else "FIX"
        o.append(f'<text x="{x + 446}" y="{my + 27}" font-size="30" font-weight="850" fill="{col}">{score:.0f}</text>'
                 f'<text x="{x + 500}" y="{my + 27}" font-size="15" font-weight="800" fill="{col}">{verdict}</text>')
    o.append(f'<circle cx="640" cy="190" r="26" fill="url(#pg)"/>'
             f'<path d="M630,190 h18 m-7,-7 l7,7 l-7,7" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>')
    o.append("</svg>")
    return "\n".join(o)


VIDEO_BOARDS = {
    "creator-crew-video": "# template: joke\nMy Wi-Fi went down for five minutes.\nSo I had to talk to my family.\n"
                          "[pause 0.7]\n!They seem like nice people.\n",
    "_old_instagram": "# template: tips\n# background: gradient\n3 apps that save me an hour a day\n"
                              "1. A notes app that turns voice into text.\n2. A calendar that blocks focus time.\n"
                              "3. A browser extension that hides feeds.\n!Save this for later.\n",
    "_old_youtube": "# template: joke\nMy Wi-Fi went down for five minutes.\nSo I had to talk to my family.\n"
                            "[pause 0.7]\n!They seem like nice people.\n",
    "_old_hub": "# template: joke\nMy Wi-Fi went down for five minutes.\nSo I had to talk to my family.\n"
                    "[pause 0.7]\n!They seem like nice people.\n",
}


def video_frames(repo, spec, out_png):
    """Render a real video with crew.py and tile four of its frames into one image (needs FFmpeg)."""
    import shutil
    import subprocess
    import tempfile
    if repo not in VIDEO_BOARDS or not shutil.which("ffmpeg"):
        return False
    tmp = tempfile.mkdtemp()
    board = os.path.join(tmp, "board.txt")
    with open(board, "w", encoding="utf-8") as fh:
        fh.write(VIDEO_BOARDS[repo])
    mp4 = os.path.join(tmp, "v.mp4")
    crew_py = os.path.join(ROOT, "creator-crew-video", "skills", "crew-video", "video.py")
    env = dict(os.environ)
    subprocess.run([sys.executable, crew_py, "make", board, "--out", mp4, "--voice", "none",
                    "--color", spec["accent"], "--handle", "@yourhandle", "--json"], check=True, capture_output=True, env=env)
    mp4 = mp4 if os.path.exists(mp4) else mp4.replace(".mp4", "-short.mp4")
    info = json.loads(subprocess.run(["ffprobe", "-v", "error", "-print_format", "json", "-show_format", mp4],
                                     capture_output=True, text=True).stdout)
    dur = float(info["format"]["duration"])
    scenes = json.loads(subprocess.run([sys.executable, crew_py, "make", board, "--out", mp4, "--voice", "none",
                                        "--color", spec["accent"], "--handle", "@yourhandle", "--json"],
                                       capture_output=True, text=True, env=env).stdout)["sentences"]
    picks = [sc["start"] + (sc["end"] - sc["start"]) * 0.7 for sc in scenes]
    if len(picks) > 4:
        picks = [picks[0], picks[1], picks[len(picks) // 2 + 1], picks[-1]]
    picks = [min(t, dur - 0.1) for t in picks[:4]]
    frames = []
    for i, t in enumerate(picks):
        f = os.path.join(tmp, f"f{i}.png")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{t:.2f}", "-i", mp4, "-frames:v", "1",
                        "-vf", "scale=300:-1", f], check=True)
        frames.append(f)
    inputs = sum((["-i", f] for f in frames), [])
    n = len(frames)
    layout = "|".join(f"{i * 316}_0" for i in range(n))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error"] + inputs + [
        "-filter_complex", "".join(f"[{i}:v]format=rgba,pad=316:533:8:0:color=black@0[p{i}];" for i in range(n))
        + "".join(f"[p{i}]" for i in range(n)) + f"xstack=inputs={n}:layout={layout}", out_png], check=True)
    shutil.rmtree(tmp, ignore_errors=True)
    return True


def main():
    for repo, spec in PACKS.items():
        out = os.path.join(ROOT, repo, "assets")
        if not os.path.isdir(os.path.join(ROOT, repo)):
            continue
        os.makedirs(out, exist_ok=True)
        for name, fn in (("hero", hero), ("demo", demo), ("steps", steps), ("crew", crew), ("polish", polish)):
            if name in spec.get("skip", []):
                continue
            with open(os.path.join(out, f"{name}.svg"), "w", encoding="utf-8") as fh:
                fh.write(fn(spec))
        made = video_frames(repo, spec, os.path.join(out, "video-frames.png"))
        print(f"wrote {repo}/assets: hero, demo, steps, crew, polish" + (", video-frames" if made else ""))


if __name__ == "__main__":
    main()
