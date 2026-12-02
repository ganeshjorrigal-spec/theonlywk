# Flow shot prompts: "Kutte Ka Birthday" (Veo 3.1)

## How to use
- **Clip rule (from QC round 2):** one line OR one action per clip. Put "No captions, no subtitles, no on-screen text of any kind." as the FIRST sentence. End with "holds still, silent" so Veo does not ad-lib to fill 8 seconds. Never put an emotional change in the same clip as the line; cut to a reaction shot instead.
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

### S03 (ingredients: makeup, studio)
```
No captions, no subtitles, no on-screen text of any kind. Medium shot, 50mm, static. A 35-year-old Indian woman makeup artist in a black apron stands beside a large glowing ring light in a shoot studio. Within the first half second, in one continuous breath, she says flatly in Hindi: "Sir, ring light ke pandrah hazaar extra lagenge." Neutral, slightly bored. After the line she holds still, silent. [style block]
```
Use the line plus half a second. Round 3 rule pass (v2, 2026-12-03).

### S04 (ingredients: venue, studio)
```
No captions, no subtitles, no on-screen text of any kind. Medium shot, 50mm, static. A sweaty 52-year-old Indian man with a grey moustache is already leaning in through a studio doorway holding up an AC remote. Within the first half second he shouts in Hindi in one breath: "Do baje ke baad AC band!" Then he holds still, silent. [style block]
```
He starts in the doorway so Veo does not spend seconds walking him in.

### S05 (ingredients: studio)
```
No captions, no subtitles, no on-screen text of any kind. Insert, static. A wall-mounted split AC unit in a shoot studio: its flap slowly swings shut and its indicator light goes off. In the foreground a crew member fans himself with a blank sheet of paper. No dialogue, no voices. Audio: room tone only. [style block]
```
Mute the clip; lay in the ElevenLabs AC-shutdown SFX.

### S06 BREAKING POINT (ingredients: varun, studio)
```
No captions, no subtitles, no on-screen text of any kind. Wide shot, 24mm, low angle, slow push-in. In the middle of the white cyclorama the man in the rust-orange overshirt is already on his knees with both arms thrown up toward the studio lights like a tragic Bollywood hero. Within the first half second he cries out in Hindi: "Bhagwan utha le mujhe," then one short dramatic beat, then: "isse achha Excel bhar leta." Comic melodrama; the idle crew stay still. After the line he stays frozen, arms up, silent. Audio: his voice only, studio reverb. [style block]
```
Starts already kneeling (one action per clip). Ellipsis removed from the quoted line; the beat is written in words. Lay the spoof shehnai in the edit.

### S07 (ingredients: sunny, varun, studio)
```
No captions, no subtitles, no on-screen text of any kind. Medium shot, 35mm, static. The kneeling man in the rust-orange overshirt stays frozen with his arms up. Standing beside him is a calm 30-year-old Indian man in a grey hoodie and round glasses, an unbranded yellow chips packet in one hand, mouth full. Within the first half second he asks casually in Hindi in one breath: "Bhai, kya hua?" Then both hold still, silent. [style block]
```
Sunny is already in frame (no walk-in). The crunch comes from the ElevenLabs SFX, cut with the shehnai.

### S08 (ingredients: varun, studio)
```
No captions, no subtitles, no on-screen text of any kind. Medium close-up, 50mm, static. Still kneeling, the man in the rust-orange overshirt waves his arms frantically around at the ring light and the air conditioner, letting out one frustrated groan with no words. He does not speak. [style block]
```
If Veo adds words, mute the clip and keep the L-cut of Sunny's S09 line over it.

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

