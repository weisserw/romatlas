# Investigation ledger

CPU notation `bank:address`, 16 KiB banks 0-7 (bank 7 fixed at $C000). Physical offset = 16 + bank*$4000 + (address & $3FFF).

## Method (round 1)
1. `analysis/tools/walk.py` recursively decodes from RESET $CBD5, NMI $CD85, IRQ $CDF4, the 30 main-state handlers and the 16 sound
   command handlers, tracking MMC1 PRG bank through `$C14E` calls. It models the inline-parameter helpers:
   - `$C232` inline word jump table (48 sites); `$C1E5` inline VRAM packets ending $FF; `$C5C4` 4 inline bytes;
     `$C7EF`, `$C811`, `$C840`, `$CA89` 2 inline bytes.
   - Main dispatch `$CC30`: state $047B, handlers 7:$CC52 (30 words), bank per state pair 7:$CCAC (15 bytes).
   - Table bounds were set by the lowest handler or following code (`analysis/tools/seeds.py`).
2. Checks: no invalid opcode reached, no overlapping instruction starts, and no fetched PRG instruction in the recorded traces
   lies outside the static set.
3. Remaining bytes were dumped, matched to their operand consumers, parsed where a format was evident, and annotated from
   `analysis/tools/datamap.py` plus consumer-based splitting in `analysis/tools/build.py`.

## Accepted structures with their evidence
- Metatile dictionaries (1 KiB) and $130-byte layouts: pointer tables 7:$FAF0 (11) and 7:$FB11 (20); strides close exactly on neighbours.
- Tournament bracket 5:$8941: 15 records x 3 bytes end exactly at metatile set 5:$896E.
- Sound: 64 song pointers 0:$8C20-$8C9F end at the first target $8CA0; DPCM sample CPU $F400 from register records 0:$8BEC.
- CHR ROM: all 32 4-KiB banks rendered (`analysis/tools/chr.py`) and seen to contain tile graphics or fonts.

## Leftover duplicate blocks (no caller or consumer in their own bank)
| Range | Identical to | Decision |
|---|---|---|
| 1:$B8A8-$BFFF | 0:$B8A8-$BFFF | code/data split mirrored from live bank 0; first bytes are a cut instruction |
| 3:$BB17-$BDB7, 5:$BB17-$BFFF | 0 same address | same |
| 3:$B8C4-$BB16 | 5 same address (live metasprites) | data |
| 2:$BE18-$BFFF, 3:$BDB8-$BFFF | 6 same address (live velocity tables) | data |
| 5:$962E-$97FF | 4:$962E-$97FF, 457/466 bytes equal | data |
Identity to live code establishes structure only. Natural use in these banks is unestablished, not disproved.

## Routines without a located caller (Static; reachability unresolved)
0:$80D8, 0:$AC55, 1:$98F2, 1:$A32A, 1:$A38C, 1:$A3C8, 1:$A3F8, 1:$A40F, 1:$A4FD, 6:$8CF7, 7:$C100, 7:$C226, 7:$C3FB, 7:$C7E4,
7:$CACC, 7:$CAE3, 7:$CB14, 7:$CB52, 7:$D65F, 7:$D8D0. Accepted because each decodes completely between neighbours, ends in
RTS/JMP or falls into known code, and uses only valid targets and game RAM. An indirect caller has not been excluded.

## Open questions (roles, not code/data status)
- Consumers of 1:$A967 (value permutation), 5:$A6C7 (set-bit counts), 5:$ACB0 (VRAM string), 6:$972C, 6:$A7AD, 6:$ADE2, 1:$93EE, 4:$9620, 0:$AE00.
- Meaning of roster ability nibbles and the trailing rows of each 4:$8420 team block; fourth byte of Anim_Frames.
- Main state 28/29 (5:$A8B8, scene row 5, then state $13 substate 7): no immediate-value writer of $1C to $047B was found by byte search, and patched
  entry gave identically garbled graphics from three snapshots. Purpose unknown; the "alternate ending" name is a guess.
- `tbl_*` extents come from neighbouring consumers/code; index ranges were not independently proven.

## Round 1 totals and rechecks
- ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). Per-bank counts are in progress.md; checkpoint r1-disassembly.
- Fetch coverage 14965 / 20647 instructions, saved as traces/r1-observed-contexts.json; `python3 analysis/tools/check_static.py` compares it with the walker.
- Largest unfetched code: 0:$8659, 1:$9797-$98B1, 1:$9C93-$9F88 (parts), 1:$A32A-$A455, 1:$A8A2-$A966 (password decode), 5:$9B05-$9D77,
  6:$83E2-$84D3, 6:$8BDE-$8D33, 6:$9B97-$9EB7, 6:$AD1D-$ADE1, 7:$DEC0-$DF8B. List them with `python3 analysis/tools/unobs.py`.
- The CHR Image decision rests on one overview render of all 32 banks, not on tracing the use of each tile.

## Round 1 redirect r1-a (2026-12-23)
Full record: redirect/r1-a/findings.md. Earlier text above is kept as written; these points supersede it.
- Main state 29 has an immediate writer, 7:$F0C8 (`A9 1D 8D 7B 04`), used as a marker inside SpeedGame_Run. State 28 has none. The scene's layout does not match any shipped tile set and CHR bank.
- The 20 routines without a caller: no stored reference exists. 7:$CB14 is called only by the dead group 1:$A32A-$A41B; 7:$D65F is unreachable; 7:$CAE3 is the only reader of 2:$B801.
- Table roles: 1:$A967 password values (read naturally); 5:$ACB0 text lines, not a VRAM packet; the others have no reader.
- Roster and pitching bytes: domains in redirect/r1-a/out/rosters.txt.
- 47 commentary corrections and three original bugs are ready as L-004 and L-005.

## Round 2 redirect r2-b (2026-12-23)
Full record: redirect/r2-b/findings.md. No map change and no counterevidence to the classification.
- Comment sample: 130 entries, 0 wrong, 3 imprecise.
- Original bugs seen in natural runs: soft lock on the two-player map (2:$BBE5); energy of a replaced pitcher saved to slot 0 (4:$AB98); in SPEED MODE the walked batter
  vanishes and runners gain a base at strikeouts (7:$F289).
- BounceSpin is always 0 when read (6:$B5EB). The pitchout chance is rolled twice. The demo can show one team twice.
- Seen: field shift, squeeze (both natural), 100-run ending (artificial score).
