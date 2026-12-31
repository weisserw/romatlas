# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 · pass-001 commentary complete

Prepared once from the verified map. Both frozen inputs still match current.json
and state.json. Reviewed all 303 inventory entries across the 65,552-byte image,
including 11,916 code bytes (5,673 starts), 53,634 classified non-code bytes
and two explained unknowns. The 214 routine and data units occupy 347 range
records split at evidence boundaries. The inventory check found contiguous
coverage and valid source links. No outstanding current-source ranges.

Representative checks in [source/game.asm](source/game.asm) and the refreshed
[reading copy](reading-after.asm) follow.

- Lines 1504 and 1690 show the CHR port's buffered transfer and the separate
  number pool with collision probing. Lines 2986–3085 explain fractional
  motion, overflow and the three-substep flight.
- Lines 3620 and 4003 cover note flags, hardware ownership and the repeat
  slot. Lines 4817 and 5503 follow glyph flags and the sparse MMDDYY input.
- Lines 7584–7735 connect spread position, suit, reversal and message choice
  to line breaking. Lines 8583–8662 follow checkpoints, the 24-bit lookahead,
  tree traversal and cursor update. Lines 8154–8224 cover sprite overrides.
  Reading-copy review corrected a mistaken association between a PPU row
  address and the compressed stream and distinguished the zero-based slot
  used by the decoder from the one-based position used at display time.

[Verification](verification.json) passed byte for byte after edits.
ROM SHA-256 5fa086f2928ed38c9f322a70b20a560fa8cb2730ba4ae3008aea95e49c45e487.
The independent source is authoritative. The analysis/comment1 files record
the original one-time transformation for this baseline only. Do not rerun them
over later edits. Final editorial audit remains pending. [Uncertainties](uncertainties.md)
lists both redirect questions and the limits of static interpretation.

### Round 1 · Final editorial acceptance

[Editorial findings](editorial-audit.md) include corrections to frame timing
and the clipping explanation. No instruction, layout, symbol or map changed.
[Audit](../analysis/commentary1-audit.json) passed for all 303 regions and
347 unit fragments with a byte-identical rebuild and updated reading copy.
Two unexplained structural roles remain explicitly marked unknown.
