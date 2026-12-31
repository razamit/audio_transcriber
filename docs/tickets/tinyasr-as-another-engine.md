# TinyASR is not used: what would have to change, and when to look again

Status: OPEN · Priority: LOW · Type: possible feature, not now (decision row 8) · Cost: a new engine plus packaging for three systems

> From the comparison of 2026-12-31 (see `docs/PROGRESS.md`). TinyASR is the
> small speech model published by Telegram, tested at commit `c2e03f2`.

## Symptom
TinyASR is a 32 to 38 MB download per language pack, against 1.6 to 3 GB for
Whisper here. It makes more word errors than the Whisper models this tool uses
on every set tested. In Hebrew it is about 8 times faster on an Apple M5
Pro; in English it is about as fast as Whisper turbo there.

## Evidence
- Scores, speed and memory: the 2026-12-31 progress entry.
- It gives a time for every word, but no short lines. The paragraphs our test
  runner built from its output were 22 to 43 seconds long (median per
  recording), where Whisper's lines are 3 to 4 seconds. Speaker labels go on
  whole lines (`diarization.label_segments`), so the engine would have to build
  lines from the words first. Labelling was not run with it.
- No confidence value per word.
- No ready native program, and no official Python package. The packages on
  PyPI and crates.io were GPL when checked. Windows and Linux were not tried.
- The license went from GPL-3.0 to Apache-2.0 on 2026-12-29. Whether the
  outside contributors agreed is an open question (their issue #143).
- Open reports of lost words when transcribing a file: their issues #91, #107.

## Why it matters
The case for it is a computer without a usable GPU, where Whisper is slowest:
the README measures 4.4 to 6.2 times realtime on a fast desktop CPU. How fast
TinyASR is on such a computer was not measured.

## Scope to decide
- Leave it, and look again when there is an official package and issues #91,
  #107 and #143 are closed
  OR
- Plan a "fast draft" option for Hebrew: compare the routes first (own native
  builds, the WebAssembly build, a third-party package), and measure it on a
  Windows laptop CPU before building anything.
