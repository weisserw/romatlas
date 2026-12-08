# Final editorial audit (round 4, checkpoint round-04-fallback)

Result: `commentary.py audit` PASSED — ok, byte_identical=true, reviewed_regions 529/529,
reviewed_units 895/895, editorial_audit=true; reading copy refreshed. Independently re-run by the
coordinator with the same result. source/game.asm sha256
d2f91afa1a479968270f3b5e8816bf72ab101a40a57c41406b9e51b3c6af50cb.

Findings fixed in the strict pass (details: analysis/handoffs/round-04-commentary-final.md):
1. Stale "two unknown bytes (left unknown)" note at $8512 replaced with the manual-fallback note
   (label Bank3_Unk8512; see analysis/manual-fallback.md).
2. SetCameraFromTable header: "probably respawn points" replaced by its actual callers.
3. ObjType0E_Carrier header: leftover "Down??" corrected to Up (JoyHeld bit 3).
4. 289 generic data-unit summaries in review.json replaced by their enclosing source notes.
5. Three bank-5 pointer-table summaries now quote the format note instead of ledger prose.

Spot checks across all 8 banks: no TODO/"??" markers, 0 auto names, 0 raw absolute operands,
uncertain meanings stated tentatively, no completeness or compatibility claims. Open meanings are
listed in commentary/uncertainties.md. The audit measures inventory and fidelity; the editorial
judgement above is the agents' review.
