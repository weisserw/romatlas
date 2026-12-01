# Round 1 commentary handoff

- Status: complete (current-source readability). Final editorial audit not run (reserved for
  final acceptance); classification unchanged (99.99%, 13 unknown bytes).
- Input: pass-001 (maps/current.json = analysis/state.json, map sha256 e21613d3...).
- Workspace: commentary/ (prepared this round). Source: commentary/source/game.asm (7201 lines).
  Reading copy (refreshed): commentary/reading-after.asm. Frozen before/: unchanged.
- Verification: `commentary.py verify` -> ok, byte_identical true (fresh run after the last edit).
- Scope covered: all 242 scaffold regions reviewed in commentary/review.json (477 units:
  routines per code region, labelled tables per data region); editorial_audit pending.
  All routines/branch targets have descriptive labels (no address-only labels remain), RAM/
  hardware/MMC1/table operands are symbolic (range-scoped aliases for reused scratch cells),
  routine/format headers explain mechanics and bank context; uncertain roles are written as
  tentative prose.
- Tooling (local, not toolkit changes): analysis/tools/cm_build.py regenerates source from
  before/game.asm + analysis/tools/cm_notes.txt (all names/comments live there);
  analysis/tools/cm_review.py refills review.json. Rebuild + verify after editing the notes.

## Examples (source lines)
- Scheduler/task blocks: game.asm:6827; NMI: 7004; Power Pad read/decode: 6355.
- PPU string format: 5938; sound command table and handlers: 630; note bytes: 1048.
- Dance engine sequencer: 3211; pose judging: 4111; session end + RTS continuation: 4775.

## Unresolved meanings / structural questions for redirect (see evidence-policy.md)
1. L001 $B14E-$B154 (file 0x715E-0x7164, banks 2/3): SessionEnd pushes return address $B14D
   ($B13B-$B140) then RTS-dispatches SessionResultHandlers ($B15C); each handler loads the next
   GameState into A and returns, so execution resumes at $B14E (`sta $25`...). Independent
   constraints: stack/control contract (pushed return word), consumer semantics (handlers return
   1/3/6 in A), contiguous decode ending in RTS before $B155. Proposed: Code/Static, context banks
   [2,3,6,7]. Strongest competitor (data) has no consumer.
2. L002 $AE9E-$AEA2: DrawPadMarkers ($AE73-$AE7D) passes pointer $AE9E to DrawOnePiece, which
   reads exactly 4 bytes (WritePiece). Proposed: $AE9E-$AEA1 Data (sprite piece); $AEA2 stays
   unknown unless a consumer is found.
3. Menu mapping: static tables give choice index -> GameMode 0/3/1/2, Level 0/$80/8/0; Pad
   Antics (Level bit 7) seems reachable only via a failed Pass Stamp, conflicting with the
   gameplay note. Bounded check: from the menu press each row-1 button, record $26/$29 and
   whether task 1 enters $9CEC.
4. L005 refinement candidates: dance tables inside Sound_Data ($98A4-$9B81) and Pad Antics
   tables ($A519-$A65E) now have consumer labels; sub-structure split remains optional.
5. L003 $F858 and L004 static-only routines (Multiply8 $F99A, DrawSpriteDefXY $FA5B,
   Mmc1WriteChr1 $FD41): documented as caller-less; no new evidence.

## Remaining gaps
- None for current-source readability. Open semantics listed in commentary/uncertainties.md.
