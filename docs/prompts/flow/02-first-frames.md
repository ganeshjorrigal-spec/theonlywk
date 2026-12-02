# First-frame workflow (D18): stills first, then Frames to Video

Why: in QC round 4 the `studio` ingredient drifted (wrong rooms) and text poses were ignored (Varun stood instead of kneeling). A still locks the set, the pose and the framing; the video prompt then only has to add motion and the line.

## How to run each shot
1. **Still:** Flow image generation, 16:9, with the listed ingredients. Regenerate until the set reads as A8 (white cyc, softboxes, ring light, cool light) and faces match the sheets. Approve it before spending a video run.
2. **Video:** Frames to Video, Veo 3.1 Fast, first frame = the approved still, no end frame. Paste the video prompt as is.
3. Upload the mp4 for av_qc.py.

**Still rules:** describe the exact frame, not a story. Everyone's eyeline is stated. Mouths closed (the video opens the mouth). End with the shared style line from `00-assets.md`.
**[style block]** in video prompts = the style block at the top of `01-shots.md`.
**Video rules:** "No captions..." first; describe only motion and the line; do not re-describe the set (it is in the frame); end with "holds still, silent".

## Queue
1. FA → RUN A
2. FB1 → RUN B1 (covers S06 and S08)
3. FB2 → RUN B2 (S07)
4. FD → RUN D and RUN E (one still, two videos)
5. FF → RUN F (optional; use if the plain RUN F drifts)

---

### FA still: crew demands (ingredients: studio, makeup, venue)
```
16:9 medium-wide shot, 35mm lens, eye level, inside a white-cyclorama photo shoot studio with two large softboxes and flat cool work lighting. Left foreground, framed from the waist up and filling a third of the frame: a 35-year-old Indian woman makeup artist, hair in a tight bun, black apron with a brush belt, standing beside a large glowing ring light, facing the camera at three-quarters, looking just off camera to the right with a bored, neutral face, mouth closed. Right background, sharp and clearly visible in an open studio doorway in the white wall: a sweaty 52-year-old balding Indian man with a grey moustache in a half-sleeve checked shirt, leaning in through the doorway and holding up an AC remote, looking just off camera, mouth closed. Both people are large in frame; nothing else in between. [shared style line]
```
### RUN A video (Frames to Video from FA)
```
No captions, no subtitles, no on-screen text of any kind. Static camera. Within the first half second the woman in the black apron, still looking just off camera, says flatly in Hindi in one breath: "Sir, ring light ke pandrah hazaar extra lagenge." She does not turn her head. Immediately after, the man in the doorway shakes the AC remote and shouts in Hindi: "Do baje ke baad AC band!" Only these two people speak. Then both hold still, silent. Audio: studio room tone and their two lines. [style block]
```

### FB1 still: breaking point (ingredients: studio, varun)
```
16:9 wide shot, 24mm lens, low angle, in the middle of a white-cyclorama shoot studio with softboxes, a ring light on a stand and a wall-mounted split AC visible. A 30-year-old Indian man in a rust-orange overshirt over a white tee, dark jeans and a black lanyard is ON HIS KNEES on the studio floor, both arms thrown straight up toward the ceiling lights, head tilted back, eyes squeezed shut, mouth closed, like a tragic Bollywood hero. Two crew members in black sit idle on apple boxes far in the background. Flat cool work lighting. [shared style line]
```
### RUN B1 video (Frames to Video from FB1)
```
No captions, no subtitles, no on-screen text of any kind. Very slow push-in. The kneeling man stays on his knees for the whole shot. Within the first half second he cries out in Hindi: "Bhagwan utha le mujhe," then one short dramatic beat, then: "isse achha Excel bhar leta." He stays frozen with his arms up for one second, silent. Then, still kneeling, he waves his arms frantically toward the ring light and the air conditioner and lets out one frustrated groan with no words. Then he holds still, silent. Nobody else speaks. [style block]
```
Edit: the line is S06; cut to RUN B2 (Sunny); come back to the arm-waving tail for S08.

