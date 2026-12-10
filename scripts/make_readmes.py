#!/usr/bin/env python3
"""Generate README.md for all four Creator Crew repos from one template.

    python3 scripts/make_visuals.py   # first: builds the SVGs the READMEs show
    python3 scripts/make_readmes.py

Platform READMEs talk only about their own platform.
"""
import os

HUB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(HUB)
OWNER = "Dhawansumit"

PACKS = {
    "creator-crew-instagram": {
        "name": "Instagram", "color": "dd2a7b",
        "prompts": ["help me pick a niche for my Instagram",
                    "write me a reel about how I cut my editing time in half",
                    "plan my Instagram week, I have 4 hours",
                    "turn this video transcript into 5 carousels",
                    "reply to the comments on my last post"],
        "skills": [
            ("Plan", "insta-niche", "Not sure what to post about? Three to five niche options checked against real Reels, one recommendation, ten first ideas."),
            ("Plan", "insta-plan", "The week, sized to your hours, exported as a calendar file with reminders."),
            ("Plan", "insta-trends", "Top Reels in your niche, sorted by how much each beat that account's usual numbers."),
            ("Create", "insta-reel", "One idea into a Reel: three scored hooks, the spoken script, screen captions, a timed shot list."),
            ("Create", "insta-caption", "The caption, checked against the roughly 125 characters the feed shows before \"more\"."),
            ("Create", "insta-carousel", "A first slide that makes people swipe, the slide text, then real 1080x1350 PNG files."),
            ("Create", "insta-story", "A day of Stories: which sticker does which job, and how a Story opens a conversation."),
            ("Create", "insta-repurpose", "One video, podcast or article into a week of standalone posts."),
            ("Engage", "insta-replies", "Sorts the comments under your post and drafts replies, leads and questions first."),
            ("Engage", "insta-comment", "Comments on other people's posts that add something. Never just a fire emoji."),
            ("Engage", "insta-dm", "Keyword delivery, first messages, collab pitches and at most two follow-ups."),
            ("Engage", "insta-profile", "Grades your profile out of 100, then fixes the weakest parts first."),
            ("Measure", "insta-review", "Reads your Instagram export and shows what beat your own median, and why."),
        ],
        "why": [("🖼️", "Carousels as real images", "Approve the words, get 1080x1350 PNGs ready to upload."),
                ("🎯", "Hooks scored before you film", "Pick the strongest opening from real scores, not gut feel."),
                ("🧭", "Finds your niche", "Options checked against Reels that are outperforming right now."),
                ("📅", "Your week in your calendar", "Plans export to a calendar file with reminders."),
                ("📈", "Learns from your numbers", "Compares each post with your own median, not others' fame."),
                ("🌍", "Any language", "Write in yours, or switch per post: \"this one in Spanish\".")],
    },
    "creator-crew-linkedin": {
        "name": "LinkedIn", "color": "0a66c2",
        "prompts": ["write a LinkedIn post about what my first 10 clients taught me",
                    "turn my talk transcript into a week of posts and a carousel",
                    "sort my inbox and draft the replies worth sending",
                    "score my LinkedIn profile and fix the weakest part"],
        "skills": [
            ("Plan", "linkedin-plan", "The week, sized to your hours, exported as a calendar file with reminders."),
            ("Plan", "linkedin-trends", "Which openings are winning in your niche, judged against each author's usual numbers."),
            ("Create", "linkedin-post", "One idea into a post: scored openings, a full draft, and what shows before \"see more\"."),
            ("Create", "linkedin-carousel", "Document posts: slide text approved first, then a ready-to-upload PDF."),
            ("Create", "linkedin-repurpose", "One video, newsletter or talk into a week of standalone posts and a carousel."),
            ("Create", "linkedin-profile", "Grades your profile out of 100, then fixes the weakest parts first."),
            ("Engage", "linkedin-replies", "Sorts the comments under your post and drafts replies in the order that matters."),
            ("Engage", "linkedin-comment", "Comments that build your reputation on other people's posts. Never \"Great post!\"."),
            ("Engage", "linkedin-dm", "Connection notes, first messages and at most two follow-ups. No automation."),
            ("Engage", "linkedin-inbox", "Sorts your messages, spots automated sequences, drafts the replies worth sending."),
            ("Measure", "linkedin-review", "Reads your LinkedIn analytics export and shows what beat your own median."),
        ],
        "why": [("✂️", "Survives the \"see more\" cut", "Every opening is previewed the way a scrolling reader sees it."),
                ("🎯", "Openings scored", "Three options ranked by real scores before you publish."),
                ("📄", "Carousels as real PDFs", "Approve the slides, get a document post ready to upload."),
                ("📥", "Inbox sorted for you", "Leads first, automated sequences spotted, replies drafted."),
                ("📈", "Learns from your numbers", "Compares each post with your own median, not others' fame."),
                ("🌍", "Any language", "Write in yours, or switch per post: \"this one in German\".")],
    },
    "creator-crew-youtube": {
        "name": "YouTube", "color": "ff0033",
        "prompts": ["I want to start a YouTube channel, help me pick a niche",
                    "write a Short about my Wi-Fi going down and talking to my family",
                    "write the script for my video on growing a channel from zero",
                    "give me 5 title and thumbnail pairs for this video",
                    "find the Shorts hiding in this transcript",
                    "why are people leaving my video at minute 3?"],
        "skills": [
            ("Plan", "youtube-niche", "Not sure what your channel should be? Niche options checked against real outlier videos, one pick, ten first ideas."),
            ("Plan", "youtube-plan", "A week that fits your hours: one main video, a lighter piece, Shorts cut from the main one."),
            ("Plan", "youtube-trends", "Outlier videos in your niche, ranked against each channel's own median."),
            ("Create", "youtube-script", "One idea into a script: scored hooks, a cold open, re-hooks, timed to your pace."),
            ("Create", "youtube-package", "Title and thumbnail text as one pairing, ranked, with how the title reads on a phone."),
            ("Create", "youtube-seo", "The description, the chapters, a few useful tags, and the searches this video should win."),
            ("Create", "youtube-chapters", "Chapters from your transcript, checked so YouTube accepts them."),
            ("Create", "youtube-shorts", "Finds self-contained Shorts inside a long video and writes a new first line for each."),
            ("Edit", "youtube-cuts", "An edit list from your transcript: dead air, filler and retakes, with timecodes."),
            ("Edit", "youtube-replies", "Sorts your comments, drafts replies, picks the one to pin, saves video ideas."),
            ("Measure", "youtube-retention", "Reads your retention export: the opening drop, sharp drops, the steady fade."),
            ("Measure", "youtube-review", "Reads your Studio export and ends with the one fix that matters most."),
        ],
        "why": [("🎬", "Shorts found for you", "Self-contained clips spotted in your long videos, with timecodes."),
                ("🧭", "Finds your niche", "Channel ideas checked against videos that beat their channel's usual."),
                ("✂️", "Edit list in seconds", "Dead air, filler and retakes from your transcript, timecoded."),
                ("📉", "Retention explained", "Where viewers left, and what you were saying at that moment."),
                ("🏷️", "Titles that pair", "Title and thumbnail checked as one unit, including the phone view."),
                ("🌍", "Any language", "Script in yours, or switch per video.")],
    },
}


