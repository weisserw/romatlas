# Round 2 disassembly handoff

Status: **complete for this pass. The ROM is incomplete: 3 bytes are unknown.**

## Scope
This was one disassembly pass. It reviewed the redirect r1-a proposals independently under
evidence-policy.md and applied them, then classified the remaining residual. Input was pass-001c
(63.49%). No emulator runs were made: the saved round-1 and r1-a observations were reused. The toolkit and
input/game.nes were not modified.

## Checkpoint and verification
- **pass-002**: maps/pass-002.json, generated/pass-002, analysis/pass-002-verification.json.
  - ok true, byte_identical true; map sha256 8516c2a3fbfe666301d9cf5b2143261b2a0b842a338c1b8b39bf23367e289daf.
  - map.validate ok; generate diagnostics are empty.
  - analysis/state.json and maps/current.json match pass-002.
- Intermediate checkpoint: pass-002a (97.01%, verified byte-identical), taken after batch 1.
- ROM classification: 100.00% (262157 / 262160 bytes classified; 3 bytes unknown).
- Code is 30,711 bytes (Observed 18,428; Static 12,283). Data is 100,374 bytes and CHR Image is 131,072
  bytes. Per-bank counts are in analysis/progress.md.

## Findings
- **Batch 1: the r1-a proposals (87,888 bytes).** Every generic-data range was re-checked with
  analysis/tools/round2/check_data.py, and no conflicts were found. The only flagged items were the
  power-on stub-view JMP $C096 artifact and the bank-5 text bound. The text bound was confirmed by the
  copy loop's CPX #$12.
  - L-001 was re-derived: the image is shifted +1 and its operands carry +1 (90 of 106). The only control
    value written is $1E, and no selector or trace ever maps bank 4.
  - L-010 code was annotated by observed and static runs.
  - The L-004 consumers were verified, and the L-012 block was decoded and split.
- **Batch 2: the residual (7,829 bytes).**
  - Handler data read by the newly classified code, including the text CONSTRUCTORS CHAMPIONSHIP, THEN
    PRESS START and RACE TERMINATED.
  - The L-005 screen data, classified as generic data from its visible content.
  - Small non-code runs.
  - L-009 as Data ZeroPageCodeImage. This is a narrowed claim: the ROM bytes are a copy source, and the RAM
    copy executes. TK-005 still blocks Code with an upload view.
  - 183 bytes of Static code fragments that have no caller. They include the debug-like PrintHexByte
    ($E920) with its HexDigitTiles table, and a joypad cursor at $C3E4 that is skipped by JMP $C424.
- **L-008 check.** No Static code contains BRK or invalid opcodes, and none of it is read as data by
  classified code.

## Per-lead outcomes (analysis/leads.json)
| Lead | Outcome |
|---|---|
| L-001 | verified: StaleFixedBankImage generic data (16,229 B) |
| L-004 | verified: 6 tables + BgPatchNull RTS (421 B) |
| L-005 | verified: residual 5,919 B as generic data (layouts not established) |
| L-008 | verified (automated consistency review only) |
| L-009 | verified: Data upload image (107 B), revisit if TK-005 is fixed |
| L-010 | verified: 2,568 B code + handler data |
| L-011 | verified: 25,741 B; TracksideAnimStepTable0-3 |
| L-012 | verified: 421 B (tables + code; some static, no caller) |
| L-013 / L-014 / L-015 | verified: 17,341 / 17,303 / 7,846 B generic data |
| L-003 | unchanged, deferred (gates no unknown byte) |
| L-016 (new) | 3 ambiguous single bytes |
| L-017 (new) | reachability of static fragments that have no caller (commentary wording, low priority) |
Nothing was rejected.

## Unresolved questions
- L-016 covers 3 bytes: bank 12 $8095 ($60), bank 12 $86DC ($60 after a JMP), and $C095 ($EA between the
  RTS at $C094 and ColdStart).
  - Each is one unreferenced opcode byte. Code would rest on legal decoding alone, and data has no pattern
    support.
  - Possible test: whether a stub-tail padding role can be supported. The older image in bank 8 holds
    "$60 $60 $EA" at the same place.
- Reachability is unknown for these static fragments: $FCC0, $FDBD-$FE0D, $AB56, $9147, $9FB4, $C3E4,
  $E920, $F243, $F2D0, $F4F6 and $F9BB.
- Several generic-data blocks have no specific layout: screen streams and bank 10/11 tables.

## Deferred work
- L-003 password entry and manual-transmission driving. They add reachability evidence only.
- Commentary must reconcile commentary/notes with pass-002. There are 244 new regions and labels, such as
  NmiMenuStateNN, NmiStateTable, SoundFx*, ZeroPageCodeImage and PrintHexByte.

## Toolkit
No new toolkit issues found. TK-005 was re-confirmed. See analysis/toolkit-issues.md.

## Artifacts
- Tools: analysis/tools/round2/.
- Stats: analysis/evidence/r2-stats.txt.
- Method: analysis/investigation.md, round 2 section.
- Checklist: analysis/scenarios.json (R2-REVIEW).

Scratch is unchanged apart from scratch/r2-check-data.json and scratch/daemon.log. Disk: 25 GB free.
