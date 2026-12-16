# Round 1 - redirect phase handoff (attempt r001-a)

## Status

COMPLETE for this redirect, with ready proposals. Not terminal. Input checkpoint is pass-001-final
(maps/current.json == maps/pass-001-final.json). The map, state, source, ROM and binary are unchanged.
Classification is still 262156/262160 (4 unknown). Evidence is in analysis/redirect/r001-a/. The server I
started has been stopped and scratch/ is cleaned.

## Attempts and outcomes

1. **Missed-code audit (coordinator concern b, L-012): negative.** Seven independent checks are in
   static_audit.txt and tools/:
   - Every JSR/JMP/branch target lands on a code instruction start.
   - No code run falls through into data.
   - The indirect tables ($C07D modes, sound $821C/$85A6) are complete. There is no PHA/PHA/RTS dispatch.
   - Data contains no JSR/JMP to a known entry and no PPU/APU/MMC1 store, apart from the known RamBlitTemplate.
   - The RAM-variable island detector finds 117 islands in code (positive control) and 0 in data.
   - The word-table scan finds only known tables.
   - Unread data windows are nametables, tile maps, music or map data, or random EPROM tails.
2. **Read traces include 6502 dummy reads (new TI-007).** The byte after an RTS or implied opcode is logged as
   a read. The Data claims for $C1C4-$C1C5 (`58 40`) and $E058 (`60`) rest only on such reads. This is L-011.
3. **L-001 re-examined** together with L-011 (see the rejection review below). This produced candidate P-3.
4. **L-009: extents proven** for CourseTimeTable, OppScriptStart and ProgressionScript (script_extent.txt).
5. **Gameplay** (scenarios S-R1-01..05 in analysis/scenarios.json):
   - The cheat works with natural input: B+Up at Start, Left+Select for the next opponent, Right+Select to
     skip a race.
   - Two-player mode was visited.
   - The **ending was reached**: win1_result snapshot, then CourseNumber $36=$17. This gives the championship
     dialogs (StageParam $30-$38), then ending cutscene $0F (sunset sailboat, loops), then Start returns to
     the title (frames/ending_cutscene_0F.png, snapshots/ending_cutscene.json).
   - 308 bytes in 14 Static code regions were fetched (static_code_now_observed.txt). Bank-0 $823B and the
     bank-3 $81AB cheat block were also fetched.
   - S-R1-03, a patched-timer race after a cheat skip, did not count as a win. The cause was not determined,
     and S-R1-04 superseded it.
6. **L-004 (SUPER SLO MO):** no reader found in absolute operands or immediate pairs. Blocked.

## Leads

- Consumed or verified: L-003, L-005, L-008, L-012 (new; negative audit).
- Ready: L-009 (P-1), L-011 (new) + L-001 (P-3), L-006 (P-2).
- Blocked: L-004.
- Updated: L-002, L-010.

All of these are in analysis/leads.json.

## Ready proposals for disassembly

- **P-1 (byte-neutral).** Split Data $CA7D-$CBB9 (phys 117389-117705) into three regions:
  - CourseTimeTable $CA7D, 72 bytes. CourseNumber stays below $18 (Mode3 `cmp #$18`), times stride 3.
  - OppScriptStart $CAC5, 8 bytes (8 opponents).
  - ProgressionScript $CACD, 237 bytes. A self-delimiting parse ends exactly at code $CBBA. All opponent
    starts, demo $E1 and 2P restart $2F fall on record boundaries. Every mode nibble is an odd init mode.
- **P-2 (optional).** Update the provenance of the Static regions listed in static_code_now_observed.txt.
  Physical-offset coverage is in cov_s8_ending.json, or replay S-R1-04 with tracing.
- **P-3 (correctness; reviewer decision).** Five unreferenced fragments, 7 bytes in total: $94C3-$94C4,
  $9A97, $EC37 (unknown) and $C1C4-$C1C5, $E058 (now Data).
  - Minimum: remove the two unsupported Data regions so the bytes become unknown (7 unknown). The Data claim
    has no valid evidence.
  - Alternative: accept the combined argument below and annotate all five as Code (Static,
    "unreferenced fragment, reachability unknown").

## Rejection review (L-001 / L-011)

- **Claim:** the 7 bytes are code fragments, i.e. instructions inside routine bodies with no entry.
- **Decisive evidence:**
  - No reference of any kind reaches these bytes.
  - Every one sits directly after a JMP or RTS and directly before an observed instruction.
  - Each decodes as a complete run: `clc;rts`, `pla`, `rts`, `cli;rti`, `rts`. The `pla` matches the
    neighbouring arms' contract, which pops the tile pushed at @loop and then goes to @next.
  - Population: there are 37 short JMP skips. Every other gap is branch-reached code or empty
    (`jmp $+3` occurs 10 times). Every other small in-code data island has an absolute consumer.
- **What this rules out:** a referenced table, or a dispatch target missed by the static closure.
- **What it does not rule out:** non-code filler or leftover bytes. No consumer or format supports that
  reading either.
- **Unsupported part:** the carry contract for `clc;rts`. The BvJump* callers ignore carry.
- **Strongest competing interpretation:** assembler or leftover filler bytes.
- **Remaining insufficiency:** evidence-policy says an unreferenced return opcode alone is not enough. The
  population argument is the only addition. No runtime test can discriminate, because the absence of a
  fetch proves nothing.
- **Decision:** left to the disassembly reviewer. The minimum correction (L-011 to unknown) applies either way.

## Unknown complement (current map)

- Bank 2: $94C3-$94C4 (between BvJumpStart and BvSteer) and $9A97 (in BvDrawWakes).
- Fixed bank: $EC37 (in the top-down palette cycler).
- Pending L-011: the fixed-bank Data regions $C1C4-$C1C5 and $E058 belong to the same class.

## Next round

- **Another disassembly round is justified.** P-1 and P-3 change the map, and P-3 is a correctness fix.
  Commentary should then refresh the labels and notes for $CA7D-$CBB9 and the fragments.
- **Next redirect.** Remaining avenues are semantic only:
  - L-009 blocks $D156/$EA1E/$F245/$F5B7: no cheap independent extent proof was found.
  - L-004: blocked, no consumer.
  - The per-mode RAM roles in commentary/uncertainties.md.

  None of these can change the code-versus-data classification.
- **Toolkit:** TI-007 added to analysis/toolkit-issues.md.
