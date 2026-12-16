# Round 1 disassembly handoff

**Scope:** first disassembly pass on a fresh workspace. Covered: baseline, static discovery from the
vectors, indirect-table targets, unreferenced code fragments, data/padding/CHR classification, and
broad gameplay coverage (title through the ending) using a RAM room-warp.
Game: Cybernoid: The Fighting Machine (Acclaim 1989, NTSC, CNROM, PRG fixed).

**Checkpoint:** `pass-001`. The map is in `maps/pass-001.json`, the generated source is in
`generated/pass-001/`, and the report is `analysis/pass-001-verification.json`. Internal state is in
`analysis/state.json` and the export is in `maps/current.json`. Baseline: `maps/baseline.json`.

**Verification:** passed. map validate is ok, generate is ok, and verify returned `byte_identical: true`.

ROM classification: 99.99% (65546 / 65552 bytes classified; 6 bytes unknown).

T is the whole physical iNES file: the 16-byte header, 32768 PRG bytes and 32768 CHR bytes. C counts the
non-Unknown regions in the internal map. Status: **incomplete** because 6 bytes are still unknown.

| Area | Code Obs | Code Static | Data | Padding | Image | Unknown |
|---|---|---|---|---|---|---|
| Header | 0 | 0 | 16 | 0 | 0 | 0 |
| PRG bank 0 ($8000) | 5158 | 2981 | 49 | 0 | 0 | 4 |
| PRG bank 1 ($A000) | 3494 | 3317 | 1381 | 0 | 0 | 0 |
| PRG bank 2 ($C000) | 0 | 0 | 8192 | 0 | 0 | 0 |
| PRG bank 3 ($E000) | 1540 | 1812 | 4775 | 63 | 0 | 2 |
| CHR banks 0-3 | 0 | 0 | 0 | 0 | 32768 | 0 |

There are 496 regions. Observed provenance means an actual opcode fetch was seen, often in an artificial
RAM-warp state, so it is not a claim of natural reachability. Execution coverage is 6877 opcode addresses.

## Findings
- 18302 code bytes come from static closure of RESET $8000 and NMI $8003, plus the hand-decoded `jmp (zp)`
  tables:
  - SoundCmdPtr $F73F/$F749: 10 entries.
  - Dispatch539 $FD8E/$FD94: 6 entries.
  - Dispatch539 $FEF4/$FEF9: 5 entries.
  - Nine unreferenced code fragments, classified as Static code.
  - Details are in `analysis/investigation.md`.
- No JSR-inline-data, pla/pla or RTS-trick dispatch patterns were found.
- The data in $BE20-$ECC2 and the other PRG gaps is classified as generic Data, split at
  code-referenced addresses. A bounded code-likeness scan found no code islands.
- The note period tables are $F753 (low) and $F7B3 (high), 96 entries each.
- RAM contract: room $0016 (rooms 1..$4D are linear), transition request $00BD, lives tile $06D5,
  game-over threshold $0729. Warp recipe: `analysis/gameplay.md`.
- Visited: title, difficulty, room 1→2 (natural), rooms 2–77 (warp), end-of-level "no credits" screens
  (rooms 16 and 40), death, game over, and the ending followed by the return to the title. See
  `analysis/scenarios.json`.

## Leads
Produced: L001 (6 unknown $60 bytes), L002 (room data formats), L003 (sound stream format) and
L004 (cargo/credits path). No leads were consumed; none existed before this pass.

## Unresolved questions
- L001: $92E0-$92E2, $9E88 and $FC1E-$FC1F are unreferenced `$60` bytes. It is unclear whether they are
  code (RTS) or fill.
- The extents and semantics of the generic data tables in $BE20-$ECC2 and $F875-$FB9A are not known.
- 8.1 KB of Static-only code has no observed execution. This is a reachability question only, not a
  classification question.

## Deferred
- Cargo collection, credits and the level-end bonus (S11).
- High score entry and the sound option (S12).
- Confirming the Hard/Lethal selection (S10).
- Commentary and labels.

## Toolkit
Two confirmed bugs and one missing feature, all recorded in `analysis/toolkit-issues.md`:
- TK-001: NES `emulator.input` silently ignores `button`/`pressed`.
- TK-002: NES discovery takes `max_instructions` rather than the documented `budget`, which is silently
  capped at 1000.
- TK-003: tracing costs about 14x even at capacity 0.

Nothing is blocking.

## Artifacts
- `traces/round-01/`: coverage, discovery, room sweep log and key frames.
- `traces/snapshots/r01-*.snap.json.gz`: run `gunzip` first, then `emulator.snapshot.import`.
- `analysis/scripts/round-01/`: the RPC daemon, warp helper, and discovery and annotation scripts.