def badges(color):
    return (f'<p align="center">\n'
            f'  <a href="#-get-started-in-60-seconds"><img src="https://img.shields.io/badge/Install-in%2060%20seconds-{color}?style=for-the-badge" alt="Install in 60 seconds"></a>\n'
            f'  <a href="#-see-it-work"><img src="https://img.shields.io/badge/See%20it-work-1f2330?style=for-the-badge" alt="See it work"></a>\n'
            f'  <a href="#-meet-your-crew"><img src="https://img.shields.io/badge/Meet%20the-crew-1f2330?style=for-the-badge" alt="Meet the crew"></a>\n'
            f'</p>\n\n'
            f'<p align="center">\n'
            f'  <img src="https://img.shields.io/badge/license-MIT-{color}" alt="MIT">\n'
            f'  <img src="https://img.shields.io/badge/Claude-skills-0f9d8a" alt="Claude skills">\n'
            f'  <img src="https://img.shields.io/badge/API%20keys-none-2f6fe4" alt="No API keys">\n'
            f'  <img src="https://img.shields.io/badge/language-any-6d4aff" alt="Any language">\n'
            f'  <img src="https://img.shields.io/badge/tests-passing-22c55e" alt="Tests passing">\n'
            f'</p>\n')


def why_table(items):
    cells = [f'<td width="33%" valign="top"><h3>{e} {t}</h3>{d}</td>' for e, t, d in items]
    rows = ["<tr>" + "".join(cells[i:i + 3]) + "</tr>" for i in range(0, len(cells), 3)]
    return "<table>\n" + "\n".join(rows) + "\n</table>"


