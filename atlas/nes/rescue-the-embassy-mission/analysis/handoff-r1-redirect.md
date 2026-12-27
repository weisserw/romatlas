# Handoff: round 1, redirect (attempt r1-a1)

Status: finished. No route remains for the one unknown byte.

- Input map: maps/current.json, SHA-256 8d3b3d53c7dc556494fd8ecc75f8b567d6e056a1c92a5b6a3869f9dc397199ba. Unchanged, as are state, source, ROM and toolkit.
- ROM classification: 100.00% rounded (262159 of 262160 bytes; 1 unknown). The proposals below add no bytes.
- Research files: analysis/redirect/r1-a1/.

## Proposals for disassembly

**LEAD-06, map corrections.** 223 regions replace 32, covering the same 17,963 bytes. All stay Data. Exact offsets, lengths, labels and rationale are in proposals.json; validate_proposals.py checks them against the ROM and the current map.

| Bank, CPU | File | Change |
| --- | --- | --- |
| 0:$A000, $A680, $AA80 | 0x2010, 0x2690, 0x2A90 | Relabel: street map, metatiles, palettes (was "Facade") |
| 0:$AB80 | 0x2B90, 4096 | FacadeMap, 64x64 |
| 0:$BB80 | 0x3B90, 724 | FacadeMetatiles, 181 x 4; absorbs the 20 bytes at $BE40 |
| 0:$BE54 | 0x3E64, 128 | Relabel: facade palettes |
| 0:$8C91 | 0xCA1, 14 + 35 records to 0x1131 | Pointer list, then title-letter metasprites |
| 4:$9410-$A631 | 0x11420-0x12641 | Six searchlight paths; merges the tails at $9AD9 (3 bytes) and $A4AC (1 byte) |
| 5:$8C2D | 0x14C3D, 2 + 7 x 52 | Pointer, then rope layouts |
| 6:$8072-$8BED | 0x18082, 15 x 196 | Relabel: dissolve masks (was "FloorMap") |
| 6:$A685 | 0x1A695, 384 + 151 lists to 0x1AA9E | 192 pointers, then visibility lists |

**LEAD-07, evidence wording.** 4:$8829 is an encoded fall-through that is never taken. INV-02 should say that 309 more code bytes are reached only through the 15 callerless blocks (877 in total). Kinds stay the same.

## Unknown byte: file 0x1C2E5, bank 7 CPU $C2D5, $60

Stays unknown. This is the rejection review; the full version is unknown-byte-review.md.
- **Claim:** a one-instruction leftover RTS (code).
- **Decisive evidence:** exact bounds between two live routines; no call, branch, table word or indirect jump reaches it; no operand or pointer reads it.
- **What it rules out:** a live entry and a live reader. It does not show what the byte was.
- **Constraints together:** its position fits a remnant of either kind; "RTS after RTS" is the byte pattern itself; dead code exists elsewhere in this ROM, which makes the claim plausible only.
- **Consistency:** the callerless blocks have several instructions, resolved targets, balanced stack use and exact ends. The closest match, the dead RTS at 4:$8829, is the encoded fall-through of a branch. $C2D5 has none of these.
- **Strongest competitor:** an unused data byte. 4:$A93C and 6:$AE16 are unread bytes directly before routines, although they follow tables.
- **Remaining reason:** nothing independent separates the two readings, and the policy names a lone return opcode as insufficient. Generic data is not supported either.

## Results

- LEAD-01 and LEAD-02 verified by play. The earlier Jupiter failure was the two-shot limit at 6:$9168.
- LEAD-04 closed. 6:$A54B has no reference; data stands, use unknown.
- LEAD-05 closed. No selector; structure rechecked.
- $EC is always 1 on decoded paths, so 6:$92F7 is not reached there.
- No selector for sounds 8-13, 15, 17-20, 24, 28 or for dissolve patterns other than 2.
- Correction: 7:$EF39, $EF5E, $F3C1 and $F3CF have direct callers. The commentary handoff listed them as possibly dead.

## Gameplay

Button input only. A script found the runs by reading RAM and backing up with snapshots; the saved button lists write no RAM and load no snapshots.

| Mission (Lieutenant) | Result | Replay from power-on |
| --- | --- | --- |
| Training | 16 enemies, GAME CLEAR | passed |
| Target | 19 enemies, 3 hostages freed, TOTAL VICTORY | passed (14,894 frames) |
| Jupiter | 40 enemies, 3 hostages freed, TOTAL VICTORY | passed (18,402 frames) |

These runs include natural window entry, stairs, all three floors, kills and hostage rescue. Replay with tools/routes/16_natural_replay.py.

RAM-patched: a scope kill (one enemy moved to a window) and TIME OVER (clock set to 00:03, then real expiry).

## Tried and failed

- Scope kill without a patch: two snipers waited at windows and no enemy was hit.
- First Target and Jupiter input lists did not replay; the search script was fixed and both were redone.

## Deferred

- Ultimatum, Trigger, and play at Captain or Commander rank: same code with other tables, and no open question depends on them. tools/routes/17_mission_natural_search.py can run them.
- Natural versions of DISASTER and DIFFICULT MISSION: the reports were already seen with patches and the selection code is read (2:$839A).
- Tracing the new runs for fetch coverage: about ten times slower, and it would not change any classification.
- Use of 6:$A54B and of the unrequested sounds: no selector exists on decoded paths, so there is nothing to follow.

Toolkit: no new issues found; see analysis/toolkit-issues.md for the three earlier ones.
