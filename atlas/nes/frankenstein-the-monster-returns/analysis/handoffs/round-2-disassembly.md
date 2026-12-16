# Round 2 disassembly handoff: COMPLETED (classification 100%, ROM not yet complete)

- Input: `round1-disasm-final` (96.33%, 9,633 B unknown) + redirect r1-a1 (RD1-L01..L07 ready).
- Checkpoint: `round2-disasm`. Files: maps/round2-disasm.json, generated/round2-disasm,
  analysis/round2-disasm-verification.json (ok, byte_identical, map sha256 66f9b219...).
  analysis/state.json saved; maps/current.json exported and validated.
- ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
- Code 60,860 (Observed 5,536), Data 70,228, Image 131,072. Per-bank table: analysis/progress.md.

## Lead outcomes (analysis/leads.json)
- RD1-L01..RD1-L07: verified and annotated after independent checks (analysis/round2-tools/v_l0*.py).
  Narrowed: the end of DemoInputScript is not claimed (DemoReadInput index < $F0 reaches into the
  following $00 run). Stale-fill (L03) is an interpretation; the classification is generic data.
- Correction: bank 2 $8D1E-$8D40 is statically reachable (BNE $8D1C -> BEQ falls through with Z
  clear), so it is not a dead else-body. A round-1 sa.py memoisation flaw caused this miss.
  prune_check.py shows it is the only affected branch.
- RD1-L08: still ready for commentary. It has new items added (see leads.json).
- 71 regions annotated and 5 round-1 regions removed (66 more regions in total). Some carry map labels: SndPeriodTable, SndChannelBit/Mask/Type,
  SndVibratoShapes, SndEnvelopeShapes, SndVolumeScale, Bank2ObjFrameListTable/FrameLists/Frames,
  PasswordLetterTiles/Values, StoryInit_Scene7, StoryScene7Palette, CutS1_InitPart5,
  DemoInputScript, DemoRecordInput, DrawMetaspriteScreen. Table regions $9971/$ABF4 are left
  unlabelled in the map because commentary already names them StoryScreen_InitTable and
  CutS1_InitTable.

## Next
- Commentary: document the new regions and apply RD1-L08. The current source/review must be
  regenerated for round2-disasm.
- Then the final editorial audit and byte-identical verification. Do not declare completion before
  both are done.
- Open semantics only: R1-L11 and R1-L12. Natural reachability of $AC90 and of the RD1-L07 fragments
  is unresolved, which does not affect classification.

## Notes
- No gameplay was run in this pass; S13-S16 were reused. No server is left running.
- Toolkit: no new toolkit issues found; TK-001..TK-003 are unchanged (analysis/toolkit-issues.md).
- The pre-pass store is identical to maps/round1-disasm-final.json, so no extra backup is kept.
