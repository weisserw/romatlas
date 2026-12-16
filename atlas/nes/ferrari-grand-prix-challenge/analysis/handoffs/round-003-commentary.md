# Round 3 commentary handoff

Status: **complete** for the current-source readability scope. This is not final editorial
acceptance (editorial_audit stays pending). Whole-ROM classification is separate: 1 byte
remains unknown (bank 12 $86DC, L-019).

## Checkpoint and preservation
- Baseline: pass-003. maps/pass-003.json, maps/current.json and analysis/state.json are equal
  (sha256 80af6b78...). Classification: 100.00% (262159 / 262160).
- The map changed, so the complete round-2 commentary was first copied to
  analysis/round-2/commentary/ (checked identical with `diff -r`; README added). The working
  directory was then moved to scratch/commentary-round2-moved/ (not deleted), and
  `commentary.py prepare` built the fresh baseline (889 scaffold entries, byte_identical true).
- Round 1 stays in analysis/round-1/.

## Carry-over
- notes/*.txt, tools/*.py and uncertainties.md came from round 2. Notes are keyed by physical
  bank:cpu.
- Map diff pass-002 -> pass-003:
  - two new 1-byte Code regions: phys 98469 (bank 12) and phys 114853 (bank 14);
  - seven regions went from Static to Observed: bank 4 $95DB; bank 6 $97AE, $996A, $9DFB;
    bank 7 $A0DF; bank 12 $844A, $8792;
  - nine partly fetched regions got new evidence text only.
- No boundary moved. tools/check_notes.py reports no orphaned key, so every name and
  comment landed on its original bytes. Only the records for the three L-016 bytes were
  invalidated and rewritten.
- Provenance check: no source prose claimed the upgraded regions were unobserved. The
  generated region headers now show "Observed". The round-2 uncertainty line saying the
  identified screens were never seen in a trace was stale and has been revised: states
  5/9/17/19 ran in the r2-a restart-code session.

## Edits
- New notes/07-round3.txt:
  - `ResetStubCopy16k_6_OldRts`: a vestigial RTS of the older stub include, shown by the
    bank-8 comparison; unreferenced and unfetched.
  - `ColdStartNop`: in the older layout the stub's JMP $C096 landed on this NOP; in this
    build it is skipped.
  - A revised note for the bank-12 filler at $8096.
- Unknown-byte note (tools/annotate.py) and review summary now cite L-019. They explain that
  the orphan-RTS and padding readings are equally supported and say what would decide it.
- HEADER now says pass-003 / 1 unknown byte. State19_ContinueOrSave notes the r2-a run.
- uncertainties.md and commentary/progress.md have a Round 3 section.

## Verification
- `commentary.py verify`: ok true, byte_identical true (game.asm sha256 84852dca...).
- Reading copy refreshed with `commentary.py read` (commentary/reading-after.asm).

## Scope and counts
- All 524 code regions (30,713 bytes), 332 data regions, 32 CHR units and 1 unknown byte.
- review.json: 889/889 entries status=reviewed with summary and source; 874 units.
- About 21,040 source lines.

## Readability assessment
- Unchanged from round 2 apart from the new bytes: good at routine level everywhere.
- Branch-level comments in the long pit-stop and grid-list handlers cover the main phases only.
- A few RAM names are still address-based (RoundVar006B, Var_063F...), and some State21/State09
  operands are raw.
- Generic data blocks have role notes only.

## Unresolved meanings
See commentary/uncertainties.md: ChampData384/3C0 layout, the state-14 animation, the
pit-stop sprite reading, state 15, where the race scenery rows are drawn, table extents past
region ends, and the L-017 fragments (statically unreachable only).

## For redirect
- **L-019 ($86DC).** Nothing new from commentary. A reference, an opcode fetch or a second
  build of the sound driver would decide it; it is expected to stay terminal.
- The optional split of the nine partly observed regions has no commentary impact.

## Remaining gaps
None in the current-source readability scope. Not done: final editorial audit; L-019.
No toolkit issues (analysis/toolkit-issues.md unchanged).
