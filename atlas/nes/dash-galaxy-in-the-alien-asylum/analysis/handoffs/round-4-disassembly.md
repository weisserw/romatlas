# Round 4 disassembly handoff (pass-004)

Input pass-003 (state restored). Output checkpoint **pass-004**: maps/pass-004.json (sha256 2df7962b...6281, 582 regions),
generated/pass-004, analysis/pass-004-verification.json ok/byte_identical. map.validate ok; state.json saved; maps/current.json exported.

ROM classification: 100.00% (65550 / 65552 bytes classified; 2 bytes unknown). Rounded; status **incomplete**.
Per bank: PRG0 3512 Obs + 508 Static code / 4170 data / 2 unknown; PRG1-3 and CHR unchanged (0 unknown).

## Leads
- **L-016 verified**: $964f (phys 5727, 1 byte) Code/Static `rts`, region id 589, ctx prg_banks [0,1,2,3]. Redundant return inside
  DrawHudStatus after the bomb path's `jmp @oxygenBar`, spanned by the routine's own `beq @byFrame` (only such non-code byte in PRG);
  no inline-data idiom, fill, alignment or pointer role. Reachability unresolved (not Observed/dead).
- **L-001 rejected**: $9bf3-$9bf4 (phys 7171-7172) stay unknown. Confirmed data-role negatives (HexDigitTiles anchored at $9bf5:
  entry 0 = $1b matches QueueTwoDigits digit base; forward-only consumers; no reference; not fill). Failing premise: falsifying
  specific data roles is not positive code structure. Bytes lie outside any routine's control-flow extent, at a code/table boundary,
  rts;rts is unprecedented in accepted code, and the ROM contains unreferenced orphan boundary bytes ($90ab, $ffb5); code vs orphan
  non-code is materially ambiguous. Reopen only with a new positive code constraint.

## Commentary re-key
- New region 589 ($964f) inside DrawHudStatus: replace the Unknown note with a label/comment (redundant rts, reachability unresolved).
- $9bf3 Unknown note: cite pass-004 L-001 rejection (no longer "ready").
No other regions changed (581 -> 582).

## Rejection review (terminal candidate)
Claim: $9bf3-$9bf4 = two duplicate `rts` (Code/Static). Decisive evidence: r3-a1 ptr_recheck/layout_scan, HexDigitTiles anchor.
Rules out: table head, fill, alignment, pointer target. Does not rule out: unreferenced orphan non-code leftover. Strongest competitor:
orphan generic bytes (precedents $90ab, $ffb5). No independent positive code constraint exists (unlike L-016 branch span, L-015 skip arithmetic).
Expect terminal incomplete with 2 unknown bytes unless redirect finds a new positive constraint.

No gameplay (all milestones visited). No toolkit issues found this pass (TI-001/TI-002 unchanged, analysis/toolkit-issues.md).
