# Round 3 redirect handoff (attempt r3-a1)

Input checkpoint **pass-003** (maps/pass-003.json, sha256 bb8f758d...924e, 581 regions); map/state/source/ROM
unchanged by this phase. Classification 65549/65552; unknown: $964f (phys 5727, L-016), $9bf3-$9bf4 (phys 7171-7172, L-001),
both fixed PRG0 (CNROM 32K, no bank ambiguity). Research dir analysis/redirect/r3-a1/ (span_scan, layout_scan,
ptr_recheck .py/.txt; leads backup leads.before.json). Leads pass "round-3 redirect r3-a1". r2-a1 records untouched.

## Re-examination (premises of the r1/r2 rejection, retrieved: r2-a1/idiom_scan.py, round-2-redirect.md review)
The r2 rejection treated both as *bare* unreferenced RTS values and never tested the concrete data competitors
(inline data, table head, fill, alignment padding) or the routine-interior position. Corrected inference:

**$964f (L-016) -> ready, medium.** Independent constraints:
1. span_scan: of all relative branches in accepted PRG code exactly ONE spans any non-code byte:
   DrawHudStatus `beq @byFrame` $963b->$9650 over $964f. The byte lies inside one routine's own control-flow extent.
2. layout_scan (A): all 52 code-sandwiched PRG data regions precede a global routine entry; this ROM has no
   inline-data-inside-routine idiom, so a data reading would be unique and has no consumer.
3. Value = rts, the routine's own epilogue (all paths already return via @oxygenBar..rts) - redundant-epilogue
   pattern as accepted in L-003. $60 is not a fill value (10/13941 PRG data bytes, never in runs; fills are $00).
4. No alignment practice (37/576 region starts 16-aligned, ~chance) - $9650's alignment is not padding evidence.
5. ptr_recheck: no word, lo/hi immediate pair, entry of 17 split lo/hi tables, or rts-trick (addr-1) form; no pha/rts trick in ROM.
   Bounds exact (jmp ends $964e; @byFrame $9650).
Claim: Code/Static 1 byte, reachability unresolved (not Observed, not "dead").

**$9bf3-$9bf4 (L-001) -> ready, low, separable.** Data competitors now each falsified by primary artifacts:
table head (3 HexDigitTiles consumers index forward from $9bf5 with non-negative domains 0-9/0-15; table values
$01-$24, $60 outside), fill ($60 never in runs; fills $00), alignment ($9bf5 unaligned; no practice). Code side:
exact decode, identical to QueueHexByte's preceding rts (duplicate epilogue, cf. L-003), within the unreferenced
debug-helper cluster. Weakness (reviewer may reject independently): routine/table boundary is where data normally
sits in this ROM and rts;rts never occurs in accepted code. If rejected, record the failing premise; keep unknown.

Recipes: in analysis/leads.json (re-run the three r3-a1 scripts with python3 -I; map.annotate phys 5727 len 1 and
phys 7171 len 2 Code/Static with "no known entry; reachability unresolved"; commentary replaces the Unknown notes).

## Other avenues triaged (no structural prospect)
SoundInstruments 27-28, SoundDataTail_90AB, DataTail_FFB5, BarTiles tail, L-006/007/009: all bytes already classified;
only semantic naming remains. 2-player unavailable; all gameplay milestones incl. ending visited - runtime cannot
classify unreferenced bytes. No toolkit issues.

## Rejection review
Not terminal: a corrected inference exists (above). If disassembly rejects L-001 while accepting L-016, the residual
2 bytes' review = this section's L-001 weakness; then expect terminal incomplete.

## Recommendation
**another cycle**: disassembly independently reviews L-016 (then L-001) -> commentary re-keys -> redirect.
