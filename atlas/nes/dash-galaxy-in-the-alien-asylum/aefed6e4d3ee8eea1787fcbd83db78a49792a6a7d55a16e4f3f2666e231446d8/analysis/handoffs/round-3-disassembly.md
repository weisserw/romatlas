# Round 3 disassembly handoff (pass-003)

ROM classification: 100.00% (65549 / 65552 bytes classified; 3 bytes unknown). Rounded - status **incomplete**.

- Input pass-002 restored from analysis/state.json. Applied by analysis/pass-003/apply_pass003.py.
- Checkpoint **pass-003**: maps/pass-003.json (sha256 bb8f758d46672ef89a44f1ee441efb21bf03b4e9fbe909810b904fed517a924e),
  generated/pass-003, analysis/pass-003-verification.json ok/byte_identical. map.validate ok; maps/current.json = pass-003 (581 regions).
- Per bank: PRG0 3 unknown ($964f, $9bf3-$9bf4); PRG1-3, header, CHR fully classified. Details in analysis/progress.md.

## Lead outcomes
- L-014 verified/applied (0 bytes): sound_extent.py re-run clean.
- L-015 verified/applied: $e7c0 `iny` Code/Static (orphan skip-from-dy entry before @skipPiece; SprBaseYHi never read).
  Reachability unresolved (no known entry); do not label Observed or dead.
- L-016 ($964f) and L-001 ($9bf3-$9bf4): not revisited; prior rejection review stands.

## Region ID / boundary changes for commentary re-keying (tools/cmt/ann/*.txt, tools/cmt/gen.py)
- Removed region id 15 (phys 932, len 3352, $8394-$90ab generic data). Replaced by:
  573 SoundDurationTable $8394+16; 574 SoundChannelClearMask $83a4+8; 575 SoundChannelBit $83ac+6;
  576 SoundPeriodTable $83b2+28; 577-580 SoundTrackTable0-3 $83ce/$8406/$843e/$8476 +56 each;
  581 SongPhraseTablePtrs $84ae+56; 582 SongPhraseBases $84e6+56; 583 SoundInstruments $851e+232 (records 27-28 unselected);
  584 SoundTracks $8606+515; 585 SoundPhraseTables $8809+230; 586 SoundPhrases $88ef+1980; 587 unlabelled generic $90ab+1.
  (Commentary already split some of these in source; align with map region boundaries now.)
- New region 588: Code/Static phys 26576 len 1 ($e7c0, PRG3) - previously Unknown. Replace the "Unknown ... Probably dead code"
  comment in 01/09 ann files with a label (e.g. @skipPieceFromY) and an uncertainty note; mention SprBaseYHi has no reader.
- No other regions changed.

## Next
- Commentary: re-key the above, then redirect. Remaining 3 bytes are expected to be terminal-incomplete unless new evidence
  (orphaned-state or format constraint) appears for $964f / $9bf3-$9bf4.
- Toolkit: no new findings (analysis/toolkit-issues.md, TI-001/TI-002 unchanged). No gameplay this pass (all milestones visited).
