# Milestones (the ratchet)

Status values: NOT STARTED, IN PROGRESS, READY FOR REVIEW, DONE (Ganesh only), CUT (with reason).
Items leave only as DONE after review or CUT with a reason.

The order runs from understanding, to strategy, to idea, to words, to design, to making, to finishing. Each layer narrows the next: no shot is designed before the script is locked, and no script is written before the concept is chosen.

---

## M0 Project setup
Status: READY FOR REVIEW
- [x] Repo memory files created (CLAUDE.md, CHARTER, MILESTONES, STATE, DECISIONS, SCRATCHPAD, log, folders)
- [x] Gemini prompts written: reference-film study, deep research
Acceptance: files exist and are pushed; prompts are in `docs/prompts/`.
Reviewed by: —

## M1 Discover (inputs, mostly outsourced to Gemini)
Status: IN PROGRESS (M1.3 Film A distilled; Film B and M1.4 pending)
- M1.1 Brand understanding: The Only Workshop, its voice, visual identity, proof points
- M1.2 Product understanding: Summit 2.0 offer, format, outcomes, CTA
- M1.3 Reference film study (Gemini prompt 01): shot-by-shot breakdown + quality bar spec + do-not-copy list
- M1.4 Market and audience research (Gemini prompt 02): audience pains, category clichés, competitor films, gaps
Acceptance: Gemini outputs saved raw in `docs/archive/`; distilled into warm notes under `docs/research/{brand,reference-films,market,audience}/`; a one-page `docs/research/quality-bar.md` exists.
Reviewed by: —

## M2 Strategy
Status: NOT STARTED
- M2.1 ICP and awareness stage (who, their week, what they believe)
- M2.2 Core insight and tension (CTD: context, tension, direction)
- M2.3 Positioning (for whom, against what alternative, why us)
- M2.4 USPs and proof list (only provable claims)
- M2.5 Message hierarchy (one idea, supporting messages, offer, CTA)
Acceptance: `docs/film-bible/01-strategy.md` fits on one page; every claim has a source.
Reviewed by: —

## M3 Concept
Status: READY FOR REVIEW (v2 approved in chat; strategy section inside 02-concept.md; originality PASS vs Film A)
- M3.1 Three concepts with varied format and framework (idea, format, framework, why it works, why it might fail)
- M3.2 Originality check against the reference films
- M3.3 Concept chosen and logged in DECISIONS.md
- M3.4 Address mode (in-world or direct) decided
Acceptance: `docs/film-bible/02-concept.md`; chosen concept logged.
Reviewed by: —

## M4 Hook and script
Status: READY FOR REVIEW (03-script.md locked; end-card line open to research tweak)
- M4.1 Hook menu: five types, each with verbal, visual and audio layers; one chosen
- M4.2 Three script versions (copywriter), scored (script-evaluation), one locked
- M4.3 Timed script: beats (hook, set-up, tension, escalation, breaking point, turn, brand, offer, CTA) with seconds and word budget
Acceptance: `docs/film-bible/03-script.md` locked; runtime 30 to 45s.
Reviewed by: —

## M5 Film design (pre-production bible)
Status: IN PROGRESS (cast, look, sound, legal in 02-concept.md; assets in docs/prompts/flow/00-assets.md)
- M5.1 Shot list / screenplay (screenwriter): every shot with duration, framing, lens, movement, action
- M5.2 Storyboard / animatic for sign-off
- M5.3 Characters: original casting briefs + character sheets, wardrobe
- M5.4 Locations, sets and props
- M5.5 Look: aspect, framing rules, lighting, colour palette and grade
- M5.6 Voice: casting for VO and dialogue, language and accent
- M5.7 Sound design: music direction, SFX, audio dynamics (loudness arc, silences, drops)
- M5.8 Transitions and VFX plan, including the Flow cut-chaining plan (last frame to first frame)
- M5.9 Typography, supers and end card
- M5.10 Reference look board (quality cues only, nothing copied)
Acceptance: `docs/film-bible/04-design.md` + `05-shot-list.md`; every shot maps to a Flow prompt slot.
Reviewed by: —

## M6 Production
Status: IN PROGRESS (M6.2 shot prompts written: docs/prompts/flow/01-shots.md; generation not started)
- M6.1 Base assets in Flow (character sheets, location plates, product/brand elements)
- M6.2 Per-shot Veo prompts written and stored in `docs/prompts/flow/`
- M6.3 Generations with QC per shot (face, continuity, artefacts)
- M6.4 Voice and SFX in ElevenLabs
Acceptance: every shot has an approved take; prompts used are stored.
Reviewed by: —

## M7 Post-production
Status: IN PROGRESS (v1 rendered 2026-12-03; awaiting Ganesh's notes)
- M7.1 Assembly and pacing
- M7.2 Transitions and VFX
- M7.3 Sound mix (about -14 LUFS), music, SFX
- M7.4 Colour match and grade
- M7.5 Titles, supers, end card with real logo and correct CTA
- M7.6 Delivery QC + final originality check
Acceptance: exported master; QC checklist passed in the log.
Reviewed by: —

## M8 Submission
Status: NOT STARTED
- M8.1 Film + short rationale (strategy to execution) packaged
Acceptance: submitted; outcome logged.
Reviewed by: —
