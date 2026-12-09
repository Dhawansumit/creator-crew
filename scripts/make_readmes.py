#!/usr/bin/env python3
"""Generate README.md for the three platform repos from one template, so they
stay consistent. The hub README is written by hand.

    python3 scripts/make_readmes.py
"""
import os

HUB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(HUB)
OWNER = "Dhawansumit"

SAMPLES = {}
for name in ("hook", "li", "shorts", "polish"):
    path = os.path.join(HUB, "docs", "samples", f"{name}.txt")
    if os.path.exists(path):
        with open(path, encoding="utf-8") as fh:
            SAMPLES[name] = fh.read().rstrip()

PACKS = {
    "creator-crew-instagram": {
        "platform": "Instagram",
        "tagline": "An AI content team for your Instagram, running inside Claude.",
        "pitch": ("Twelve skills that plan your week, write Reels you can film in one take, check captions "
                  "against what the feed actually shows, render carousels to images, handle comments and DMs, "
                  "and learn from your own numbers. In your voice, in your language."),
        "try": "write me a reel about how I cut my editing time in half",
        "skills": [
            ("insta-reel", "One idea into a Reel: three scored hooks, the spoken script, separate screen text, a timed beat sheet."),
            ("insta-caption", "The caption, checked against the roughly 125 characters the feed shows before \"more\"."),
            ("insta-carousel", "Carousels: a first slide that makes people swipe, the slide text, then real 1080x1350 PNG files."),
            ("insta-story", "A day of Stories: which sticker does which job, and how a Story opens a DM conversation."),
            ("insta-trends", "Top Reels in your niche, sorted by how much each one outperformed that account's usual numbers."),
            ("insta-plan", "The week, sized to your hours, exported as a calendar file with reminders."),
            ("insta-profile", "Grades your profile out of 100, then fixes the weakest parts first."),
            ("insta-comment", "Comments on other people's posts that add something. Never just a fire emoji."),
            ("insta-replies", "Sorts the comments under your post and drafts replies, leads and questions first."),
            ("insta-dm", "Keyword delivery, first messages, collab pitches and at most two follow-ups."),
            ("insta-repurpose", "One video, podcast or article into a week of standalone posts."),
            ("insta-review", "Reads your Instagram export and shows what beat your own median, and why."),
        ],
        "sample_key": "hook",
        "files": "Carousels render to ready-to-upload 1080x1350 PNG slides. Plans render to a calendar file.",
        "sample_cmd": "python3 skills/crew/bin/crew.py hook hooks.txt --platform reel",
        "sample_intro": "Hooks are scored before you film, so you pick the strongest opening instead of guessing:",
    },
    "creator-crew-linkedin": {
        "platform": "LinkedIn",
        "tagline": "An AI content team for your LinkedIn, running inside Claude.",
        "pitch": ("Eleven skills that plan your week, write posts whose first lines survive the \"see more\" cut, "
                  "render document carousels to PDF, triage your inbox, reply to comments, and learn from your "
                  "own analytics. In your voice, in your language."),
        "try": "write a LinkedIn post about what I learned from my first 10 clients",
        "skills": [
            ("linkedin-post", "One idea into a post: scored openings, a full draft, and a preview of what shows before \"see more\"."),
            ("linkedin-carousel", "Document posts: slide copy approved first, then a ready-to-upload PDF."),
            ("linkedin-inbox", "Sorts your messages, spots automated sequences, drafts the replies worth sending."),
            ("linkedin-trends", "Which openings are winning in your niche, judged against each author's usual numbers."),
            ("linkedin-plan", "The week, sized to your hours, exported as a calendar file with reminders."),
            ("linkedin-profile", "Grades your profile out of 100, then fixes the weakest parts first."),
            ("linkedin-comment", "Comments that build your reputation on other people's posts. Never \"Great post!\"."),
            ("linkedin-replies", "Sorts the comments under your post and drafts replies in the order that matters."),
            ("linkedin-dm", "Connection notes, first messages and at most two follow-ups. No automation, no spam."),
            ("linkedin-repurpose", "One video, newsletter or talk into a week of standalone posts and a carousel."),
            ("linkedin-review", "Reads your LinkedIn analytics export and shows what beat your own median."),
        ],
        "sample_key": "li",
        "files": "Document carousels render to a ready-to-upload PDF. Plans render to a calendar file.",
        "sample_cmd": "python3 skills/crew/bin/crew.py preview post.txt --platform linkedin",
        "sample_intro": "Every post is previewed the way a scrolling reader sees it, before you publish:",
    },
    "creator-crew-youtube": {
        "platform": "YouTube",
        "tagline": "An AI content team for your YouTube channel, running inside Claude.",
        "pitch": ("Eleven skills that plan your week around the hours you have, write scripts with scored hooks, "
                  "pair titles with thumbnails, build valid chapters, find the Shorts hiding in your long videos, "
                  "turn a transcript into an edit list, and read your retention graph. In your voice, in your language."),
        "try": "find the Shorts in this transcript and write a new first line for each",
        "skills": [
            ("youtube-script", "One idea into a script: scored hooks, a cold open, retention beats, timed to your pace."),
            ("youtube-package", "Title and thumbnail text as one pairing, ranked, with how the title reads on a phone."),
            ("youtube-seo", "The description, the chapters, a few useful tags, and the searches this video should win."),
            ("youtube-chapters", "Chapters from your transcript, checked against YouTube's rules so they actually show."),
            ("youtube-shorts", "Finds self-contained Shorts inside a long video and writes a new first line for each."),
            ("youtube-cuts", "An edit list from your transcript: dead air, filler and retakes, with timecodes."),
            ("youtube-retention", "Reads your retention export: the opening drop, the sharp drops, the steady fade, and what you said there."),
            ("youtube-trends", "Outlier videos in your niche, ranked against each channel's own median."),
            ("youtube-plan", "A week that fits your hours: one main video, a lighter piece, Shorts cut from the main one."),
            ("youtube-replies", "Sorts your comments, drafts replies, picks the one to pin, saves video ideas."),
            ("youtube-review", "Reads your Studio export and ends with the one fix that matters most."),
        ],
        "sample_key": "shorts",
        "files": "Chapters are validated before you paste them, edit lists come with timecodes, and plans render to a calendar file.",
        "sample_cmd": "python3 skills/crew/bin/crew.py shorts transcript.srt --count 2",
        "sample_intro": "Shorts are found inside your long videos from the transcript alone, with nothing uploaded:",
    },
}

