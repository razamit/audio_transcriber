# Zipformer2 for Hebrew is not used: what would have to change, and when to look again

Status: OPEN · Priority: LOW · Type: possible feature, not now (decision row 10) · Cost: a new engine, and building lines from words

> From the comparison of 2026-12-31 (see `docs/PROGRESS.md`). The model is
> `ivrit-ai/zipformer2-66m-streaming-he`, revision `ee769a2a`, int8 files, run
> with sherpa-onnx 2.0.4.

## Symptom
The model is a 72 MB download and about 10 times faster than Whisper on an
Apple M5 Pro, but it makes more word errors on every Hebrew set tested.

## Evidence
- Scores, speed and memory: the 2026-12-31 progress entry.
- It gives start times for word pieces, but no lines. Speaker labels go on
  whole lines (`diarization.label_segments`), so the engine would have to build
  them first. Labelling was not run with it.
- It writes punctuation, with fewer sentence ends than Whisper.
- Its page says that English words inside Hebrew come out badly, and that
  numbers come out as words or digits without a rule.
- The license is CC BY 4.0, so the makers have to be named.
- It installed from PyPI on the Mac without a build step. Windows and Linux
  were not tried.

- A further training of it, `ttv20/zipformer2-he-personal-v7` (General 20/90),
  was measured the same day: better on read sentences (14.67 against 15.82 on
  the clean ones), level on broadcast clips, still behind Whisper on every set.
  Its page allows non-commercial research only, so this tool could not offer it.
  It takes short clips, so long files have to be cut at pauses first.

## Why it matters
As with TinyASR, the case for it is a computer without a usable GPU, where
Whisper is slowest. Its speed there was not measured.

## Scope to decide
- Leave it, and look again when a more accurate version is published
  OR
- Compare it with TinyASR for a "fast draft" option for Hebrew
  (`tinyasr-as-another-engine.md`), measured on a Windows laptop CPU and on
  phone calls before anything is built.