### S12a / S12b / S12c PARIS AD (ingredients: saanjh_model, saanjh_bottle)
```
12a: No captions, no subtitles, no on-screen text of any kind. No dialogue, no voices. Luxury fragrance commercial. Golden-hour Paris rooftops of Haussmann buildings, no Eiffel Tower. An elegant South Asian man in a black velvet tuxedo steps onto a wrought-iron balcony, warm backlight, slow dolly-in, shallow depth of field. [style block]
12b: No captions, no subtitles, no on-screen text of any kind. No label text on the bottle. Macro product shot: a saffron-amber faceted glass perfume bottle with a matte black cap on black marble; a fine mist sprays upward in slow motion, catching golden backlight. No dialogue. [style block]
12c: No captions, no subtitles, no on-screen text of any kind. No dialogue. Slow-motion medium close-up: the man in the tuxedo turns to camera with a slight confident smile, Paris rooftops glowing behind him at golden hour, lens flare. [style block]
```
Composite these inside the laptop screen in the edit, then go full screen. Mute all three; the music carries them.

### S13 (ingredients: varun, studio, night)
```
No captions, no subtitles, no on-screen text of any kind. Medium close-up, 50mm, static, night, warm lamp light. The man in the rust-orange overshirt is already staring stunned at an unseen laptop screen. Within the first half second he says in Hindi in one breath: "Bina actor ke? Paris?!" Then he holds still, mouth open, silent. [style block]
```

### S14 (ingredients: sunny, studio, night)
```
No captions, no subtitles, no on-screen text of any kind. Medium close-up, 50mm, static, night. The man in the grey hoodie and round glasses has just swallowed; mouth empty, chips packet still at chest height. Within the first half second he says deadpan in Hindi: "Actor birthday pe gaya. Ad Paris gaya." Only after the line does he pop a chip into his mouth, then holds still, silent. [style block]
```
Chewing during the line split it in S09 round 2, so the chip comes after. Trim before the chip if the line ends cleanly.

### S15 (ingredients: varun, studio, night)
```
No captions, no subtitles, no on-screen text of any kind. Tight medium close-up, 85mm, static, night. The man in the rust-orange overshirt leans toward camera-left. Within the first half second he whispers in awe in Hindi, in one breath: "Bhai tu kaunsa kala jaadu seekh ke aaya hai?" Then he holds still, silent. [style block]
```

### S16 BRAND (ingredients: sunny, studio, night)
```
No captions, no subtitles, no on-screen text of any kind. Medium close-up, 50mm, static, night. The man in the grey hoodie and round glasses looks at camera, deadpan. Within the first half second he says clearly in Hindi-English, with a short beat at each full stop: "Kala jaadu nahi. The Only Workshop. AI Ad Creation. Sunday ko." Then he holds still, silent. [style block]
```
Check "The Only Workshop" is pronounced clearly and that no brand text appears on screen. If either fails, re-voice with the SUNNY fallback voice and keep the picture.

### S17 (ingredients: varun, studio, night)
```
No captions, no subtitles, no on-screen text of any kind. Medium close-up, 50mm, static, night. The man in the rust-orange overshirt holds his phone flat on speaker in front of his chest, the screen lit, listening. He does not speak; his mouth stays closed. No voices. Audio: room tone only. [style block]
```
Ringtone, speaker crackle and Dheeraj's line 17 are laid in from ElevenLabs. Phone flat on speaker matches S01i.

### S18 (ingredients: dheeraj, dog_party)
```
No captions, no subtitles, no on-screen text of any kind. Medium shot, 35mm, static. In a living room decorated for a dog's birthday, a slim 26-year-old Indian man with voluminous black curly hair, a red-and-black buffalo-check flannel shirt and a paper party hat holds a phone to his ear with a sleepy deadpan face, mouth closed; he does not speak. Beside him on the sofa an indie dog in a party hat sits next to a small cake with one candle. The dog barks once. No voices. [style block]
```
A silent reveal: his line plays over S17, so no lip-sync is needed here. Check his face matches the standee in S01.

### S19 (ingredients: varun, studio, night)
```
No captions, no subtitles, no on-screen text of any kind. Medium close-up, 50mm, static, night. The man in the rust-orange overshirt already has a wide, relieved grin and his phone to his mouth. Within the first half second he says into the phone in Hindi in one breath: "Rehne de. Kutte ko wish kar dena." Then he holds still, grinning, silent. [style block]
```
Starts already grinning (no emotion change in the clip).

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
