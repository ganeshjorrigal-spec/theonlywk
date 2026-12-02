# Gemini prompt 01: Reference brand film study

Use in Gemini (2.5 Pro or newer) with the two film links pasted in, or the video files uploaded if they are not on YouTube. Save Gemini's full answer as markdown to `docs/archive/YYYY-MM-DD_gemini-reference-film-study.md`.

---

```
You are a senior film director, editor and creative strategist. I am going to produce a NEW 30 to 45 second, 16:9 brand film for a different event from the same brand, using AI video generation (Google Veo 3.1 for video, ElevenLabs for voice and sound effects). I need to match the PRODUCTION QUALITY of the two films below, not copy their ideas.

Watch both films fully, with sound, frame by frame where needed:
- FILM A: [PASTE LINK 1]
- FILM B: [PASTE LINK 2]

Brand: The Only Workshop ("India's School of Applied AI"), founded by Piyush Kukreja.

Your job is to reverse-engineer each film into measured, reproducible detail so another team could rebuild something of the same quality without seeing the originals. Be precise: give timecodes (mm:ss.s), counts and durations. If you are unsure of something, say "uncertain" rather than guessing. Do not summarise vaguely ("cinematic", "engaging") without saying exactly what creates that effect.

Return the answer in Markdown with exactly these sections, for EACH film separately (Film A, then Film B):

1. SNAPSHOT
   Runtime, aspect ratio, language(s), whether it looks AI-generated, live-action or mixed, one-sentence logline, the single idea in one line, target viewer you infer, the emotion it leaves you with.

2. STRUCTURE AND STORY
   Storytelling framework used (e.g. problem-solution, before-after-bridge, hero's journey, montage, myth-truth). Then a beat table with timecodes for: hook, set-up, tension, escalation, breaking point, turn, brand reveal, offer, CTA. Mark any beat that is absent.

3. SHOT-BY-SHOT TABLE
   One row per shot with columns:
   # | in-out timecode | duration (s) | shot size (ECU/CU/MCU/MS/WS/EWS) | camera angle | apparent lens (wide/normal/tele) | camera movement (static/dolly/pan/handheld/drone/zoom, with direction and speed) | subject and action | character(s) on screen | wardrobe | props | location/set | lighting (key direction, hardness, practicals, time of day) | colour palette | depth of field | on-screen text (verbatim) | dialogue/VO (verbatim, with speaker) | music at this moment | SFX | transition OUT of the shot (cut/match cut/whip/dissolve/J-cut/L-cut etc.) | VFX or compositing | the purpose of the shot in the story

4. HOOK ANALYSIS (first 3 seconds)
   Separately describe the visual hook, the audio hook (sound, silence, music hit) and the verbal/text hook. What open question does it create? When and where is it paid off?

5. PACING AND EDIT METRICS
   Total number of cuts, average shot length, shortest and longest shot (and why the longest is long), cuts per 10 seconds for each third of the film, where the edit speeds up or slows down, use of J-cuts and L-cuts, match cuts, speed ramps.

6. CHARACTERS AND PERFORMANCE
   For each character: role in the story, apparent age, look, wardrobe, expression range, acting style (naturalistic, heightened, comic), eyeline (to camera or in-world), how many shots they appear in, and how consistent their face looks across shots.

7. LOOK AND CINEMATOGRAPHY
   Colour grade (warm/cool, contrast, saturation, skin tone handling), lighting style, framing rules (centred, rule of thirds, negative space), camera language, texture (grain, sharpness, halation), recurring visual motifs.

8. SOUND DESIGN AND AUDIO DYNAMICS
   Music: genre, tempo (BPM estimate), instrumentation, where it builds, drops or stops. Voice: VO vs dialogue, gender, age, accent, pace (words per minute), tone. SFX list with timecodes. Silences and their length. The loudness arc across the film (quiet, build, peak, release). How music and VO are balanced (ducking).

9. TYPOGRAPHY, BRANDING AND CTA
   Fonts (style, weight, case), text animation, placement, how long each text stays on screen, when the brand name/logo first appears, the end card layout verbatim, the CTA wording and how long it is held.

10. TRANSITIONS AND VFX
    Every transition type with timecode; every VFX element (screen inserts, UI overlays, particles, morphs, compositing, generated imagery) with how it seems to be made.

11. AI-GENERATION CRAFT (if any AI footage is used)
    Which shots look AI-generated and why; how they hide AI weaknesses (short shots, motion blur, framing away from hands, cutting before morphing); character consistency techniques; any visible artefacts. Estimate how each shot could be prompted (one-line prompt sketch per AI shot).

12. WHAT MAKES IT PREMIUM
    The 8 to 12 specific, reproducible decisions that most create its quality. Each must be concrete and measurable (e.g. "no shot longer than 2.5s until the reveal", "every face lit with a soft key from camera left").

13. DO-NOT-COPY LIST
    Everything distinctive to this film that a new film must NOT reuse: its concept, its characters and their looks, its lines and taglines, signature scenes, its specific visual metaphors and its music cue. Be thorough; this list protects originality.

After both films, add:

14. CROSS-FILM SYNTHESIS: THE BRAND'S QUALITY BAR
    a) What is consistent across both films (the brand's production signature): structure, pacing range, look, sound, typography, end card, tone of voice.
    b) A one-page "quality bar spec" written as rules a new film must meet (numbers wherever possible: runtime, cut rate, shot length range, loudness feel, text hold times, brand reveal timing).
    c) The production detail checklist: list every attribute a creative team must specify per shot to reach this quality in AI video generation (for example framing, lens, movement, lighting, wardrobe, props, performance, dialogue, SFX, transition, continuity notes). Mark which ones the two films prove are essential.
    d) What the brand's films have NOT done yet (gaps in formats, audiences, emotions, story types) that a new film could own while still feeling on-brand.

Rules:
- Quote dialogue and on-screen text verbatim, but keep each quote under 15 words.
- Do not invent details you cannot see or hear; write "not visible" or "uncertain".
- Be exhaustive in tables; be concise in prose.
```