### FB2 still: Sunny arrives (ingredients: studio, sunny)
```
16:9 medium close-up, 50mm lens, slightly high angle, white-cyclorama shoot studio softly blurred behind with a softbox glowing. A calm 30-year-old Indian man with a short neat beard and round thin black-framed glasses, in a heather-grey hoodie, stands holding an open unbranded yellow chips packet at chest height and one chip between his fingers, looking down to his left at someone kneeling just out of frame, relaxed and unbothered, mouth closed. Flat cool work lighting. [shared style line]
```
### RUN B2 video (Frames to Video from FB2)
```
No captions, no subtitles, no on-screen text of any kind. Static camera. He keeps looking down to his left. Within the first half second he asks casually in Hindi in one breath: "Bhai, kya hua?" Only after the line does he pop the chip into his mouth and chew. Then he holds still, silent. He does not eat during the line. [style block]
```
Lay the ElevenLabs chip crunch under the cut into this shot; cut the shehnai dead on it.

### FD still: night two-shot (ingredients: studio, varun, sunny)
```
16:9 two-shot, 35mm lens, eye level, night inside the same white-cyclorama shoot studio, now lit only by a warm desk lamp; tall windows behind show a night city skyline. At a production table with empty chip packets and coffee cups: on the left, the 30-year-old Indian man in a rust-orange overshirt and black lanyard sits facing an open laptop whose screen faces away from camera, eyes wide, stunned, mouth closed; on the right, the calm 30-year-old Indian man with round glasses and a grey hoodie sits relaxed, holding an unbranded yellow chips packet at chest height, mouth closed. Both are seated at the same height and fill the frame from the chest up. [shared style line]
```
### RUN D video (Frames to Video from FD)
```
No captions, no subtitles, no on-screen text of any kind. Static camera. Within the first half second the man in the rust-orange overshirt, staring at the laptop, says in Hindi in one breath: "Bina actor ke? Paris?!" Then the man in the grey hoodie replies deadpan in Hindi, without eating: "Actor birthday pe gaya. Ad Paris gaya." Only after his line does he pop a chip into his mouth. Then both hold still, silent. [style block]
```
### RUN E video (Frames to Video from FD)
```
No captions, no subtitles, no on-screen text of any kind. Static camera. Within the first half second the man in the rust-orange overshirt leans toward the man in the grey hoodie and whispers in awe in Hindi in one breath: "Bhai tu kaunsa kala jaadu seekh ke aaya hai?" The man in the grey hoodie turns to the camera, deadpan, and says clearly in Hindi-English, with a short beat at each full stop: "Kala jaadu nahi. The Only Workshop. AI Ad Creation. Sunday ko." Then both hold still, silent. [style block]
```
Check "The Only Workshop" is clear and no brand text appears. If the brand line fails but the whisper works, keep the whisper and regenerate S16 as a single close-up from an FB2-style still at night.

### FF still (optional): the callback (ingredients: studio, varun)
```
16:9 medium close-up, 50mm lens, night, warm desk-lamp light, the same studio at night softly blurred behind. The 30-year-old Indian man in a rust-orange overshirt and black lanyard sits at the production table holding his phone flat on speaker in front of his chest, screen lit and blank, listening with a tired face, mouth closed. [shared style line]
```
Video: use the RUN F prompt in `01-shots.md` unchanged.

### FS11 still: "Dekh" (ingredients: studio, varun, sunny)
```
16:9 medium two-shot, 50mm lens, night, the same studio lit by a warm desk lamp, night skyline in the tall windows behind. Left: the 30-year-old Indian man in a rust-orange overshirt and black lanyard slumped in a canvas director's chair, just woken, groggy, hair messier, mouth closed. Right: the calm man with round glasses and a grey hoodie at the production table, holding an open laptop turned toward the man in the chair, the laptop screen facing away from camera, mouth closed. Empty chip packets on the table. [shared style line]
```
### S11 video (Frames to Video from FS11)
```
No captions, no subtitles, no on-screen text of any kind. Static camera. Within the first half second the man in the grey hoodie says quietly in Hindi: "Dekh." The man in the chair blinks and leans toward the laptop. Then both hold still, silent. [style block]
```
