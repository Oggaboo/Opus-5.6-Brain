# Analysed like chess: starting plan

Short vertical videos that treat a two-person argument from a film as a chess game: each line is a
move, graded brilliant to blunder, with an eval bar. Written 2026-12-25. Status: one private test made (see Test 1), nothing posted.

## The test
Can this format hold viewers using footage we are allowed to use? Six videos, then decide.

## Main decisions
1. **Start with old films that are public domain in the US**, not modern TV. This avoids the biggest
   strike risk and looks different from existing channels. The cost: fewer viewers will know the scenes.
2. **Have our own angle.** "Analysed like Chess" playlists already exist for Dexter and Better Call Saul,
   and a channel called Chess by Scene does something similar. Use the phrase as the format, not the channel name.
3. **Use a real human voice if possible.** It is free and feels less mass-produced.
4. **8 moves, 65-85 seconds.** Shorter than the skill's 85-110s, but over the one minute TikTok reportedly
   needs for its rewards programme.

## First scenes
Scene choices are from memory. Check each against the footage before scripting.

| # | Matchup | Film | Why |
|---|---|---|---|
| 1 | Hildy vs Walter, his office | His Girl Friday (1940) | Usable now; fast argument; the pilot |
| 2 | Dracula vs Van Helsing | Dracula (1931) | Best known; US public domain on 1 Jan 2027, so post that week |
| 3 | Walter vs Bruce, lunch | His Girl Friday (1940) | Comedy: one player doesn't know he's playing |
| 4 | Henry vs his doubters, the lab | Frankenstein (1931) | Also US public domain on 1 Jan 2027 |
| 5 | Spade vs Gutman | The Maltese Falcon (1931) | Classic negotiation; confirm its status first |
| 6 | Rematch of whichever did best | - | Tests whether the result repeats |

Rights limits:
- Public domain here means **in the US**. Other countries can differ, and the platforms are global.
- Use the original film, not a restored release, added score or modern subtitles.
- Automated copyright claims can still happen. Keep a note of each source.

## Steps
1. **Set-up (person):** pick a name, open YouTube and TikTok accounts, choose the voice.
2. **Pre-production (Claude):** get the footage, transcribe it, choose the moves, write scripts and configs for videos 1-5.
3. **Pilot:** preview with no voice, fix, record 9 short lines (hook + 8 moves), render, watch once with sound.
4. **Post (person):** pilot first, Dracula from 1 Jan, then about two a week. Claude never posts.
5. **Review after each:** change one thing at a time, starting with the hook.

## How we judge it
Record at 7 days: views, % who stayed past the start, average % watched, comments arguing with a grade.
- **Continue** if retention is rising, or one video clearly beats the others and its follow-up holds up.
- **Change the footage** if people stay but few are shown it.
- **Stop** if most swipe away in all six despite new hooks.

These are judgement calls, not published benchmarks.

## Monetisation risk
YouTube allows clips "for a critical review" but not clips with "little or no narrative". It also lists content that
"looks like it's made with a template" as a problem, which this format does by nature. So each video needs real
analysis: say why a line worked, not just what happened. Monetisation can be removed from a whole channel.

## Tool check
The skill came from an outside zip. Read in full where it runs commands: it only calls ffmpeg, with no network
access, hidden text or adverts found. Its demo rendered correctly at 1080x1920 (54s of video in about a minute).

Fix or watch:
- The picture froze for 1-2s in three places when narration outlasted the footage, with no warning.
- Loudness came out at -16.5 LUFS, not the promised -14.
- Text sits very near the top and bottom edges, where app buttons probably cover it. Check on a phone.
- `@yourchannel` is the default watermark. Replace it before rendering.

The skill's files are **not in this repo**: it is public and the zip has no licence for its code.
Attach the zip again in a new session, or keep it in a private repo.

## Test 1: a film chase scene (2026-12-25)
75s, 8 moves, about 95 words, temporary AI voice. A technical test only: modern studio footage, so not one to post by default.

What we learned:
- **Action scenes can work** if the script finds one hidden idea. Here: the "loser" was only ever the decoy.
- **Frame every shot by hand.** Wide film cropped to vertical loses heads if the crop stays in the centre.
- **Ask for 1080p or better.** 960x540 with black bars had to be enlarged about 2x and looks soft.
- **Use a 4:3 picture window**, not the skill's near-square one. It keeps more of the shot and leaves room for app buttons.
- **Don't show the final explanation in the opening.** Show the result, hide the reason.
- **Reuse a line that turns ironic** as the ending ("You're not a match for him").
- Reaction shots can come from elsewhere in the scene, which avoids frozen frames.
- Keep badges off faces, and check the finished video every half second.

## Sources
- YouTube monetisation policy: https://support.google.com/youtube/answer/1311392
- 1931 films: https://publicdomainreview.org/features/entering-the-public-domain/2027/
- His Girl Friday: https://en.wikipedia.org/wiki/His_Girl_Friday
- TikTok rewards (third party, check in the app): https://ttcalculator.net/learn/creator-rewards-program/
- Similar channel: https://www.youtube.com/@chessbyscene
