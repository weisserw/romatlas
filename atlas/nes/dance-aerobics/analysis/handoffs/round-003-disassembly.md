# Round 3 disassembly handoff

- Scope: one disassembly pass consuming ready lead L009. Input pass-002 (state.json restored,
  byte-identical). No gameplay (not needed; r2-a1 already ran natural Level 3).
- Method: analysis/tools/regions_data.py evidence fix (round-2 copy at
  analysis/evidence/round-003/regions_data.round2.py) + annotate.py rebuild (scratch/observed.json =
  analysis/evidence/round-002/observed.json). 242 regions, 0 rejected, validate ok.
- Checkpoint: `pass-003` (maps/pass-003.json, generated/pass-003, analysis/pass-003-verification.json);
  verify ok, byte_identical true, map sha256 79432647612a74b5987f5cf05e6f022b74a3bd455a643c8cee7593c43f0043bb.
  analysis/state.json == maps/current.json.

ROM classification: 100.00% (98318 / 98320 bytes classified; 2 bytes unknown).

- Per bank (classified/unknown): header 16/0; PRG0-2 8192/0; PRG3 8191/1; PRG4-6 8192/0; PRG7 8191/1; CHR 32768/0.
  Kinds unchanged: Code 9442 (Observed 7840 / Static 1602), Data 34127, Padding 21981, Image 32768.
- Status: incomplete (2 unknown: $AEA2 file 0x6EB2, $F858 file 0xF868; round-2 rejection review stands).

## Leads
- Verified: L009. L010: documentation-only, no map change. Blocked (not retried): L002b, L003. Produced: none.

## Changed regions (commentary carry-over)
Only evidence metadata changed; offsets, lengths, kinds, provenance, labels and views identical to pass-002.
- file 0x6C17-0x6C22 (12 bytes, CPU $AC07-$AC12, bank 3) RoutineCounts: evidence now says count = 4 x list
  length except Level 3 = 8 x length (ClassRepeat[6]=$80, each move danced normal then mirrored; r2-a1 exp2.log).
- file 0x6C2B-0x6C2D (3 bytes, CPU $AC1B-$AC1D, bank 3) MoveList_L3: evidence now "length x 8 = RoutineCounts[3]".
Commentary (game.asm RoutineCounts/MoveList headers) was already correct; scaffold names/comments carry by address.

## Deferred
- Static code 1602 bytes reachability (L004), L005 optional sub-structure, L010 wording (commentary).
- Toolkit: no new toolkit issues found (TK-001..TK-004).
- Servers stopped (rpcd/serve for this workspace); scratch keeps observed.json, serve.stderr, empty.json.
