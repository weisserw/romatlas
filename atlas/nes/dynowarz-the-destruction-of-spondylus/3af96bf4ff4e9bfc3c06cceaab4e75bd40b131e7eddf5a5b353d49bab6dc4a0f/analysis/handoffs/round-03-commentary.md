# Round 3 commentary handoff (final editorial acceptance)

- Input: checkpoint **pass-004** (map sha256 50f3236a..., 100.00% classified, 0 unknown, 763 regions).
- Status: **complete**. All classified source meets the naming/comment standard. A fresh verify
  is byte-identical, the reading copy is refreshed and the final audit passed.
- Verify: `commentary.py verify` -> ok, byte_identical true (commentary/verification.json).
- Audit: `commentary.py audit` -> ok, byte_identical true, 763 reviewed regions, 1101 reviewed
  units, editorial_audit reviewed (commentary/audit.json). The audit also refreshed
  commentary/reading-after.asm.
- Classification is unchanged by commentary (100.00%).

## Rebase
- The map had changed (f5249e70 -> 50f3236a). The whole round-2 commentary was moved to
  analysis/round-2/commentary, with copies of tools/cmt (tools-cmt) and cmt_labels/linephys json.
  Then `commentary.py prepare` built a fresh baseline.
- The notes (commentary/notes/*.txt) were re-applied by tools/cmt/gen.py. The result was
  byte-identical before any edit, so names, comments and review credit carried by physical key.
  Only the affected notes were rewritten.
- Resume instructions are unchanged (commentary/progress.md): edit the notes, then run gen.py,
  verify, review.py and read. Do not run b4tables.py.

## Scope / changes
- Bank 0: removed the wrong "stage data" and "does not match any other bank" notes. Bank 0 is
  now described as an older build of bank 1, differing by a 7-byte insertion in bank 1 at $82D3.
  B0_HiddenItemCountPtrs/ListPtrs are rendered as .word tables. StaleCopy_Bank0 ($84F1-$9FFF)
  and StaleCopy_Bank0Hi ($A000-$BFFF) are labelled as the stale CHR ROM image; B0_UpperData is gone.
- Sound:
  - SndCmd_SetTimer ($F6) is now noted as observed.
  - UnrefSndSub1-3 ($8FCA-$9027) are three $FB-terminated noise sub-streams, and UnrefSndStream
    ($A590-$A5B2) is one $FF-terminated stream. Both are described as unreferenced, not dead.
  - ChannelRoutines is now `.word` with new *_ReadStep labels; these are the resume points at
    each channel's `jsr ReadChannelByte`.
- Scene end (a concrete defect fixed):
  - The table entries at $E9EA had been described as DinoSectionEnd. They are actually a bare
    `jmp SceneEndReturn`, now labelled SceneEndNone.
  - DinoSectionEnd is reached only from BossSceneEnd.
  - The comments for StageIntroEnd, BossSceneEnd and StageClearScreen were rewritten. The last
    is the PASS WORD screen seen in the boss runs.
- L-019 splits (23 regions -> 81 pieces): every new boundary was checked. No flow broke, no
  prose was duplicated and no "unused/unreferenced" claim conflicts with the new coverage, so no
  labels changed. The source header now explains Observed/Static and the RAM-patched routes.
  review.py's part-unit summaries were reworded.
- commentary/uncertainties.md was updated: bank-0 correction, $F6 observed, framing of the
  unreferenced streams, kind $18 as boss core, and a round-3 section.

## Unresolved meanings
- Unchanged from round 2: enemy identity per kind, picture contents, hitbox fields and
  weapon-icon internals.
- Which track, if any, used the unreferenced streams.
- How the scene-5 boss rooms hand control back to BossSceneEnd, and when its SceneIndex $1E
  test can be true. This was not traced in detail.
- Reachability of the unreferenced bank-4/fixed fragments.

## Remaining gaps
- None in classified source. Branch labels stay address-based locals by design.

## Questions for redirect
- None blocking. An optional bounded check is to trace the scene-4/5 boss exit through
  CheckSceneExit -> SceneEndHandlers. Record PrevSceneIndex, SceneIndex and the handler taken;
  this would confirm the SceneEndHandlers notes.
- No new toolkit issues (TK-001..TK-004 unchanged).