OTHERS = [("creator-crew", "the hub: one idea on every platform, one weekly plan, one report"),
          ("creator-crew-instagram", "Instagram"), ("creator-crew-linkedin", "LinkedIn"), ("creator-crew-youtube", "YouTube")]


def render(repo, p):
    url = f"https://github.com/{OWNER}/{repo}"
    rows = "\n".join(f"| `/{n}` | {d} |" for n, d in p["skills"])
    sample = SAMPLES.get(p["sample_key"], "")
    count = len(p["skills"])
    return f"""<div align="center">

# Creator Crew for {p['platform']}

**{p['tagline']}**

{p['pitch']}

![License: MIT](https://img.shields.io/badge/license-MIT-6d4aff)
![Claude skills](https://img.shields.io/badge/Claude-skills-0f9d8a)
![No API keys](https://img.shields.io/badge/API%20keys-none-2f6fe4)
![Any language](https://img.shields.io/badge/language-any-d93b62)

<img src="assets/crew-flow.svg" alt="How the Creator Crew {p['platform']} agents work together" width="100%">

</div>

## Start here (2 minutes, no coding)

**1. Install.** Pick whichever matches how you use Claude:

| You use | Do this |
|---|---|
| **Claude Code** (terminal or desktop app) | Type `/plugin marketplace add {OWNER}/{repo}` then `/plugin install {repo}@{repo}` |
| **Claude Code, the lazy way** | Paste `{url}` into Claude and say *"install these skills"* |
| **Manual** | `git clone {url}.git` then copy everything in `skills/` into `~/.claude/skills/` |

**2. Set up once.** Type `/crew`. Claude asks two short rounds of questions (what you post about, who for,
which language, your timezone, how many hours a week) and asks for 2 or 3 of your own posts so it learns how
you sound. You only do this once: every skill reads the same profile.

**3. Just ask.** Commands are optional. Plain sentences work:

> *"{p['try']}"*

Nothing is ever posted for you. The crew drafts, checks and plans. You post.

## The {count} skills

| Skill | What it does |
|---|---|
{rows}
| `/crew` | Shared home base: your profile, the polish pass, and which skill to use next. |

## Checked by real tools, not vibes

Every pack ships `crew.py`, one toolkit with 17 commands. It runs on plain Python 3.8+ with no installs,
no network and no API keys. The skills call it for you, but you can run it yourself too.

{p['sample_intro']}

```
$ {p['sample_cmd']}
{sample}
```

Every draft also passes through the **polish** step before you see it. It removes AI filler phrases and
the hidden characters that keyboards never type. Unlike simple find-and-replace cleaners, it **keeps** the
joiners that emoji such as family and flag sequences need, and the ones that Hindi, Bengali, Arabic and
other scripts use inside words:

```
$ python3 skills/crew/bin/crew.py polish draft.txt --report
{SAMPLES.get('polish', '')}
```

## What makes Creator Crew different

- **Set up once.** Your voice, language and timezone live in one profile that every skill reads.
- **Any language.** Set it in your profile, or override per request (*"write this one in Spanish"*). Checks that
  only make sense in English are skipped, and the report says so.
- **Your week lands in your calendar.** Plans export to a `.ics` file with reminders for Google, Apple or Outlook calendars.
- **Learns from your own numbers.** Import the analytics export from the app; the crew compares each post with
  *your* median, not someone else's follower count, and links results to the hook formulas you used.
- **Real files, not just text.** {p['files']}
- **Honest by design.** No invented numbers, results or testimonials. Missing proof shows up as `{{{{your number}}}}`.
- **Tested.** `python3 -m unittest discover tests` runs the toolkit's test suite.

## Your data stays yours

Everything the crew remembers lives in `~/.claude/creator/` on your own machine: your profile, a log of what you
approved, your plan, trend notes and imported stats. Nothing is uploaded, and no social media login is ever needed.

## Tutorials

Video walkthroughs (installing, first setup, and each skill) are coming soon and will be linked here.

## FAQ

**Does it post for me?** No. It never asks for your passwords. You stay in control of what goes out.

**Do I need to know Python?** No. Claude runs the tools. You just talk to it.

**Windows?** Yes, anywhere Claude Code and Python 3.8+ run.

**Can I change the word lists or hook formulas?** Yes. They are plain JSON in `skills/crew/data/`, and you can add
your own words in `~/.claude/creator/lexicon-<language>.json` without touching the repo.

## License

MIT. See [LICENSE](LICENSE).
"""


def main():
    for repo, spec in PACKS.items():
        path = os.path.join(ROOT, repo)
        if os.path.isdir(path):
            with open(os.path.join(path, "README.md"), "w", encoding="utf-8") as fh:
                fh.write(render(repo, spec))
            print(f"wrote {repo}/README.md")


if __name__ == "__main__":
    main()
