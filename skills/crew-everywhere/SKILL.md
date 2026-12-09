---
name: crew-everywhere
description: >-
  Turns one idea into native posts for every platform the creator uses, in one
  go: an Instagram Reel script and caption, a LinkedIn post, a YouTube Short
  (or long-form outline), each with its own scored hook and platform checks,
  not one text pasted three times. Use when the user says "post this
  everywhere", "one idea for all my platforms", "cross-post", "turn this into
  content for Instagram, LinkedIn and YouTube", or "crew-everywhere".
---

# crew-everywhere

**You get:** one idea, adapted properly for each platform the creator uses,
with every version checked by the tools before you see it. Same story,
different shape: a Reel is spoken in 30 seconds, a LinkedIn post is read in
silence, a Short loops.

Toolkit: `python3 ../crew/bin/crew.py <command>` (the `crew` folder sits next to
this one; on Windows, use `py` instead of `python3` if `python3` is not found).

## 1. Load the creator

`python3 ../crew/bin/crew.py profile --json`. Use `platforms` to decide which
versions to make. No profile? Run the `crew` skill's setup first.

If the user names platforms in the request ("just LinkedIn and YouTube"), that
wins over the profile.

## 2. Find the core

Before writing anything, write the idea down as three lines and show them:

```
CORE
claim     the one thing this content says
proof     the real number, story or example behind it  ({{your number}} if missing)
takeaway  what the viewer can do differently tomorrow
```

If the proof line is empty, ask for it once. Every platform version reuses
this core; none of them invents a new fact.

## 3. Pick a hook per platform

Hooks are written per platform, because the opening is consumed differently:

| Platform | Opening | Check |
|---|---|---|
| Instagram Reel | spoken, 2 to 3 seconds, plus a 6-word screen line | `hook --platform reel` |
| YouTube Short | spoken, loops back to the start | `hook --platform short` |
| LinkedIn | read, must work before "see more" | `hook --platform linkedin` |
| YouTube long-form | first 10 to 15 seconds | `hook --platform youtube` |

Draft two options per platform from different formulas in
`../crew/data/hooks.json`, put each platform's options in its own file, score
them, and keep the winner. Different platforms may win with different formulas.
That is the point.

## 4. Build each version

Make only the versions for platforms in use:

- **Instagram:** Reel script with `[screen]` lines, then a caption. Run
  `timing --platform reel --target 30` and `preview --platform instagram`.
- **LinkedIn:** text post in short paragraphs, closing with one specific
  question. Run `preview --platform linkedin`. Suggest moving any link to the
  first comment.
- **YouTube Short:** 20 to 45 second script that loops. Run
  `timing --platform short --target 35`.
- **YouTube long-form** (only if asked): cold open, three section beats and a
  payoff, plus 3 title and thumbnail pairs checked with `title`.

If a platform's own skill is installed (`insta-reel`, `linkedin-post`,
`youtube-script`), follow its steps for that version. This skill coordinates;
it does not lower their bar.

## 5. Polish everything

Run `polish --report` then `check` on every version. Fix flagged structures by
hand. All versions must PASS before hand-over.

## 6. Hand over

Show each version under its own heading, ready to copy, then:

```
EVERYWHERE READY
core       the claim in one line
instagram  hook [formula] score | 31.2s | caption preview ok
linkedin   hook [formula] score | 1,180 chars | preview ok
youtube    hook [formula] score | Short 34.0s
human      all PASS
schedule   suggested days from your profile: ...
```

Suggest posting days from `posting_days` in the profile, staggered so the
platforms do not all go out in the same hour. Offer to add them to the week's
plan with `crew-week`.

Ask: **"Ship all of these, or change one?"**

On yes, log each version separately:

```bash
python3 ../crew/bin/crew.py log add --platform instagram --format reel --skill crew-everywhere --hook "..." --first-line "..."
```

## Want AI footage or the finished videos?

Offer two routes once the script is approved:

**Cinematic AI footage** (Higgsfield, Google Flow or Veo, Kling, Runway, or similar):
follow `../crew/data/shot-prompts.md`. Write one style block (look, light,
character), then one shot prompt per spoken line (9:16 for Reels and Shorts, 16:9 for YouTube), and the voice-over
text for ElevenLabs or another AI voice. If a video or voice tool is connected in
this session, offer to send the prompts after the user approves the shot list and
the cost; otherwise hand them over ready to paste. When the clips come back,
**Creator Crew Video** joins them with the voice-over and captions:
`python3 ../crew-video/video.py join shots/ --voice-file voiceover.mp3 --script script.txt --size short,wide`.

**Your own recording:** after filming, Creator Crew Video cuts the pauses and
retakes and adds captions (`video.py edit`).

For a simple captioned video with the built-in voice, save the script with
`python3 ../crew/bin/crew.py storyboard save script.txt` and say "make the video".
Creator Crew Video is a separate free install; if it is missing, say so.

## Never

- paste the same text on every platform
- add a fact on one platform that is not in the core
- post for the user
