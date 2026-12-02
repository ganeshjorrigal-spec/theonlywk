# Flow shot prompts: "Kutte Ka Birthday" (Veo 3.1)

## How to use
- **Clip rule (rounds 2-3, revised by D17):** one camera setup per run; several lines are fine in sequence when the speakers share the setup. Never put an action or an emotional change inside a line; if one is needed, put it between lines where a cutaway can hide it. Put "No captions, no subtitles, no on-screen text of any kind." as the FIRST sentence. End with "holds still, silent" so Veo does not ad-lib to fill 8 seconds.
- **Dialogue rule:** never put "…" inside a quoted line, because Veo turns it into a long pause. Say "in one continuous breath" and "within the first half second" when the line has to start immediately.
- **Model:** Veo 3.1 Fast for test takes, Veo 3.1 Quality for the approved final takes.
- **Mode:** **Ingredients to Video** with the listed ingredients from `00-assets.md`. For shot 10, use Frames to Video, as marked.
- **Length:** Flow returns 8s takes (rounds 2 and 3); generate at 8s and trim in the edit.
- **Voice check:** Veo invents a fresh voice per clip. After all takes are in, listen to Varun and Sunny across their shots; if a voice drifts, run that clip's audio through the ElevenLabs Voice Changer with the fallback voice (keeps timing, so sync holds).
- **Audio:** let Veo generate lip-synced dialogue for Varun and Sunny. Lines marked [ElevenLabs] are laid in during the edit, so ask Veo for ambience only on those shots.
- **Paste this style block at the end of every prompt:**
  `Photoreal Indian ad film, cinema camera, natural skin texture, consistent faces and wardrobe with the reference ingredients, no subtitles, no on-screen text, no logos, no watermark.`
- **QC each take for:** face matches the sheet, wardrobe matches, hands are right, no garbled text, the line is spoken correctly and in sync.

---

## Generation queue (D17 + D18)
Approved (see docs/qc): S01, S02, S09, S05, RUN C, S12b, RUN A, RUN B1, RUN B2, RUN D, RUN E (punch-in fix).
Left to generate:
1. S01i (regen, high angle; plain Ingredients to Video is fine, no people)
2. S10 time-skip (Frames to Video from an A8 still with Varun asleep and Sunny typing)
3. S11 (use a first frame: FD still with Varun asleep in the chair, or a new night still)
4. RUN F (S17+S19) from the FF still in 02-first-frames.md
5. S18 Dheeraj + dog (Ingredients to Video; check face vs the standee)

---

### S01 HOOK (ingredients: varun, standee, studio)
```
No captions, no subtitles, no on-screen text of any kind. Ultra-wide 14mm lens, low angle, static camera, wide-angle distortion. A white-cyclorama shoot studio set up for a luxury perfume ad: softboxes, a ring light, crew sitting still on apple boxes, and right behind the main subject a life-size cardboard standee of a curly-haired actor in a tuxedo holding a perfume bottle. A 30-year-old Indian man in a rust-orange overshirt and lanyard stands in the middle of the set holding his phone to his ear. At the very start he beams with excitement and says brightly in Hindi in one quick breath: "Dheeraj sir! Set ready hai!" Then he stays still, phone at his ear, listening silently with the smile still on his face, mouth closed. He does not speak again. The crew stays still. Audio: studio hum, his one line, then silence. [style block]
```
Round 3 take APPROVED: use 0.60-2.40s. Phone at ear here, on speaker in S01i; the cut implies the switch. The reaction is NOT in this clip; it happens in S02.

### S01i INSERT: the phone (ingredients: studio)
```
No captions, no subtitles, no on-screen text, no readable screen. High-angle close-up looking down at about 60 degrees onto a smartphone lying flat in a man's open palm, held at chest height in a white photo studio; a rust-orange overshirt sleeve at the edge of frame. The whole screen is in frame, facing the camera, lit and blank (plain dark grey glow, no icons, no text), thumb resting on the side of the phone, never on the screen. The hand trembles very slightly. Static camera. No face in frame. Audio: room tone only. [style block]
```
Round 3 take FAILED (side-on, screen invisible); regenerate with this prompt. Mute the clip's own audio. About 1.5s in the cut. Dheeraj's ElevenLabs line plays over S01's tail, then this insert, and his punchline lands on the head of S02 (L-cut). The caller-ID graphic ("DHEERAJ ⭐ calling") is composited on this insert.