def shown(repo):
    """How the Claude desktop app lists a plugin: its name in lowercase words."""
    return repo.replace("-", " ").capitalize()


def desktop_steps(owner, repo, last):
    return f"""**🖥️ In the Claude desktop app**

1. Copy this page's address: `https://github.com/{owner}/{repo}`
2. In Claude, open **Plugins** → **Add** → **Add marketplace**
3. Paste the address and click **Sync**
4. {last}

> Typing `/plugin` in a normal chat does not work. Use the Plugins screen, or the Code tab below.

**⌨️ In Claude Code** (the terminal, or the Code tab in the desktop app)
"""


INSTALL = """{desktop}
```
/plugin marketplace add {owner}/{repo}
```

```
/plugin install {repo}@{repo}
```

Then type **`/crew`** once. Claude asks what you post about, who it's for, your language and timezone,
and asks for 2 or 3 of your own posts so it learns how you sound.

<details>
<summary><b>Other ways to install</b></summary>

- **Paste and go:** paste `https://github.com/{owner}/{repo}` into Claude Code and say *"install these skills"*.
- **Manual:** `git clone https://github.com/{owner}/{repo}.git`, then copy everything in `skills/` into `~/.claude/skills/`.

</details>"""

WHERE = """| Where | Works? |
|---|---|
| **Claude Code** in the terminal, the Claude desktop app (Code tab), VS Code or JetBrains, on **Windows, Mac or Linux** | ✅ Everything, including your saved profile{video_full} |
| **Claude Code on the web** (claude.ai/code) | ⚠️ Add the plugin from your claude.ai plugin settings. Writing and checks work; your profile is not kept on your computer{video_web} |
| **Claude chat** in the browser or desktop app (upload skills as a ZIP) | ⚠️ Writing and checks work; your profile is not remembered between chats{video_web} |
| **Phone apps** | ❌ Not supported for setup |

<sub>Windows: Claude Code runs natively; installing Git for Windows is recommended. Python 3.8+ is needed for the built-in checks.</sub>"""


FAQ = """<details>
<summary><b>Does it post for me?</b></summary>

No. It never asks for your passwords and never posts. It drafts, checks and plans. You stay in control.
</details>

<details>
<summary><b>Do I need to know how to code?</b></summary>

No. Claude runs everything. You just talk to it in plain words.
</details>

<details>
<summary><b>Does it work in my language?</b></summary>

Yes. Set your language once in your profile, or ask for a different one on any request.
Checks that only make sense in English are skipped automatically, and the report says so.
</details>

<details>
<summary><b>Windows? Mac? Linux?</b></summary>

All of them. Anywhere Claude Code and Python 3.8+ run. No installs, no API keys.
</details>

<details>
<summary><b>Can I change the word lists or hook formulas?</b></summary>

Yes. They are plain JSON files in `skills/crew/data/`. You can also add your own words in
`~/.claude/creator/lexicon-<language>.json` without touching the repo.
</details>"""


