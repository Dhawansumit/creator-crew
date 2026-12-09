<div align="center">

# Creator Crew

**Your AI content team for Instagram, LinkedIn and YouTube, running inside Claude.**

One idea in. The crew plans it, writes it natively for each platform, checks every draft with real tools,
and learns from your own numbers. In your voice, in any language. You approve everything. You post.

![License: MIT](https://img.shields.io/badge/license-MIT-6d4aff)
![Claude skills](https://img.shields.io/badge/Claude-skills-0f9d8a)
![No API keys](https://img.shields.io/badge/API%20keys-none-2f6fe4)
![Any language](https://img.shields.io/badge/language-any-d93b62)

<img src="assets/crew-flow.svg" alt="How the Creator Crew agents work together across platforms" width="100%">

</div>

## Pick your crew

| Repo | For | Skills |
|---|---|---|
| [creator-crew-instagram](https://github.com/Dhawansumit/creator-crew-instagram) | Reels, captions, carousels, Stories, DMs | 12 |
| [creator-crew-linkedin](https://github.com/Dhawansumit/creator-crew-linkedin) | Posts, document carousels, inbox, comments | 11 |
| [creator-crew-youtube](https://github.com/Dhawansumit/creator-crew-youtube) | Scripts, titles, chapters, Shorts, retention | 11 |
| **creator-crew** (this repo) | Everything above, plus the cross-platform skills below | 3 + all |

Only use one platform? Install just that one. They all share one profile, so adding another later takes no setup.

## Install everything (Claude Code)

```
/plugin marketplace add Dhawansumit/creator-crew
```

Then install what you want:

```
/plugin install creator-crew@creator-crew
/plugin install creator-crew-instagram@creator-crew
/plugin install creator-crew-linkedin@creator-crew
/plugin install creator-crew-youtube@creator-crew
```

Updates arrive automatically when the crew improves. Prefer not to type commands? Paste
`https://github.com/Dhawansumit/creator-crew` into Claude Code and say *"install Creator Crew"*.

Then type `/crew` once to set up your profile (two short rounds of questions and 2 or 3 of your own posts).

## The cross-platform skills (only in this repo)

| Skill | What it does |
|---|---|
| `/crew-everywhere` | One idea into a Reel, a LinkedIn post and a YouTube Short at once. Same core facts, a scored hook per platform, each checked against that platform's rules. Not one text pasted three times. |
| `/crew-week` | One week across all your platforms, built around a single anchor piece, sized to the hours you actually have, exported as a calendar file with reminders. |
| `/crew-report` | One honest report from all your analytics exports: which posts beat *your own* median, which hook formulas did it, and three changes for next week. |
| `/crew` | Home base: your shared profile, the polish pass, and which skill to use next. |

## What is under the hood

Every repo ships `crew.py`, one toolkit on plain Python 3.8+ with no installs, no network and no API keys:

| Command | Does |
|---|---|
| `profile` | the shared creator profile every skill reads |
| `polish` | strips AI filler and hidden characters, keeps emoji and non-Latin scripts intact |
| `check` | scores how human a draft reads, and compares before vs after |
| `hook` | scores opening lines per platform (Reel, Short, long-form, LinkedIn, caption) |
| `timing` | beat sheet for a spoken script at your speaking pace |
| `preview` | what a caption, post or description shows before "more" |
| `title` | YouTube title and thumbnail pairing check |
| `slides` | carousel copy into PNG slides (Instagram) and a PDF (LinkedIn) |
| `trends` | ranks collected posts against each account's usual numbers |
| `stats` | reads an analytics export, auto-detects the columns, finds your outliers |
| `report` | one view across every platform |
| `calendar` | turns a plan into an `.ics` calendar file with reminders |
| `log` | records what you approved, on every platform |
| `cuts` | edit list from a transcript: dead air, filler, retakes |
| `chapters` | chapter markers built from a transcript, checked so YouTube accepts them |
| `shorts` | finds the Shorts hiding inside a long video's transcript |
| `retention` | reads a retention export: opening drop, sharp drops, steady fade |

Run `python3 skills/crew/bin/crew.py -h` to see every option.

## Principles

- **You post, not the AI.** No passwords, no auto-posting, nothing published without your yes.
- **Honest numbers only.** No invented results, followers or testimonials. Missing proof shows up as `{{your number}}`.
- **Your data stays on your machine** in `~/.claude/creator/`.
- **Any language, any timezone.** Nothing is hard-coded to one country.

## For maintainers

The shared toolkit lives here in `skills/crew/` and is copied into the platform repos:

```bash
python3 -m unittest discover tests     # run the test suite
python3 scripts/sync.py                # copy skills/crew + tests into the platform repos
python3 scripts/sync.py --check        # fail if any repo has drifted
python3 scripts/make_diagrams.py       # rebuild the animated README diagrams
python3 scripts/make_readmes.py        # rebuild the platform READMEs
```

The four repos are expected to sit side by side in one folder.

## Tutorials

Video walkthroughs are coming soon and will be linked here.

## License

MIT. See [LICENSE](LICENSE).
