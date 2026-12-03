# Edit v1 (HyperFrames, D19)

Built with the open-source HyperFrames CLI (hyperframes@0.10.10, HeyGen) in the workspace; no HeyGen connector exists in this session. Composition source: `edit/build.py` (cut list -> index.html). Media lives on Ganesh's drive: `D:\Crucible\Live Project\AI Club\The Only Workshop\{clips,sound}`.

## Runtime
About 59s (Ganesh chose "keep everything" on 2026-12-03, over the 30-45s brief). Drivers: Dheeraj line 1 is 5.3s (script 3.3s), end VO 5.9s after tightening (script 4.5s), Veo lines run long.

## Cut list (film time)
| T | Shot | Source in-out | Notes |
|---|---|---|---|
| 0.00 | S01 | 0.60-4.20 | Varun answers; smile fades under Dheeraj's line |
| 3.60 | S01i | 1.0-4.35 | Caller-ID baked on the screen (tracked, ECC homography); slow push |
| 6.95 | S02 | 0.00-2.40 | "Kutte ka birthday?!" lands 0.2s after Dheeraj ends |
| 9.35 | RUN A | 0.70-5.70 | makeup artist, then venue manager |
| 14.35 | S05 | 4.30-6.30 | muted; AC SFX; desaturated to sit with the cool studio |
| 16.35 | RUN B1 (S06) | 0.00-3.60 | shehnai sting under, cut dead on the crunch |
| 19.95 | RUN B2 (S07) | 0.20-1.40 | "Bhai, kya hua?" + crunch SFX |
| 21.15 | RUN B1 (S08) | 3.60-5.80 | arm-waving; S09 audio L-cut in at 22.35 |
| 23.35 | S09 | 3.80-6.40 | "Main hoon na." groove drops at 24.49 |
| 26.00 | S10 | 2.5x speed | time-lapse |
| 29.17 | RUN C / S12b / RUN C | 1.0-3.2 / 1.6-3.2 / 4.6-6.4 | laptop chime in; spray SFX; SAANJH wordmark typeset |
| 34.77 | RUN D | 0.00-5.60 | "Paris?!" exchange |
| 40.37 | RUN E | 0.20-6.60 | 1.25x top punch-in hides burned subtitle + sparkle |
| 46.77 | RUN F (S17) | 1.80-3.40 | ring, Dheeraj line 17 (phone EQ) |
| 48.37 | S18 | 1.00-3.40 | silent reveal, bark SFX |
| 50.77 | RUN F (S19) | 5.90-7.60 | "Rehne de. Kutte ko wish kar dena." |
| 52.47 | End card | - | real logo PNG, product, facts, URL; VO; fade out at 58.6 |

## Generated vs asked: adjustments made
- Veo watermark and Gemini sparkle on every clip: 1.12x punch-in; 1.20x on B2 (AI badge); 1.25x top-anchored on RUN E and S01i; 1.27x top on RUN F (burned Devanagari subtitle).
- S11 "Dekh" was never generated (the file named S11 was RUN B2); the edit goes S10 time-skip -> laptop chime -> Paris.
- RUN F: Varun's mouth moves while "listening"; only the 1.8-3.4s stretch with a closed mouth is used under Dheeraj's line.
- Dheeraj lines: band-pass 280-3600 Hz + compression for a phone speaker.
- Levels: each Veo segment set to about -19 LUFS before the master; groove ducked to about -30 under dialogue; final loudness master to -14 LUFS / -1.5 dBTP (ffmpeg loudnorm, the one bake).
- Known leftovers: Apple-style logos on the crew's apple boxes in S01 (Veo invented them; small, background); S05 crew member is a different person from the S01 crew.