def prompt_block(prompts):
    return "\n>\n".join(f'> *"{x}"*' for x in prompts)


def video_full(p):
    return " and **video making** (needs the free FFmpeg; the skill helps you install it)" if p.get("video") else ""


def video_web(p):
    return ". Video making needs Claude Code on your own computer" if p.get("video") else ""


def video_section(p):
    kind = {"Instagram": "Reel", "YouTube": "Short or video"}.get(p["name"])
    if not kind:
        return ""
    return f"""## 🎬 Cinematic AI footage? Planned here.

Approve a script, and the crew also writes a **shot list with prompts** for Higgsfield, Google Flow or Veo,
Kling or Runway (same character and look in every shot) plus the **voice-over text** for ElevenLabs.
Then **[Creator Crew Video](https://github.com/{OWNER}/creator-crew-video)**, a separate free skill, joins the clips
with your voice-over and captions into a finished {kind}. It also edits your own recordings.

"""


def render(repo, p):
    by_group = {}
    for g, n, d in p["skills"]:
        by_group.setdefault(g, []).append((n, d))
    detail = "\n".join(f"| **{g}** | `/{n}` | {d} |" if i == 0 else f"| | `/{n}` | {d} |"
                       for g, items in by_group.items() for i, (n, d) in enumerate(items))
    return f"""<p align="center">
  <img src="assets/hero.svg" width="100%" alt="Creator Crew for {p['name']}: your AI content team">
</p>

{badges(p['color'])}
<p align="center"><b>{len(p['skills'])} Claude skills that plan, write, check and improve your {p['name']} content.<br>
In your voice. In your language. You approve everything, you post.</b></p>

<br>

## ✨ See it work

<p align="center"><img src="assets/demo.svg" width="100%" alt="The crew scoring hooks and checking a draft"></p>

<p align="center"><sub>Every score above is calculated by the toolkit that ships in this repo. Run it yourself and get the same numbers.</sub></p>

## 🚀 Get started in 60 seconds

<p align="center"><img src="assets/steps.svg" width="100%" alt="Install, set up once, ask, you post"></p>

{INSTALL.format(owner=OWNER, repo=repo, desktop=desktop_steps(OWNER, repo, f"Click **Install** next to *{shown(repo)}*"))}

**Then just ask.** No commands to memorise:

{prompt_block(p['prompts'])}

{video_section(p)}## 🧑‍🤝‍🧑 Meet your crew

<p align="center"><img src="assets/crew.svg" width="100%" alt="The skills, grouped by job"></p>

<details>
<summary><b>What every skill does</b></summary>

| | Skill | What it does |
|---|---|---|
{detail}
| **Home** | `/crew` | Your profile, the polish pass, and which skill to use next. |

</details>

## 🗣️ Sounds like you, not like AI

<p align="center"><img src="assets/polish.svg" width="100%" alt="Before and after: AI-sounding draft versus a human draft"></p>

Every draft goes through **polish** and **check** before you see it:

- **Cuts the filler** that makes text sound generated ("leverage", "game-changer", "in today's fast-paced world"...).
- **Fixes hidden characters** that keyboards never type, while **keeping** emoji sequences and the joiners that Hindi, Bengali, Arabic and other scripts need.
- **Scores the result** from 0 to 100 and flags patterns that need a human touch, so the final version sounds like *you*.

## 🔁 How the crew works together

<p align="center"><img src="assets/crew-flow.svg" width="100%" alt="How the agents hand work to each other"></p>

## 💡 Why creators pick Creator Crew

{why_table(p['why'])}

## 🖥️ Where it works

{WHERE.format(video_full=video_full(p), video_web=video_web(p))}

## 🔒 Your data stays yours

Everything the crew remembers lives in `~/.claude/creator/` on **your** machine: your profile, what you approved,
your plan and your stats. Nothing is uploaded. No social media login is ever needed.

## ❓ FAQ

{FAQ}

## 🛠️ Under the hood

The skills call `crew.py`, one toolkit with 18 commands on plain Python. Run `python3 skills/crew/bin/crew.py -h`
to see them, and `python3 -m unittest discover tests` to run the test suite.

## 📺 Tutorials

Video walkthroughs are coming soon and will be linked here.

<br>

<p align="center"><sub>MIT licensed. See <a href="LICENSE">LICENSE</a>.</sub></p>
"""


