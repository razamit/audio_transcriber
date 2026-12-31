# Whisper leaves out speech that is much quieter than the rest of the recording

Status: OPEN · Priority: MEDIUM · Type: defect in how the audio is prepared · Cost: small for the recommended fix (one ffmpeg filter in `audio_decoding.py`, and the MLX engine handed samples instead of a path)

> Found on 2026-12-31 while looking into the artificial Hebrew hour of the
> TinyASR comparison (see `docs/PROGRESS.md`). Public audio only, one Mac
> (Apple M5 Pro). Nothing in the tool has changed yet.

## Symptom
Whole sentences are missing from the transcript, with no warning, when they
are about 30 dB or more quieter than the loud parts of the same file.

## Evidence
- **The hour.** 365 read sentences (FLEURS) joined into one file: 108 lost
  completely. The recordings differ in level: 109 of them lie at -49 dB or
  lower (RMS, full scale), the typical other one at -17. 105 of the 108 lost
  ones are among those 109. In the first 60 sentences, the 21 quiet ones are
  exactly the 21 lost ones.
- **Level alone does it.** The same 60 sentences brought to one level: 1 lost
  of 21. The length of the gaps between sentences (0 to 2 s, silence or soft
  noise) made almost no difference: 18 to 21 lost.
- **How much quieter it takes.** Quiet part turned down against the rest:

| Quieter by | 21 quiet sentences, lost | Hebrew interview, every second 10 s turned down, words kept there |
|---|---|---|
| 0 dB | 1 | 100% |
| 10 dB | not run | 100% |
| 20 dB | 1 | 99% |
| 30 dB | 16 | 91% |
| 40 dB | 21 | 35% |
| 50 dB | not run | 6% |

- **English too.** 10 minutes of an Earnings-22 call, half of it turned down
  40 dB: 1,118 words against 1,362.
- **Why.** The words are already missing from the model's own output. The
  likely mechanism: Whisper's loader cuts off everything more than 80 dB below
  the loudest point of the whole file, so a quiet voice reaches the model
  mostly blank. No decoding setting repaired it (timestamps, silence and
  no-speech thresholds, previous text: 20 or 21 of 60 still lost).

## Why it matters
Two people at normal distances from one microphone usually differ by less than
this. At risk are a far or muffled speaker next to a close one, a call where
one side was recorded very low, and files joined from several recordings.
How often that happens in real recordings was not measured: no free, long
Hebrew recording with a correct text was found. The one real interview (5
minutes) lost nothing.

## Scope to decide
Nothing is built before Amit picks a route.

| Route | Lost, first 60 | Lost, whole hour | Cost and limits |
|---|---|---|---|
| Even out the level with ffmpeg (`dynaudnorm=f=250:g=9:m=100`) on the copy Whisper hears | 1 | 2 | 0.2 s for 10 minutes of audio. Interview with half turned down 40 dB: 99% of the words back. Also changes normal files a little: the interview 6 wrong words against 8, 125 clean clips 9.85% against 9.80%, English 349 against 340 differences from the reference. A minute of steady noise brought no invented words; music and voices in the background were not tried |
| Raise only the quiet stretches between silences | 2 | 4 | About 36% more time on the hour. Cuts only at digital silence, which a normal recording rarely has |
| Send each stretch between silences to Whisper alone | 0 | 0 | About 56% more time on the hour. Same limit |
| Only warn when parts are 30 dB quieter | no repair | no repair | Not built or measured |

With the first route both engines would still hear the same samples. The
speaker labels decode the file on their own and would not change; whether they
find a very quiet speaker was not tested. faster-whisper was not run.
