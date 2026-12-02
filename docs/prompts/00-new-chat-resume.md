# Resume prompt for a new chat

Paste this as the first message of a new chat. Attach any new clips (mp4) you want checked.

```
We're continuing the The Only Workshop brand film "Kutte Ka Birthday" (AI Ad Creation Live). The repo https://github.com/ganeshjorrigal-spec/theonlywk is the memory: attach it, git pull, and follow CLAUDE.md's start-up order (CHARTER, STATE, current milestone in MILESTONES, DECISIONS, last two logs, SCRATCHPAD). Use /iterative-build-system (repo profile).

Today: I've attached regenerated test clips. Run tools/av_qc.py on each (python3 -I tools/av_qc.py CLIP.mp4 OUT_DIR; needs pip install webrtcvad-wheels), compare with docs/qc/2026-12-02_round2.md, tell me pass/fail per shot with timestamps to use, fix prompts in docs/prompts/flow/01-shots.md if needed, log and push.
```