HUB_SKILLS = [("crew-everywhere", "One idea into a Reel, a LinkedIn post and a YouTube Short at once, each with its own scored hook."),
              ("crew-week", "One week across all your platforms, built around a single anchor piece, exported to your calendar."),
              ("crew-report", "All your analytics in one view: which posts beat your own median, and the 3 changes to make next."),
              ("crew", "Your profile, the polish pass, and which skill to use next.")]


def render_hub():
    rows = "\n".join(f"| `/{n}` | {d} |" for n, d in HUB_SKILLS)
    plat = [("creator-crew-instagram", "Instagram", "dd2a7b", "13 skills", "Niche, Reels, captions, carousels, Stories, DMs"),
            ("creator-crew-linkedin", "LinkedIn", "0a66c2", "11 skills", "Posts, PDF carousels, inbox, comments"),
            ("creator-crew-youtube", "YouTube", "ff0033", "12 skills", "Niche, scripts, titles, chapters, Shorts"),
            ("creator-crew-video", "Video", "ec4899", "finishing", "Edit recordings, join AI clips, captions, every format")]
    cards = "".join(f'<td width="25%" align="center" valign="top"><a href="https://github.com/{OWNER}/{r}">'
                    f'<img src="https://img.shields.io/badge/{n}-{c.replace(" ", "%20")}-{col}?style=for-the-badge" alt="{n}"></a>'
                    f"<br><br>{d}<br><br><code>/plugin install {r}@creator-crew</code></td>"
                    for r, n, col, c, d in plat)
    why = why_table([("🧠", "One idea, every platform", "Native formats with a scored hook each. Never one text pasted three times."),
                     ("📅", "One week, one calendar", "Sized to your hours, exported with reminders."),
                     ("📈", "One honest report", "Every platform judged against your own median."),
                     ("🗣️", "Sounds like you", "Filler cut, hidden characters fixed, emoji and scripts kept."),
                     ("🌍", "Any language, any timezone", "Nothing is hard-coded to one country."),
                     ("🔒", "Your data stays local", "No logins, no API keys, nothing uploaded.")])
    prompts = prompt_block(["post this everywhere: recording in one take saves me hours",
                            "plan my week across all three, I have 6 hours",
                            "how did my content do this month?"])
    return f"""<p align="center">
  <img src="assets/hero.svg" width="100%" alt="Creator Crew: your AI content team for Instagram, LinkedIn and YouTube">
</p>

{badges('6d4aff')}
<p align="center"><b>One idea in. Native posts for Instagram, LinkedIn and YouTube out.<br>
Planned, written and checked by real tools, in your voice and your language. You approve, you post.</b></p>

<br>

## ✨ See it work

<p align="center"><img src="assets/demo.svg" width="100%" alt="One idea turned into a hook for every platform"></p>

<p align="center"><sub>Every score above is calculated by the toolkit that ships in this repo.</sub></p>

## 🚀 Get started in 60 seconds

<p align="center"><img src="assets/steps.svg" width="100%" alt="Install, set up once, ask, you post"></p>

{desktop_steps(OWNER, "creator-crew", "Every pack appears in the list. Click **Install** next to *Creator crew*, then next to each platform you use")}
```
/plugin marketplace add {OWNER}/creator-crew
```

```
/plugin install creator-crew@creator-crew
```

Then add the platforms you use:

<table><tr>{cards}</tr></table>

Type **`/crew`** once to set up your profile. Every platform reads the same profile, so adding another one later takes no setup.

**Then just ask:**

{prompts}

## 🧑‍🤝‍🧑 Meet your crew

<p align="center"><img src="assets/crew.svg" width="100%" alt="The cross-platform skills and the three platform packs"></p>

| Skill | What it does |
|---|---|
{rows}

## 🎬 From script to cinematic video

Every pack writes the script **and** a shot list with prompts for AI video tools (Higgsfield, Google Flow or Veo,
Kling, Runway) plus voice-over text for ElevenLabs. **[Creator Crew Video](https://github.com/{OWNER}/creator-crew-video)**
then joins the clips with the voice-over and captions in every format, and edits your own recordings too.

## 🗣️ Sounds like you, not like AI

<p align="center"><img src="assets/polish.svg" width="100%" alt="Before and after: AI-sounding draft versus a human draft"></p>

## 🔁 How the crew works together

<p align="center"><img src="assets/crew-flow.svg" width="100%" alt="How the agents hand work to each other across platforms"></p>

## 💡 Why creators pick Creator Crew

{why}

## 🖥️ Where it works

{WHERE.format(video_full=video_full({"video": True}), video_web=video_web({"video": True}))}

## ❓ FAQ

{FAQ}

## 🛠️ For maintainers

```bash
python3 -m unittest discover tests     # run the test suite
python3 scripts/sync.py                # copy the shared toolkit into the platform repos
python3 scripts/make_visuals.py        # rebuild the animated README visuals
python3 scripts/make_diagrams.py       # rebuild the flow diagrams
python3 scripts/make_readmes.py        # rebuild all four READMEs
python3 scripts/package.py             # zip each skill for the Claude app
```

## 📺 Tutorials

Video walkthroughs are coming soon and will be linked here.

<br>

<p align="center"><sub>MIT licensed. See <a href="LICENSE">LICENSE</a>.</sub></p>
"""


