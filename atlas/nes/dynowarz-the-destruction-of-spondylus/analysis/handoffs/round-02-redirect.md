# Round 2 redirect handoff (attempt r02-a)

- Input: checkpoint **pass-003** (map sha256 f5249e70..., 100.00% classified, 262160/262160,
  0 unknown) + commentary round 2 (audit passed). Re-verified at start:
  `romatlas verify input/game.nes --generated generated/pass-003` and `--generated commentary/source`
  -> both `{"byte_identical":true,"ok":true}`; maps/current.json == maps/pass-003.json.
- Redirect changed only research/lead/scenario records: analysis/redirect/r02-a/ (scripts, JSON
  results, screenshots, two cited snapshots in snap/), analysis/leads.json (L-016..L-019 added,
  L-007 updated, pass record), analysis/scenarios.json (S-007 updated, S-013, S-014 added),
  analysis/gameplay.md (boss contract). ROM, map, state, source and binary untouched.
- No classification is wrong. Leads strengthen or correct roles, evidence and provenance; none
  changes a byte's code/data class.

## Findings

1. **16K bank 0 is an older build of bank 1 followed by a stale copy of CHR ROM** (b0verify.py: all
   checks True). PRG file 0x0501-0x400F ($84F1-$BFFF) == CHR ROM offsets $84F1-$BFFF (15119 bytes;
   the byte before differs). $847D-$84F0 == bank-1 HiddenItemCountPtrs/ListPtrs ($8484-$84F7,
   58+58 B). Bank-0 code == bank-1 code apart from a 7-byte insertion in bank 1 at $82D3, with
   operands shifted by 7, which supports the existing Code claim. The current commentary is wrong
   in two places. It calls $84F1-$9FFF "stage data", and it says B0_UpperData "does not match any
   other bank". No other PRG bank contains a CHR copy of 256 bytes or more (prg_chr_copies.json).
   -> **L-016**.
2. **$F6 SndCmd_SetTimer was observed.** Natural inputs: password 1965 sound test, track 1. All 13
   handler instructions $85B0-$85CD were fetched by frame ~1560. SndChanFlags for music channels
   4/5 changed $08 -> $0C. The round-2 900-frame run stopped before this point because the opening
   section repeats at ~780 frames (sndtest_f6.json). -> **L-017**.
3. **The unreached sound bytes are complete, valid streams.** $8FCA-$9027 is exactly three
   sub-streams ending in $FB (return): $8FCA, $8FEE and $9012. $A590-$A5B2 is one stream ending in
   $FF. No reference to any of them exists in bank 2 (sndgaps.json). Their Data class is correct.
   -> **L-018** (role note).
4. **Boss defeat and the ending were reached through the game's own code path (S-007, S-014).**
   This route used RAM patches. Contract:
   - The last scene of each stage (5, 9, ..., 29) is a fixed-screen series of rooms, selected by
     CameraX+1. The boss (kind $18) is in the last room.
   - A natural transition arms walk-in DemoScript 3. Without it the player falls into the start
     pit, which explains the round-1 deaths in those scenes.
   - After the defeat, warp records lead back to the previous dino scene. Its exit zone runs
     BossSceneEnd, then the next stage.
   - After scene 29 the same route gives SceneExitCode 3, then the credits.

   The route executed 32 regions that are still marked Static (3423 B), recorded in
   static_to_observed.json. -> **L-019** (provenance only).
5. **Low-confidence code claims checked against a data reading. None is overturned**
   (xref_low.json). No direct operand reaches the lone RTS bytes, $C75C, $DF7F or
   SaveObjTemps/RestoreObjTemps. No indexed table read whose base could reach them was found
   either: the nearest bases ($8B12, $9B4F/$9B5F, $C694/$C6AA) belong to tables that end 99-130
   bytes before the targets and use small indices. The only same-bank word equal to a target or target-1 is
   $A286=$8BA3. It overlaps a `jsr $A31C` operand byte and a dispatch-table byte, so it is
   coincidental. Other word hits are in different 16K banks or in non-code bank-0 data.

