---
name: crew-week
description: >-
  Plans one week of content across Instagram, LinkedIn and YouTube together,
  sized to the hours the creator actually has, built around one main idea that
  feeds the smaller posts, and exported as a calendar file they can import into
  Google Calendar, Apple Calendar or Outlook. Use when the user asks for a
  weekly schedule, a content calendar, "what goes out this week", "plan
  Monday to Sunday across my platforms", or "crew-week".
---

# crew-week

**You get:** a realistic week across every platform the creator uses, where
one main piece feeds the rest, plus a `.ics` file with reminders so the plan
lands in their real calendar.

Toolkit: `python3 ../crew/bin/crew.py <command>` (the `crew` folder sits next to
this one; on Windows, use `py` instead of `python3` if `python3` is not found).

## 1. Load the creator and what they know

- `python3 ../crew/bin/crew.py profile --json`: use `platforms`,
  `hours_per_week`, `posting_days`, `timezone` and `language`. If
  `hours_per_week` is empty, ask for it. It shapes everything.
- `python3 ../crew/bin/crew.py report`: if stats exist, note what worked.
- Read `~/.claude/creator/trends/*.md` if present.
- `python3 ../crew/bin/crew.py log --last 15`: avoid repeating last week's
  topics and hook formulas.

## 2. Choose the anchor

Every week has one **anchor**: the biggest piece, usually the one with the most
substance (a YouTube video, a long LinkedIn post, a carousel). Propose two
anchor ideas based on what their numbers and trends say, and let the user pick.

## 3. Size the week to their hours

Rough effort per piece (adjust if the user says they are faster or slower):

| Piece | Hours |
|---|---|
| YouTube long-form | 4 to 8 |
| Carousel | 1 to 1.5 |
| Reel or Short (filmed) | 0.5 to 1 |
| LinkedIn text post | 0.5 |
| Short cut from an existing video | 0.25 |
| Engagement block (replies and comments) | 0.25 per day |

Add pieces until the hours run out, anchor first, engagement always included.
If the hours cannot fit even the anchor, swap in a lighter anchor rather than
overbooking. A plan they finish beats a plan they abandon.

## 4. Spread it out

- Only use their `posting_days`; if empty, suggest three days spread across the
  week and ask.
- Times: use the times their stats say work (weekday table from `stats`). With
  no data, pick sensible times for their audience's timezone and say they are a
  starting guess to test.
- Derivatives follow the anchor: the Short or Reel cut from the video goes out
  after the video, not before.

## 5. Write the plan file

Write `~/.claude/creator/plan.md`. Keep any notes above, but every post must be
one line in exactly this format (the calendar tool reads it):

```
2026-12-14 09:00 | youtube | video | Anchor title
2026-12-15 12:30 | linkedin | post | Lesson from the anchor
2026-12-16 18:00 | instagram | reel | 30-second version of the main point
```

Then build the calendar file:

```bash
python3 ../crew/bin/crew.py calendar ~/.claude/creator/plan.md
```

It writes `~/.claude/creator/plan.ics` with a reminder 30 minutes before each
post, in the profile timezone.

## 6. Hand over

Show the week as a table (day, time, platform, format, title, est. hours), then:

```
WEEK READY
anchor     title (platform)
pieces     N posts across N platforms
hours      N of N available
calendar   ~/.claude/creator/plan.ics (import it into your calendar app)
first job  what to make first, today
```

Ask: **"Lock this week in, or swap something?"**

Then point to the skills for each piece (`insta-reel`, `linkedin-post`,
`youtube-script`, `crew-everywhere`).

## Never

- plan more hours than the creator has
- copy last week's plan unchanged
- assume a timezone or posting days the profile does not give