def render_video():
    repo = "creator-crew-video"
    where = WHERE.format(video_full=video_full({"video": True}), video_web=video_web({"video": True}))
    why = why_table([("✂️", "Clean edits in seconds", "Pauses, filler and retakes cut from your recording, sound levelled."),
                     ("🎬", "AI clips into one film", "Higgsfield, Flow, Veo or Kling shots joined with crossfades."),
                     ("🗣️", "Any voice-over", "Your ElevenLabs file, your own voice, or a free natural voice."),
                     ("💬", "Captions that pop", "Each word lights up as it is spoken, or clean phrase captions."),
                     ("📐", "Every format at once", "Short, Reel, YouTube, square and portrait from one command."),
                     ("🔒", "Runs on your computer", "Free, no API keys, nothing uploaded. Windows, Mac and Linux.")])
    faq = """<details>
<summary><b>Does it create AI footage like Higgsfield or Google Flow?</b></summary>

No, and it does not try to. Use those tools for the footage. The Creator Crew writing skills plan it for you
(shot list, prompts that keep the same look and character, voice-over text), and this skill finishes it:
joins the clips, adds the voice-over, captions and every format.
</details>

<details>
<summary><b>Does it upload for me?</b></summary>

No. You get the files and upload them yourself.
</details>

<details>
<summary><b>What do I need installed?</b></summary>

The free FFmpeg (one command; the skill shows the right one for your computer; on Mac it is `ffmpeg-full`).
The natural voice is optional: only needed if you want a script read aloud (`video.py setup`, once, about 400 MB).
</details>

<details>
<summary><b>Can I use my own voice-over, music or footage?</b></summary>

Yes. `--voice-file` takes any voice recording or ElevenLabs export, `--music` your own track, and `join` takes
clips from any tool or camera.
</details>"""
    return f"""<p align="center">
  <img src="assets/hero.svg" width="100%" alt="Creator Crew Video: edit, caption and finish your videos">
</p>

{badges('ec4899')}
<p align="center"><b>Cut your recording. Join AI clips with a voice-over. Add captions. Get every format.<br>
The finishing room for your videos, running on your own computer.</b></p>

<br>

## ✨ See it work

<p align="center"><img src="assets/demo.svg" width="100%" alt="Joining AI clips with a voice-over into finished videos"></p>

## 🚀 Get started

<p align="center"><img src="assets/steps.svg" width="100%" alt="Install, bring footage, say what you want, get every format"></p>

{desktop_steps(OWNER, repo, f"Click **Install** next to *{shown(repo)}*")}
```
/plugin marketplace add {OWNER}/{repo}
```

```
/plugin install {repo}@{repo}
```

Then just ask:

{prompt_block(["cut the pauses from my recording and add captions",
               "join these Higgsfield clips with my ElevenLabs voice-over, as a Short and a YouTube video",
               "make a vertical version of this video for Reels",
               "make a podcast clip from 12:40 to 13:20 of my episode"])}

The first time, the skill checks your computer and helps you install the free FFmpeg if needed.

## 🧰 What it does

| Tool | What you get |
|---|---|
| **edit** | Your recording with pauses, "um"s and retakes cut, captions burned in, sound levelled, optional vertical crop |
| **join** | Clips from any AI video tool or camera joined with crossfades, a voice-over, captions, music, every format |
| **format** | Any video as a Short, Reel, YouTube video, square or portrait post, cropped or on a blurred fill |
| **captions** | Word-by-word or phrase captions on any video, from its transcript |
| **podcast** | A clip of your audio with a moving waveform, cover image, title and captions |
| **make** | A quick captioned voice video from a script, when you have no footage |

<p align="center"><img src="assets/crew.svg" width="100%" alt="What you bring, the tools, formats and sound"></p>

## 🎬 Cinematic AI footage, start to finish

1. **Plan:** ask the Creator Crew Instagram or YouTube pack for a script. It also writes a **shot list with prompts**
   for Higgsfield, Google Flow or Veo, Kling or Runway (same character and look in every shot) and the
   **voice-over text** for ElevenLabs.
2. **Generate:** create the clips and the voice in those tools (or through their Claude connectors, if you have them).
3. **Finish:** say *"join these clips with my voice-over"*. Creator Crew Video stitches them into one film with
   captions, your brand style and every format.

## 💡 Why creators pick it

{why}

## 🖥️ Where it works

{where}

## ❓ FAQ

{faq}

## 🛠️ Under the hood

`skills/crew-video/video.py` with `doctor`, `setup`, `voices`, `sample`, `edit`, `join`, `format`, `captions` and
`make`. Plain Python plus FFmpeg; the optional voice is the open Kokoro model through the light ONNX runtime,
installed in its own folder. Run `python3 -m unittest discover tests` for the test suite.

## 📺 Tutorials

Video walkthroughs are coming soon and will be linked here.

<br>

<p align="center"><sub>You are responsible for the content you create and publish, including rights to any music,
footage or text you use. MIT licensed. See <a href="LICENSE">LICENSE</a>.</sub></p>
"""


def main():
    for repo, spec in PACKS.items():
        path = os.path.join(ROOT, repo)
        if os.path.isdir(path):
            with open(os.path.join(path, "README.md"), "w", encoding="utf-8") as fh:
                fh.write(render(repo, spec))
            print(f"wrote {repo}/README.md")
    with open(os.path.join(HUB, "README.md"), "w", encoding="utf-8") as fh:
        fh.write(render_hub())
    print("wrote creator-crew/README.md")
    vpath = os.path.join(ROOT, "creator-crew-video")
    if os.path.isdir(vpath):
        with open(os.path.join(vpath, "README.md"), "w", encoding="utf-8") as fh:
            fh.write(render_video())
        print("wrote creator-crew-video/README.md")


if __name__ == "__main__":
    main()