### S02 (ingredients: varun, studio)
```
Close-up, 85mm, static. Only one person in frame, no foreground figures or shoulders. The man in the rust-orange overshirt is frozen in disbelief, eyes wide. Within the first half second he blurts in Hindi in ONE fast continuous breath, with no pause between the words, his voice cracking upward on the last word: "Kutte ka birthday?!" Behind him, softly out of focus: the white-cyclorama studio with a softbox and a ring light glowing, matching the wide shot; not a plain grey backdrop. [style block]
```
Generate at 8s and trim. No ellipsis in the line: an ellipsis ("…") in the quoted dialogue makes Veo insert a long pause.

### S03+S04 RUN A: crew demands. SUPERSEDED by FA + RUN A in 02-first-frames.md (round 4 fail: wrong room)
```
No captions, no subtitles, no on-screen text of any kind. Medium-wide shot, 35mm, static. Inside a white shoot studio. Foreground right: a 35-year-old Indian woman makeup artist in a black apron stands beside a large glowing ring light. Background left: a studio doorway where a sweaty 52-year-old Indian man with a grey moustache is already leaning in, holding up an AC remote. Within the first half second the woman in the black apron says flatly in Hindi, in one breath: "Sir, ring light ke pandrah hazaar extra lagenge." Immediately after, the man at the door shouts in Hindi: "Do baje ke baad AC band!" Then both hold still, silent. Only these two people speak. [style block]
```
Cut both lines from the same take, or punch in on each speaker. If one speaker fails, keep the good half and regenerate only that character as a single-line clip.

### S05 (ingredients: studio)
```
No captions, no subtitles, no on-screen text of any kind. Insert, static. A wall-mounted split AC unit in a shoot studio: its flap slowly swings shut and its indicator light goes off. In the foreground a crew member fans himself with a blank sheet of paper. No dialogue, no voices. Audio: room tone only. [style block]
```
Mute the clip; lay in the ElevenLabs AC-shutdown SFX.

### S06+S07+S08 RUN B: breaking point. SUPERSEDED by RUN B1 + B2 in 02-first-frames.md (round 4 fail: no kneel, Sunny silent)
```
No captions, no subtitles, no on-screen text of any kind. Wide shot, 24mm, low angle, very slow push-in to a medium shot. In the middle of the white cyclorama the man in the rust-orange overshirt is already on his knees with both arms thrown up toward the studio lights like a tragic Bollywood hero. Within the first half second he cries out in Hindi: "Bhagwan utha le mujhe," then one short dramatic beat, then: "isse achha Excel bhar leta." He stays frozen, arms up. A calm 30-year-old Indian man in a grey hoodie and round glasses steps into frame from the left holding an unbranded yellow chips packet, stops beside him and asks casually in Hindi, mouth full: "Bhai, kya hua?" The kneeling man then waves his arms frantically at the ring light and the air conditioner with one frustrated wordless groan. Then both hold still, silent. Idle crew stay still in the background. [style block]
```
Lay the spoof shehnai in the edit; cut it dead on the ElevenLabs chip crunch as Sunny arrives. L-cut Sunny's S09 line under the arm-waving. Punch in for the S08 beat if the push-in has not reached medium.

### S09 TURN (ingredients: sunny, studio)
```
No captions, no subtitles, no on-screen text of any kind. Close-up, 85mm, static. Background: the white-cyclorama shoot studio with a softbox, softly blurred. The calm man in the grey hoodie and round glasses holds an unbranded yellow chips packet still at chest height; his mouth is closed and he is not chewing. Within the first half second he says dryly in Hindi: "Tension kyun le raha hai?" then a one-beat pause, then slowly, with a small smirk: "Main hoon na." After the line he gives a tiny confident nod and holds still, silent. He does not eat during the line. [style block]
```
Round 3 take APPROVED pending Ganesh's listen: use 2.75-6.40s. Grade the grey backdrop to match the cyc.

### S10 TIME-SKIP (Frames to Video; first frame = an approved still of this framing)
Generate a first-frame still from A8 with Varun asleep in the director's chair and Sunny at the production table, then:
```
No captions, no subtitles, no on-screen text of any kind. No dialogue. Locked-off wide shot, 24mm, completely static camera. Time-lapse inside the studio: through the tall windows daylight fades to dusk and then to a night city skyline; a man in a rust-orange overshirt sleeps slumped in a director's chair; a man in a grey hoodie and round glasses types rapidly at the production table, laptop screen facing away from camera; empty chip packets pile up on the table. Lighting shifts from cool day to warm desk-lamp night. Audio: fast keyboard tapping. [style block]
```
If the time-lapse morphs, generate it as 3 separate clips (day, dusk, night) with identical framing and dissolve between them.

### S11 (ingredients: sunny, varun, studio, night)
```
No captions, no subtitles, no on-screen text of any kind. Medium close-up, 50mm, static, night, warm desk lamp. The man in the rust-orange overshirt sits groggy in a director's chair. The man in the grey hoodie and round glasses has already turned a laptop toward him, its screen facing away from camera. Within the first half second he says quietly in Hindi: "Dekh." Then both hold still, silent. [style block]
```
Lay in the laptop chime from ElevenLabs.

