# Round 1 disassembly handoff

- Scope: one easy-gain disassembly pass on a fresh workspace (MMC1, 128 KiB PRG, CHR RAM).
  - It established the baseline, observed boot, intro, ride select and all five stages, and ran static closure.
  - It classified data in these areas: tiles, DPCM, fills, vectors and observed reads.
- Checkpoint: **pass-001b** (maps/pass-001b.json, generated/pass-001b). Verification: analysis/pass-001b-verification.json, byte_identical=true.
  - The intermediate checkpoint pass-001 also verified.
- ROM classification: 66.81% (87580 / 131088 bytes classified; 43508 bytes unknown).
- Status: incomplete. Per-bank counts are in analysis/progress.md under "Round 1 disassembly".

## Findings
- Banking:
  - The fixed bank is 8K 14/15. Bank select is $E70F, with the current bank in $25.
  - Stage banks: river 12/13, car 4/5, maze 6/7, space 8/9, final cave 10/11, menus/intro 0/1, CHR loader 2/3.
- Dispatch:
  - Mode dispatcher: $E645, using $01 and table $E681.
  - Per-bank state tables: dispatched through `jmp ($0026)`.
  - Object two-level handler lists: dispatched through `jmp ($0011)`.
- Graphics: the $EC50 CHR copier reads count-prefixed tile blocks. The bank 2/3 and bank 0 tables chain exactly.
- DPCM: table at $C000, samples at $C040-$CFFF.
- Details and the evidence policy applied: analysis/investigation.md.

## Unresolved questions / deferred work (leads in analysis/leads.json)
- L001: sound engine period table and music streams. The fixed bank has about 3.2 KiB at $D349 plus $E000-$E58F, and every stage bank has a music tail.
- L002: object handler list lengths for 16 fixed-bank lists and the bank 8 and bank 10 lists. These need state-domain proofs.
- L003: bank 0 NEWS FLASH and key text, plus the remaining menu code.
- L004: stage level/map tables at gap starts referenced by stage code. The odd 8K banks 7, 9 and 11 are still largely unknown.
- L005: bosses, key award and ending not reached. Try a $01 mode transition or $02EB edits.
- L006: the river stage dead end, which is blocked for random play.

## Leads
- Consumed: none, because none existed.
- Produced: L001-L006.

## Scenarios visited
- S1-S8 in analysis/scenarios.json. S7 (final cave) was entered artificially with $0019=4.
- Deferred milestones: bosses, keys and the ending.
- Snapshots and traces: analysis/evidence/round-1/. Tools there were run from a former workspace scratch/ directory, so adjust their paths before reuse.

## Toolkit issues (analysis/toolkit-issues.md)
- TK-001, confirmed bug: discover `budget` vs `max_instructions`.
- TK-002, missing feature: MMC1 discovery stops at every JSR.
- TK-003, missing feature: traced stepping is about 20x slower.
- TK-004, suspected missing feature: Read events carry no dummy-read flag.
- None of these is blocking.

## Resume point
The pass is complete; no interrupted work remains. The next phase starts from checkpoint pass-001b with analysis/state.json loaded.
