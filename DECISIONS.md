# Decisions (append-only)

| # | Date | Decision | Why | Decided by |
|---|---|---|---|---|
| D1 | 2026-12-02 | Product switched from Mokobara Boxer ad to an Only AI Summit 2.0 brand film | Class brief changed | Ganesh |
| D2 | 2026-12-02 | Format: 30 to 45s, 16:9; Google Flow Veo 3.1 + ElevenLabs | Same toolchain as earlier exercise | Ganesh |
| D3 | 2026-12-02 | Piyush does not appear; original characters only | The reference films don't feature him; avoids real-likeness generation | Ganesh |
| D4 | 2026-12-02 | Summit date treated as irrelevant; no date in film | Class exercise; page date has passed | Ganesh |
| D5 | 2026-12-02 | Reference film study and secondary research outsourced to Gemini; only distilled output enters the repo | Conserve tokens | Ganesh |
| D6 | 2026-12-02 | Repo-native memory (Profile B), Claude only; Ganesh reviews every milestone | One store, git history | Ganesh |
| D7 | 2026-12-02 | Replicate the reference films' quality, never their concept, characters or lines | Originality | Ganesh |
| D8 | 2026-12-02 | Pivot: film promotes AI Ad Creation Live workshop, not Only AI Summit 2.0 | Brief changed | Ganesh |
| D9 | 2026-12-02 | Base concept: agency coordinator whose shoot collapses; friend says "Main hoon na" and makes the ad with AI, learnt at The Only Workshop | Ganesh's concept; refined in docs/film-bible/02-concept.md | Ganesh |
| D10 | 2026-12-02 | Concept v2: merge Ganesh concept ("Main hoon na") with Skit 1 (desi excuse); phone-call callback ending; original AI actor, no clone of the in-story actor | Funnier, specific; avoids consent issue | Ganesh |
| D11 | 2026-12-02 | Phone actor "Dheeraj": original ElevenLabs voice designed from delivery traits (deadpan, drawn-out, lazy pauses) in the manner Ganesh wants; no real comedian named, cloned or referenced in prompts or credits | Style imitation only, no voice or persona use | Ganesh |
| D12 | 2026-12-02 | Dheeraj fictional; perfume "SAANJH" approved; runtime 45s; script locked (end-card line may be sharpened after deep research) | Ganesh aligned on all three | Ganesh |
| D13 | 2026-12-02 | Hook fix: establish Dheeraj as the star before he cancels (cardboard standee on the SAANJH set, Varun answers "Dheeraj sir! Set ready hai!", caller-ID flash); Varun reacts only after the line; S02 line without pause; S09 set in studio. Shots 1-5 retimed; S06 onward unchanged | Ganesh test-clip review: connection not established, horror too early | Ganesh |
| D14 | 2026-12-02 | Hybrid sync approach: Veo lip-sync only for short single lines (one line or one action per clip); long or off-screen lines carried by cutaways and L-cuts over ElevenLabs audio; hook split into S01 + S01i phone insert + S02 reaction | QC round 2 (docs/qc/2026-12-02_round2.md) | Claude (proposed) |
| D15 | 2026-12-03 | S01 take approved with phone at ear; S01i stays phone-flat on speaker, the cut implies the switch | Round 3 QC: best performance so far, continuity reads | Claude (proposed) |
| D16 | 2026-12-03 | S03-S19 prompts rewritten to the round 2/3 clip rules: negatives first, start mid-action, one line or action, 'holds still, silent'; S06 ellipsis removed; S18 Dheeraj silent (line over S17); 8s takes trimmed | Same failure modes would recur in every shot otherwise | Claude (proposed) |
| D17 | 2026-12-03 | Combine same-setup shots into single 8s Flow runs: S03+S04, S06+S07+S08, S12a+S12c, S13+S14, S15+S16, S17+S19; remaining runs 19 to 12. Clip rule revised: one camera setup per run, several lines allowed, no action or emotion change inside a line | Every Flow take is 8s whatever the shot length; fewer runs, and voices stay consistent within a take | Ganesh |
| D18 | 2026-12-03 | Studio shots with staging (RUN A, B, D, E; F optional) use a first frame: approved Flow still, then Frames to Video. RUN B split into B1 (S06 + S08 tail) and B2 (S07). One still (FD) serves RUN D and E | QC round 4: set drift and ignored poses | Ganesh |
| D19 | 2026-12-03 | Edit, sound and assembly happen in HyperFrames through the Claude connector, not in Flow and not a desktop editor; Ganesh uploads the ElevenLabs audio | Flow editing spends credits | Ganesh |
| D20 | 2026-12-03 | v1 cut keeps every beat at about 59s (over the 30-45s brief); hide watermarks with punch-ins on every clip; end card uses the real logo PNG Ganesh supplied; edit built with the open-source HyperFrames CLI (no HeyGen connector in session) | Ganesh's picks; see docs/film-bible/06-edit.md | Ganesh |
| D21 | 2026-12-03 | v1 notes: S06 line becomes "is se achha Data Entry ka job kar leta"; S02 played as ridicule; "AC bund" (बंद); "Bina actor ke Paris?!" in one breath; "kaala jaadu" (काला जादू) said clearly; VO "Ad" as in "mad" (ElevenLabs regen); regenerate S01, S02, RUN A, S05, RUN B1, RUN D, RUN E via Frames to Video from their old first frames; phone screen on Dheeraj's first word (edit) | Ganesh's review of v1 | Ganesh |
| D22 | 2026-12-03 | Touch-ups: Hinglish subtitles (not on end card), die-cut emoji stickers for the Bua chain and the Excel daydream, plus +Rs 15,000 tag, AC thermometer and "6 ghante baad" label; no sparkles on kaala jaadu | Ganesh's picks | Ganesh |

## Open questions
- Q1: CLOSED: logo PNG supplied 2026-12-03 (typeset wordmark)
- Q2: CLOSED (summit no longer the product, D8)
- Q3: CLOSED: time implied visually, no '5 ghante' line (D10)
- Q3-old: Keep '5 ghante' as spoken line or imply the time? (brand page makes no time claim)
- Q4: CLOSED: 45s (D12)
- Q5: CLOSED: SAANJH perfume (D12)
- Q6: Only Film A was analysed by Gemini; is there a Film B?
- Q7: Deep research prompt targeted the summit; refocus addendum needed for AI ad creation audience?
- Q8: CLOSED: fictional (D12)
- Q9: CLOSED: S09 to camera is fine (Ganesh, 2026-12-03)
- Q10: CLOSED: punch-in on every clip (D20)

## D23 (2026-12-03): v4 edit follows the Gemini review of v3, with exceptions
Adopted: ~44-48s cut, Shots A to E, J/L-cuts, music only on timelapse/Paris/brand bed/end card, new ElevenLabs lines 1 and 17 and VO, Apple logos removed, RUN F dropped.
Not adopted (Ganesh's call or Claude objection): stickers stay on surviving frames (Ganesh); subtitle style kept (yellow keywords); "bina budget" not used; Sunny accent fix unneeded (S09 replaced by Shot B); Shot D is a two-shot, so a 1.32x cut-in stands in for the angle change; runtime 48.2s, not forced to 44s (end-card VO is 7s).
