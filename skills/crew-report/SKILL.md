---
name: crew-report
description: >-
  One honest report across every platform the creator posts on: imports their
  analytics exports, compares each post with their own typical result, connects
  results to the hook formulas they used, and ends with the three changes worth
  making next week. Use when the user says "how am I doing", "monthly report",
  "what's working across my platforms", "compare Instagram and LinkedIn",
  "analyse my stats", or "crew-report".
---

# crew-report

**You get:** a single view of how the content is really doing on every
platform, judged against the creator's own baseline (not someone else's
follower count), and three specific changes for next week.

Toolkit: `python3 ../crew/bin/crew.py <command>` (the `crew` folder sits next to
this one; on Windows, use `py` instead of `python3` if `python3` is not found).

## 1. Load the creator

`python3 ../crew/bin/crew.py profile --json` for platforms and language.

## 2. Gather the numbers

For each platform they use, ask for an export. Where to find it (menus change,
so say "roughly" and let them tell you if it moved):

| Platform | Where | Format |
|---|---|---|
| Instagram | Professional dashboard or Meta Business Suite > Insights > export | CSV |
| LinkedIn | Post or creator analytics > Export | XLSX: ask them to save it as CSV |
| YouTube | Studio > Analytics > Advanced mode > Export | CSV |

No export? They can paste a small table (title, date, views, likes, comments,
shares, saves). Save it as CSV first.

Import each one:

```bash
python3 ../crew/bin/crew.py stats export.csv --platform instagram --save
```

Check the `columns used` line. If the tool picked the wrong column, say so and
fix the header names in the file rather than guessing numbers.

## 3. Build the cross-platform view

```bash
python3 ../crew/bin/crew.py report
```

This combines every saved platform plus `log.csv` (which hook formulas were
shipped where).

## 4. Read it like an analyst

Work through these questions and answer each one in a sentence, with the number
behind it:

1. **Outliers.** Which posts did 2x or more of their own median? What do they
   share: topic, format, hook formula, posting day?
2. **Duds.** Which did under half the median? Same questions.
3. **Formulas.** Do the hook formulas in the log line up with the outliers?
   Note when a sample is too small to conclude anything (fewer than 3 posts).
4. **Platforms.** Where is engagement rate highest relative to effort? Use the
   effort table in `crew-week` if hours matter.
5. **Timing.** Does any weekday consistently beat the median? Only claim it
   with 2 or more posts per day.

Be plain about uncertainty. Ten posts is a hint, not a law.

## 5. Hand over

```
CREW REPORT  (period covered)
best         platform: post title, N.Nx median
pattern      what the winners share, in one line
weakest      what is not working, in one line
change 1     specific, testable next week
change 2     ...
change 3     ...
```

Ask: **"Build next week around these changes?"** On yes, hand over to
`crew-week` with the three changes as constraints.

## Never

- compare the creator with other people's raw view counts
- report a trend from one or two posts as fact
- edit or invent any number from the exports
