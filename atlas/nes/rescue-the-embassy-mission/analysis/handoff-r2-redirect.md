# Handoff: round 2, redirect (attempt r2-a1)

Status: finished. One ready lead (LEAD-08), which adds no bytes.

- Input map: maps/pass-002.json, SHA-256 85acbef2647bdfbdd4cede768cc94dae4e339a5bf481717b80519607ae4917ec. Map, state, source, ROM and toolkit are unchanged.
- ROM classification: 100.00% rounded (262159 of 262160 bytes; 1 unknown).
- Research files: analysis/redirect/r2-a1/.

## Proposal for disassembly: LEAD-08, bank context

The map gives all 283 bank 7 code regions bank 0 at $8000. context-proposals.json has the views and evidence text for each region; 209 of them change.

| Class | Regions | Proposed view |
| --- | --- | --- |
| Uses $8000-$BFFF, always with one bank | 17 | that bank |
| Uses $8000-$BFFF in a bank chosen by the caller | 9 | one view per bank |
| Does not use $8000-$BFFF, always runs with one bank | 133 | that bank |
| Does not use $8000-$BFFF, runs with several banks or in the NMI handler | 119 | [null, null, 14, 15] |
| Uses it through a caller's address or bank number, but has no caller | 5 | [null, null, 14, 15] |

- **One bank:** 0 for the street and facade map readers ($C982, $C9B2, $C9E7, $CAA4); 1 for UnpackRoomView ($C2BA); 2 for the room objects ($C2D6, $C35D, $C3C8); 3 for nine sound routines.
- **Caller's bank:** $C011, $C041, $C4AF, $F057, $F0AA, $F581, $F61C, $F639, $F681.
- **No caller:** $F015, $F073, $F1BC, $F1DD, $F65D.
- **Schema:** a region may have up to 16 views, and null means an unspecified bank. A view covers a whole region, so a routine that switches banks itself gets the bank mapped where it uses $8000-$BFFF. Its evidence text names the entry bank.
- **Switchable banks:** all 357 code regions already have the right context.
- **Also in the file:** three evidence notes on instructions that are never reached (7:$C18C-$C19D, 7:$E610, 6:$911B).

How it was established:
1. bankflow.py follows every path from reset and NMI. It tracks the bank, its copy in $0E, the bank stack, constants in A and the source of the $1E pointer. Each routine is analysed separately for each bank it is entered with. No bank switch was left unresolved on the main path.
2. Traced frames recorded the mapped bank at 3,520 bank 7 instructions: every 25th frame of two full button-only missions, plus short traces from saved states, some of them RAM-patched. None disagreed with the static result. 61 of the 63 instructions that use the window were seen; $F777 and $F813 rest on static evidence.
3. The changed map validates and rebuilds byte identical in scratch, and its game.asm equals the current one. The commentary builder also gives the same source, with or without its two "B" lines.

To apply: run `validate_contexts.py rebuild`, annotate `proposed_views`, append `evidence` and the notes, then checkpoint. Commentary needs no text change.

## Answers

**Fourth searchlight.** Yes, a light that is not drawn can get the sniper shot at.
- With four light records placed on screen by RAM patches, $73 was 4, the fourth light was missing from the picture, and the sniper was fired at. There was no shot in the control run.
- It needs four lights within one screen. Their path ranges rule this out at Lieutenant, allow one set of four at Captain and three at Commander.
- $73 never exceeded 3 in natural play: 5,869 street frames of Target (Lieutenant; at most 2) and 6,093 of Ultimatum (Commander; at most 3). Simulated Commander streets had four lights in 1.4% to 6.4% of frames for some camera position, so it is rare.

**Scope clipping at 7:$DD24.** No tile was lost.
- The leftover is in $63, not $64. In the traced frames it was a sprite position ($99 or $A0), and the index it is compared with never exceeds 5.
- All 523 frames with a window 1 to 4 tiles beyond the left edge were complete.

**Unknown byte, file 0x1C2E5.** The r1-a1 rejection review stands for the terminal handoff (analysis/redirect/r1-a1/unknown-byte-review.md). The bank flow analysis does not reach the byte either, which is not new evidence about what it is.

## Gameplay

Ultimatum at Commander rank was completed with buttons only: three hostages freed, no losses. The search took 20 minutes, and the input list replays from power-on (16,322 frames). Replay: `python3 analysis/redirect/r2-a1/observe_replay.py ultimatum-commander`.

## Tried without result, or skipped

- No natural frame with four searchlights was found.
- The Jupiter replay was stopped in the street phase and Training was not replayed. Both are Lieutenant runs, where four lights are impossible.
- The first patched light test showed no shot because the sniper was still in a doorway; he was moved out and the test repeated.

## Deferred

- Trigger, and play at Captain rank: same code with other tables, and no open question depends on them (SC-24).
- Use of 6:$A54B and of the sounds that are never requested: no selector exists on decoded paths.

After LEAD-08 is applied, no ready lead or promising avenue remains.

Toolkit: no new issues found.
