# Handoff: round 3, redirect (attempt r3-a1)

Status: terminal, incomplete. One byte stays unknown, and no ready lead or promising test remains.

ROM classification: 100.00% rounded (262159 of 262160 bytes; 1 unknown).

## Checkpoint
- Map: maps/pass-003.json = maps/current.json = analysis/state.json, SHA-256 e470f32128bd8c4185ea56a2b131d8fef9a77c493427784459aac84e9e13a65a.
- Commented source: commentary/source/game.asm, SHA-256 80a242c96389ae57f5e2c37ab8c9c5414c6881cb822646a3057e2d005cfd684d.
- Map, state, commentary, ROM and toolkit are unchanged. Proposed bytes: 0.

## Exact residual
File 0x1C2E5, bank 7, CPU $C2D5, value $60. It lies between the RTS of UnpackRoomView ($C2BA-$C2D4) and AddRoomObjects ($C2D6).

**Verdict: unknown.** It is probably a leftover RTS, but the only fact for that is its value. Nothing refers to it. A stray data byte would look the same, and evidence-policy.md calls an unreferenced return opcode insufficient. Generic data fails too, because a lone $60 is not visibly non-instruction content.

- Rejection reviews: analysis/redirect/r1-a1/unknown-byte-review.md and analysis/redirect/r3-a1/unknown-byte-review-r3.md. The second was formed before reading the first, and agrees.
- New in the second: the sample channel and sprite DMA cannot read the byte. The ROM has four accepted one-byte RTS handlers, but each has a selector.
- What could settle it: another revision of the game, or original source.

## Methods tried

| Round | Method | Outcome |
| --- | --- | --- |
| 1 | Search for words, branches, operands and pointers to the byte; indirect jumps; comparison with accepted dead code | negative |
| 2 | Bank flow analysis along every path from the vectors | does not reach it |
| 3 | Separate search, hardware readers, one-byte routines, returns that follow returns | negative |

Not tried: a read trace over whole missions. It is about ten times slower than play, and a negative result would not separate the two readings.

## Weak classifications
No map label or evidence text claims more than was shown. Checked with analysis/redirect/r3-a1/weak_claims.py:
- 6:$A54B: format exact, no reader, confidence 0.85.
- 4:$A93C and 6:$AE16: one spare byte each, inside a data region.
- Dissolve patterns: all fifteen fit the format; only number 2 is selected.
- Routines without a caller: their evidence says so, and that reachability is unknown.
- Five tables (40 bytes) are read only from such routines. Their evidence names the reader without saying that it never runs. This is optional wording, not a proposal.

One slip in commentary/uncertainties.md: it places a spare byte at 6:$AE0F. That is where the block starts; the spare byte is 6:$AE16. The source comment is right. The final audit can fix it.

## Gameplay
- **Captain rank and Trigger (SC-24):** now visited, through to the TOTAL VICTORY report. Menu, street and pause used buttons only; the later phases needed RAM patches. The first three runs lost the rescuer to an enemy at the window, so 36 enemies are removed before the descent.
- **Attract loop (SC-27):** street, helicopter, scope and title repeat about every 3,120 frames.
- **Pause (SC-28):** clock and searchlights stop and resume.
- **Still deferred:** Trigger or Captain completed with buttons only. It needs about 20 minutes of search and would show no new system.

## Housekeeping
- **References:** every evidence path in scenarios.json and leads.json exists. So do the paths in the handoffs and toolkit-issues.md; two of those are in the toolkit checkout.
- **Snapshots:** all 17 .snap files in scratch/ are regenerated files, and all load. scenarios.json now says so.
  - title, menu, m2, street, n1 and ncmd have the same RAM, video memory, sprites, palette and CPU registers as a power-on replay at the same frame.
  - The other 11 have the bank and RAM values of the expected phase. They could not be compared with the originals.
- **Natural replay:** the Training input list passes from power-on (clear at frame 11,798). It was run with r3-a1/replay_and_compare.py, because tools/routes/16_natural_replay.py overwrites a picture in r1-a1.
- **Corrected record (SC-01):** title.snap shows the end of the street demo, not the title.

## Mistake made in this phase
At about 20:52 UTC I stopped my own server with `pkill -f 'run.py serve'`, which matches every workspace on this machine. Another batch (/root/romatlas-batch) was running. Its recent log shows no failed command, but a server it had open at that moment would have been stopped.

## Open meanings
- What 6:$A54B was for, and who would request sounds 8-13, 15, 17-20, 24 and 28 or the other fourteen dissolve patterns. No selector exists on decoded paths.
- Whether the routines without a caller were ever used.
- The smaller points in commentary/uncertainties.md.

## Limits
- Static reading covers all code; traces cover only part of it.
- Several scenarios depend on RAM patches and do not show that normal play reaches them.
- No claim is made about full hardware or game compatibility.
- The final editorial audit is still pending.

Toolkit: no new issues found; analysis/toolkit-issues.md lists the three earlier ones.
