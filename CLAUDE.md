# theonlywk: Only AI Summit 2.0 brand film

Standing rules for every Claude session on this repo. The repo is the memory; the chat is a disposable terminal.

## Start of every session (read in this order, nothing else unless asked)
1. `git pull`
2. `CHARTER.md`
3. `STATE.md`
4. The current milestone in `MILESTONES.md`
5. `DECISIONS.md`
6. The last two files in `docs/log/`
7. `SCRATCHPAD.md`
8. Only the warm notes in `docs/research/<topic>/` that the current milestone needs

Then state in one line: current milestone + next single action.

## During work
- Every new instruction from Ganesh goes into `SCRATCHPAD.md` as a checkbox immediately.
- Raw inputs (Gemini outputs, transcripts, feedback) are saved once to `docs/archive/` and distilled into warm notes (one insight per file) under `docs/research/<topic>/`. Never re-feed a raw file that has been distilled.
- Flush before the chat passes about 50% context: append facts, choices and open questions to today's log, refresh `STATE.md`.
- Never paste long tool output into logs; one line plus a file pointer.

## Closing a milestone
Run its acceptance checks, record evidence in today's log, mark READY FOR REVIEW (never DONE), overwrite `STATE.md`, flag untouched open items (ratchet check), purge done scratchpad items, commit and push. Ganesh reviews and ticks DONE.

## Project rules
- Replicate the QUALITY of The Only Workshop's existing brand films, never their concept, characters, lines or distinctive scenes. Every concept and script passes an originality check against `docs/research/reference-films/`.
- Piyush Kukreja does not appear in the film. No real person's likeness is AI-generated. Original characters only.
- No invented claims. Every claim in the film traces to the brand's own pages or a cited source (see `docs/research/brand/`).
- Writing style: no em dashes; use commas, colons, semicolons or restructured sentences.
- Do not reference classroom material or sessions in any output that will be submitted.
- HTML or visual outputs use light backgrounds unless asked otherwise.
- Toolchain: Google Flow (Veo 3.1 Fast for tests, Veo 3.1 Quality for finals), ElevenLabs for voice and SFX, HyperFrames via the Claude connector for the edit (D19); no editing inside Flow. Real logos are placed in the edit as image files, never AI-rendered.
- Secrets never go in any file in this repo.
