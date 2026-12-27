# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

Round 1 in progress. Frozen baseline verified by prepare. Bank-aware instruction, RAM and inline table review in analysis/r1notes.py. Pending integration and verification across the full image. See uncertainties.md for redirect questions.

## Round 1 handoff · pass-001

Current-source readability covered across the header, PRG banks 0–15 and CHR backing. All 1,388 review entries have source links and scope notes. The 2,465 unit records include portions of routines crossing evidence boundaries. Reviewed 22,541 instruction starts, 216 inline regions, the other data and padding, and the boundaries of all fourteen unclassified bytes. No classified interval deferred. The editorial audit remains pending for final cleanup.

The local editing pass used the instruction graph to find branch targets, call destinations, indexed reads, repeated arithmetic and register patterns. Detailed annotations cover the bank and interrupt contracts, palette and sprite upload, packed score conversion and restoration, field motion, runner slots, controller input and voice selection. Examples in source/game.asm include CallPrgA, UploadPalette, ReflectDoubleOffset, ResolveMotionComponents and LoadTrackVoice. Uncertain details remain mechanical, especially shared scratch, anonymous record fields, static-only callers and exact panel or layout semantics. See uncertainties.md for redirect questions. Preserve source/game.asm and review.json directly. The analysis scripts document round one and should not be reapplied over subsequent edits.

The configured verifier passed a fresh byte-identical rebuild against 785de8d16f3ca8009fddd5252068dbf17935743dfef758ebf1c9fca37ef491e7. See verification.json and refreshed reading-after.asm. Current and pass-001 map digests match. Source checks found no raw direct addresses in instructions, stale named data reader references or generated region labels. All code unit lengths account for their containing ranges.

## Round 1 final editorial acceptance · pass-001

Current map and state match the frozen baseline byte for byte. Retained prior coverage of the header, all 16 PRG banks, CHR backing and unknown boundaries. Checked review inventory, assembly symbols and all remaining routine introductions beginning with Run or Set. Revised over 250 notes, including runner offsets, result parity, timed title fades and the high-byte-first PPU destination at $24C3. Added ten units for two queue lists and eight sprite layouts. See DrawRunnerMarkers, RosterBorderPieces, AppendQueueRecords, FadeTitleBankEffect and FinishTitleFade in [source](source/game.asm). Original source line numbers are unchanged.

[Final audit](audit.json) passed with 1,388 reviewed regions and 2,475 reviewed units. The [fresh rebuild](verification.json) matched the original SHA-256 and the [reading copy](reading-after.asm) was refreshed. No deferred classified intervals. [Remaining uncertainty](uncertainties.md) includes shared RAM roles, some table divisions and 14 isolated bytes. Structural coverage stays at 393218 of 393232 bytes.
