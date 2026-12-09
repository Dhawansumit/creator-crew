# Changelog

## 1.1.0 (2026-12)

- New `crew.py storyboard save`, and Creator Crew Video added to the hub marketplace.
- Tests now run on Windows, macOS and Linux on every push.
- Windows: skills fall back to `py` when `python3` is missing.
- New README visuals and a "Where it works" section.

## 1.0.0 (2026-12)

First release of Creator Crew.

- Shared creator profile (`/crew`) read by every Creator Crew pack, set up once.
- `crew.py` toolkit with 17 commands: profile, polish, check, hook, timing, preview, title, slides,
  trends, stats, report, calendar, log, cuts, chapters, shorts, retention.
- Polish keeps emoji joiner sequences and the joiners used by Indic and Arabic scripts.
- Any language via the profile, with per-request override.
- Weekly plans export to `.ics` calendar files with reminders.
- Carousels render to PNG (Instagram) and PDF (LinkedIn).
- Test suite: `python3 -m unittest discover tests`.
