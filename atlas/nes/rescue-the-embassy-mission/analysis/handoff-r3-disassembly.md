# Handoff: round 3, disassembly (pass-003)

Status: finished. ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown). File 0x1C2E5 is still unknown, so classification is not complete.

- Map: maps/current.json = maps/pass-003.json = analysis/state.json, SHA-256 e470f32128bd8c4185ea56a2b131d8fef9a77c493427784459aac84e9e13a65a.
- Rebuild byte identical (analysis/pass-003-verification.json). generated/pass-003/game.asm equals generated/pass-002/game.asm, SHA-256 45673d46...e0f4.
- maps/pass-002.json is unchanged. commentary/ was not touched and is still keyed to it.

## What changed

Only `views` and `evidence`, in 284 of 2100 regions: all 283 bank 7 code regions and 6:$90A4. Exact list: analysis/r3/changes.json.

| Bank at $8000 in the new views | Regions |
| --- | --- |
| One bank | 151 |
| One view for each bank a caller uses | 9 |
| Unspecified (null), $8000-$BFFF is not read | 118 |
| Unspecified (null), no caller found | 5 |

The views of 74 regions stay as they were, because bank 0 is right for them.

## Review of LEAD-08

Accepted with these amendments:

- **View:** 7:$E600 (MainLoop) gets bank 6. The proposal left it unspecified, but every path to it has bank 6 mapped.
- **Evidence text, 17 other regions:**
  - $EBDC, $F58B, $F592, $F5A8, $F5BB, $F5D1: bank lists were missing or incomplete.
  - $EB00, $EBA0, $EBB4, $EBC8: the unknown bank comes from reset, not from the NMI handler. The first three also store to mapper addresses inside $8000-$BFFF.
  - $EEBC, $F581, $F59A, $F5A0, $F5FE, $F61C, $F826: wording.
- **Room view note at 7:$C17D:** the largest entry of 6:$94C0 is 58 ($3A), not 59. The conclusion is the same.

Derived again in this pass, with analysis/r3/bankcheck.py unless noted:

- The bank set of all 283 regions. The script executes the bank helpers as code and changes the bank only at the write at 7:$EBE4. Of the seven differences, six are helpers the redirect script skipped and one is $FDE9, which mine skips. $FDE9 was checked by hand: its only caller, 7:$F758, runs with bank 3.
- No conflict with the traced banks at 3,453 instructions. The other 67 are in helpers the script treats as single steps.
- Where the pointer in $1E/$1F is set for $C011, $C041, $C4AF, $F057 and $F0AA, and the far-call numbers for $F639.
- By reading the source: every indirect read and every operand in $8000-$BFFF in bank 7, which covers the 17 one-bank, 9 caller-selected and 5 callerless regions.

Taken over: the 3,520 traced observations. Shared by both scripts: the instruction walk, the inline table lengths and the decoder.

## For commentary

**Reuse unchanged:** all names, comments, notes, source and unit records. In a temporary copy, the commentary builder run on pass-003 gave the current commentary/source/game.asm byte for byte (SHA-256 ff12402f...7441).

**Carry over:**
1. Key the commentary to the new map: commentary/baseline.json, commentary/phase1-state.json and the hashes in the manifest.
2. In review.json, refresh the `phase1` copy of `views` and `evidence` for the 284 regions in changes.json. Their summaries stay valid.
3. Optional: remove the lines `B C2D6 2` and `B C3C8 2` from tools/commentary/names_b7.txt. The map now has bank 2 there, and the source is the same without them.

The note in commentary/uncertainties.md that room view 59 is not used is correct.

## Not done

- No gameplay was run; analysis/scenarios.json is unchanged.
- File 0x1C2E5 was not reopened; the r1-a1 review stands.
- No ready lead remains.
- Scratch: uncited logs, lists and one-off scripts from earlier rounds were deleted. Snapshots and files named by scripts or records were kept.

Toolkit: no new issues found; see analysis/toolkit-issues.md for the three earlier ones.