## v2 (2026-12-03, after Ganesh's v1 notes; D21)
61.0s, -14.2 LUFS, peak -1.2 dBFS. Changes from v1:
- Hook: Varun now says "Dheeraj sir, set ready hai!" (S01 v2); Dheeraj's line starts 0.15s after, on the phone shot; the caller-ID screen (ticking timer, re-tracked over 6s) stays up for his whole line; S02 v2 ridicule reaction follows.
- RUN A v2 ("AC bund"): split around the manager's walk-in, second half punched in 1.6x on him.
- S05 v2: realistic AC; indicator light off at 4.06s; louver does not close.
- RUN B1 v2: "is se achha Data Entry ka job kar leta"; S08 from its arm-waving tail.
- RUN D v2 and RUN E v2: one-breath "Bina actor ke Paris?!"; "kaala jaadu" lines.
- End VO v2 (Ganesh's pick, "Add" spelling).
Shot timings are in edit/build.py (v1 list kept in git history).

## v3 (2026-12-03, touch-ups; D22)
61.1s, -14.2 LUFS, peak -1.2 dBFS. Same cut as v2, plus an overlay layer (`edit/overlays.py`, stickers in `edit/stickers/`):
- Hinglish subtitles for every spoken line (DM Sans 800, black outline, key words in yellow); none on the end card or the Paris ad.
- 5.1-7.85: Bua chain stickers (Bua -> unka beta -> bete ka kutta -> "ka BIRTHDAY!!" cake + popper), each on Dheeraj's word.
- 11.7: "+Rs 15,000" red price tag swings in on "pandrah hazaar".
- 15.5-17.8: thermometer climbs 24 to 41 C as the AC dies; sweating-face sticker.
- 20.15-22.25: Excel daydream thought bubble (data_entry_job.xlsx filling in, chai, "AC chalu").
- 28.15-30.95: "6 ghante baad..." label with a clock sticker on the time-lapse.
Stickers: Noto Color Emoji (SIL Open Font Licence) cut out with white die-cut borders.

## v4 (2026-12-03, after the professor's review of v3; D23)
Source: edit/build.py + edit/overlays.py (v3 kept in git history). Runtime 48.2s, -14.2 LUFS, TP -1.3 dBFS.

| T | Shot | Notes |
|---|---|---|
| 0.00-2.50 | S01 v2 (logos inpainted, tools/mask_red.py) | J-cut: Dheeraj's "Bro" lands at 2.31 |
| 2.50-7.20 | S01i caller-ID | New ElevenLabs line 1 "Bro... shoot cancel. Meri bua ke bete ke kutte ka birthday hai."; Bua chain stickers re-timed to its words |
| 7.20-9.00 | Shot A | Deadpan "Kutte ka... birthday?"; 1.25x punch hides Veo's burned-in subtitle |
| 9.00-13.38 | RUN A v2 (makeup, then manager punch-in) | Gap closed; manager in 0.13s after the makeup artist; +Rs 15,000 tag kept |
| 13.38-14.68 | S05 | AC cut to 1.3s; new relay clunk; thermometer compressed |
| 14.68-18.00 | RUN B1 v2 from "Is se achha" | Excel bubble kept; shehnai stops on Sunny's first word |
| 18.00-19.30 | Shot B | L-cut: "Tension mat le" starts at 17.00 over Varun's slump |
| 19.30-22.47 | S10 timelapse | Groove only here (starts 0.2s after "Main hoon na"), stops on click + chime; 2-frame gold flash |
| 22.47-27.07 | Paris (RUN C / S12b / RUN C) | New ElevenLabs luxury stem, spray, SAANJH |
| 27.07-33.55 | Shot C, then Shot D (1.32x cut-in on Sunny) | Laptop logo removed; smash cut from Paris to silence; groove at 0.06 under the brand line |
| 33.40-37.10 | Ring J-cut into S18 | RUN F landscape shot dropped; new line 17 "Bro... cake cut gaya. Aa jaun?"; bark; no music |
| 37.10-39.80 | Shot E | "Rehne de. Kutte ko wish kar dena." spoken; hang-up tone |
| 39.80-48.20 | End card | New VO "Shoot cancel ho sakta hai. Add nahi. AI Add Creation Live, har Sunday, The Only Workshop."; groove under it |

Removed: RUN B2 (kya hua + chips), S09, RUN D, RUN E, RUN F, chip crunch. Subtitles re-written to the new audio; style unchanged.
Open: Shot C/D words not transcribed (lines inferred from mouth timing and the prompts); Ganesh to confirm by ear. Paris music take B not checked for vocals by ear.