## Leads produced (analysis/leads.json)
| Lead | Priority | Bytes | Change |
|---|---|---|---|
| L-016 | low | 15235 (role) | bank-0 split: B0 HiddenItem tables 58+58 B; $84F1-$BFFF = StaleCopy_Bank0 (CHR image); fix commentary |
| L-017 | low | 32 (provenance) | SndCmd_SetTimer Static -> Observed; drop the "$F6 not observed" uncertainty |
| L-018 | low | 129 (role) | exact stream framing for $8FCA-$9027 / $A590-$A5B2 (optional split) |
| L-019 | low | 3423 (provenance) | 32 Static code regions observed in the artificial boss/ending route |

L-007 -> verified (artificial boss/ending route). Earlier leads unchanged.

## Rejection review (remaining residuals)
| Residual (claim) | Decisive evidence | What it rules out | Strongest alternative / reason to stop |
|---|---|---|---|
| Lone RTS $85D9,$8BA4,$95A1,$9912,$9BE8 (8K bank 8), $8F13 (8K bank 6); `jmp` $C75C, RTS $DF7F (fixed): Code 0.7 | xref_low.json; source idiom at 7 sites (L-014/L-015) | A data byte read by any decoded direct or indexed operand, or used as a pointer/RTS-trick target in the same bank | The data reading has no consumer and the code reading matches a recurring source pattern. A dead byte cannot be observed executing, and no new static constraint exists. Stop; keep as is. |
| SaveObjTemps/RestoreObjTemps $B82C-$B863 (8K bank 9): Code 0.75 | exact 9-byte push / reverse pull mirror; xref_low.json no refs | Data reading (pattern is instruction-structured, ends in RTS before $FF padding) | Reachability is unknown. The bank-5/11 stale copies contain the same bytes but do not refer to them. Stop. |
| $8FCA-$9027, $A590-$A5B2 "maybe unused" | sndgaps.json | That these are not stream data | Resolved as valid unreferenced streams -> L-018. Whether some unknown path selects them is not needed for classification. |
| B0_UpperData "format unknown" | b0verify.txt | -- | Resolved -> L-016. |
| $F6 static-only | sndtest_f6.json | -- | Resolved -> L-017. |
| Unreferenced fragments reachable? | r01-a xref + xref_low.json word scan (inline JumpTableDispatch tables included) | Direct/pointer references | Only a full indirect-path proof could change this, and no candidate path exists. It is a reachability question with no classification bearing. Stop. |
| Enemy identities, hitbox fields, weapon-icon internals | -- | -- | Meaning-level only, and code/data classes do not depend on them. The sprite viewer (password 7777) could name sprites, but that is outside the structural scope. Deferred: no structural gain. |
| Kind $0F blink states / kind-6 landing timer unreachable as written | static control flow (commentary) | -- | The code is classified. Intent cannot be recovered from the ROM. Stop. |
| L-006 65C02 PHX/PLX at $E56D/$E57D | info lead | -- | Commentary-level programming bug, already in source as byte directives. No action. |
| S-007 / ending by natural play | S-007, S-014 | -- | Boss and ending are now visited through the game's own transitions (artificial). A fully unpatched playthrough would add only reachability evidence. Deferred. |

## Recommendation
**(a)** Run one more light disassembly/commentary round with the ready leads L-016..L-019. These
are role, provenance and commentary corrections. L-016 fixes two factually wrong commentary
statements. No byte changes class, and checkpoints must stay byte-identical. If the coordinator
judges corrections without byte changes not worth a round, the state is otherwise terminal: no
other residual has a credible structural prospect (see the review above).

## Blockers / toolkit
None. No new toolkit issues found (TK-001..TK-004 unchanged, analysis/toolkit-issues.md).
Notes: the local bridge tools/rpcd.py serves `romatlas serve --store analysis/state.json`, so do
not map.save from redirect. Whole-ROM trace detail draining is slow. Use trace aggregates
(capacity 0) and analysis.coverage, as boss_cover.py does.
