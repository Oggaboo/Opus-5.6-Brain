# Notes

Newest first. One dated line each: what was learned or decided, and why.

- 2026-12-29: Check a quoted figure against its original record. A widely repeated garden snail speed was about five times faster than any timed race, which changed the answer completely.
- 2026-12-29: Before rendering many videos, run every text-only check (sources, titles, openings, cue words) on all of them. It caught dozens of problems that would each have cost a render.
- 2026-12-29: A stillness check on finished video catches dead stretches, but slow camera drift fools it. Still look at a sheet of frames from every file.
- 2026-12-29: Map renders were slow because tiles downloaded one at a time. Fetch about four at once and write each cache file under a temporary name, then rename, so parallel jobs never read half a file.
- 2026-12-29: Background commands have a time limit. Run long work as a queue file with a stop file, so a new runner can take over without losing an item.
- 2026-12-29: After an API sign-in, read back which account you got before doing anything. Google's channel picker makes it easy to land on the wrong one.
- 2026-12-29: Right after a YouTube upload, tags and the made-for-kids flag can read back wrong for a few seconds. Read again before calling it a failure.
- 2026-12-29: Test a "best location" result on a second dataset. One population answer moved from China to India when rural people were counted, so it was dropped.
- 2026-12-26: When a video shows a counter beside narration, hold the number still on the exact spoken word and ramp quickly in between. Slow ramps make the screen disagree with the voice, and only a frame-by-frame look at the finished file shows it.
- 2026-12-26: Natural Earth's 10m Vatican polygon is about 50 times too small. Use an OpenStreetMap boundary for microstates.
- 2026-12-25: Cloud containers block WebSockets, so `edge-tts` can't run there. Kokoro (Apache-2.0, ONNX from Hugging Face) works offline and gives word timings; keep espeak-ng's data on a short path or it reports "not installed".
- 2026-12-25: `yt-dlp` flat extraction returned no view counts for channel Shorts tabs. Parse them from the page's `ytInitialData` instead, and never trust a table of zeros.
- 2026-12-25: Before picking a video topic, search it. The obvious ideas already had ten-plus near-identical uploads with tiny view counts; computing something original is harder to copy.
- 2026-12-23: Repo set up as a testing ground.
- 2026-12-23: Added `SHORTS_EDITING.md`. Lesson: when asked to look at work, review and take notes; do not start making things until asked.