### S12 PARIS AD (ingredients: saanjh_model, saanjh_bottle)
```
S12a+c RUN C: No captions, no subtitles, no on-screen text of any kind. No dialogue, no voices. Luxury fragrance commercial in gentle slow motion. Golden-hour Paris rooftops of Haussmann buildings, no Eiffel Tower. An elegant South Asian man in a black velvet tuxedo steps onto a wrought-iron balcony, warm backlight, slow dolly-in, shallow depth of field; he stops, then turns to camera with a slight confident smile as a lens flare crosses the frame. [style block]
S12b: No captions, no subtitles, no on-screen text of any kind. No label text on the bottle. Macro product shot: a saffron-amber faceted glass perfume bottle with a matte black cap on black marble; a fine mist sprays upward in slow motion, catching golden backlight. No dialogue. [style block]
```
Cut: balcony step, bottle (S12b), turn to camera. Composite inside the laptop screen first, then go full screen. Mute both; the music carries them.

### S13+S14 RUN D: "Paris?!". Use the Frames to Video version from FD in 02-first-frames.md
```
No captions, no subtitles, no on-screen text of any kind. Two-shot, 35mm, static, night, warm desk lamp. At a production table: the man in the rust-orange overshirt sits on the left, already staring stunned at an open laptop whose screen faces away from camera; the man in the grey hoodie and round glasses sits on the right, mouth empty, an unbranded yellow chips packet at chest height. Within the first half second the man in the rust-orange overshirt says in Hindi in one breath: "Bina actor ke? Paris?!" Then the man in the grey hoodie replies deadpan in Hindi: "Actor birthday pe gaya. Ad Paris gaya." Only after his line does he pop a chip into his mouth. Then both hold still, silent. [style block]
```

### S15+S16 RUN E: brand line. Use the Frames to Video version from FD in 02-first-frames.md
```
No captions, no subtitles, no on-screen text of any kind. Same two-shot, 35mm, static, night, warm desk lamp, same table and laptop. The man in the rust-orange overshirt leans toward the man in the grey hoodie and, within the first half second, whispers in awe in Hindi in one breath: "Bhai tu kaunsa kala jaadu seekh ke aaya hai?" The man in the grey hoodie and round glasses turns to camera, deadpan, and says clearly in Hindi-English, with a short beat at each full stop: "Kala jaadu nahi. The Only Workshop. AI Ad Creation. Sunday ko." Then both hold still, silent. [style block]
```
Check "The Only Workshop" is pronounced clearly and that no brand text appears on screen. If the brand line fails but the whisper works, keep the whisper and regenerate S16 alone as a close-up.

### S17+S19 RUN F: the callback (ingredients: varun, studio, night)
```
No captions, no subtitles, no on-screen text of any kind. Medium close-up, 50mm, static, night, warm lamp light. The man in the rust-orange overshirt holds his phone flat on speaker in front of his chest, screen lit, listening silently with his mouth closed for about three seconds. Then a wide, relieved grin spreads across his face, he lifts the phone toward his mouth and says in Hindi in one breath: "Rehne de. Kutte ko wish kar dena." Then he holds still, grinning, silent. No other voices. [style block]
```
Edit: the listening part carries Dheeraj's ElevenLabs line 17 plus ringtone and crackle SFX; cut to S18 as the grin starts, then back for his line. The insert hides the emotional change.

### S18 (ingredients: dheeraj, dog_party)
```
No captions, no subtitles, no on-screen text of any kind. Medium shot, 35mm, static. In a living room decorated for a dog's birthday, a slim 26-year-old Indian man with voluminous black curly hair, a red-and-black buffalo-check flannel shirt and a paper party hat holds a phone to his ear with a sleepy deadpan face, mouth closed; he does not speak. Beside him on the sofa an indie dog in a party hat sits next to a small cake with one candle. The dog barks once. No voices. [style block]
```
A silent reveal: his line plays over RUN F, so no lip-sync is needed. Check his face matches the standee in S01.

### S20 END CARD
Built in the editor, not Veo: a light background, the real The Only Workshop logo file, and the end-card text from `03-script.md`. VO from ElevenLabs.

---

## Edit assembly notes
- The cut order follows `02-concept.md`. Trim each clip to its listed time.
- **L-cut:** bring Sunny's "Tension kyun le raha hai" in under S08.
- Cut the spoof shehnai dead on the chip crunch in S07.
- Drop the groove on "Main hoon na".
- Colour match: cool and desaturated for S01-S09; warm night for S10-S19; high-gloss for S12.
- Mix to about -14 LUFS.
