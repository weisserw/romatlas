# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Coordinator log

| Round | Phase | Status | Input checkpoint | Output checkpoint | Handoff | Notes |
|---|---|---|---|---|---|---|
| 1 | disassembly | done 2026-11-30: 99.99% (65546/65552; 6 unknown), byte-identical | (none; baseline created) | pass-001 | analysis/handoffs/round-01-disassembly.md | disk free ~2.0G at start (93% used) — keep scratch minimal; leads L001-L004 produced |
| 1 | commentary | done COMPLETE (byte-identical verify, reading copy refreshed) | pass-001 | commentary/source | analysis/handoffs/round-01-commentary.md | leads L005-L007 produced; 113 generic minor branch labels + 22 raw RAM operands left for final acceptance |
| 1 | redirect | done (attempt analysis/redirect/r01-a01) | pass-001 + commentary | (no map change) | analysis/handoffs/round-01-redirect.md | consumed L001-L007; ready: L005 (12B data->code), L001 (6 unknown->code, moderate, with rejection review); L006/L007 resolved as comment fixes |
| 2 | disassembly | done: 100.00% (65552/65552; 0 unknown), byte-identical | pass-001 | pass-002 | analysis/handoffs/round-02-disassembly.md | L005 applied; L001 accepted (conf 0.6, static, reachability unresolved) |
| 2 | commentary | done COMPLETE (byte-identical, reading copy refreshed; audit pending) | pass-002 | commentary/source | analysis/handoffs/round-02-commentary.md | round-1 commentary preserved in analysis/round-1/; all generic labels/raw RAM operands resolved; 500 entries/599 units reviewed |
| 2 | redirect | done (attempt analysis/redirect/r02-a01); no ready leads, no classification challenge | pass-002 + commentary | (no map change) | analysis/handoffs/round-02-redirect.md | L004/L007 resolved; commentary notes C1-C7 (incl. ShipDeath* misnaming); L008 optional provenance-only, deferred; coordinator follow-up: fetch-in-data-region check |
| 3 | final acceptance (commentary) | done: pre-check 4132 executed PCs, 0 conflicts; C1-C7 applied; verify + audit byte-identical, editorial_audit reviewed | pass-002 | commentary/source (audit.json ok) | analysis/handoffs/round-03-final-acceptance.md | TK-004 logged |

## Round 1 disassembly pass (pass-001)

ROM classification: 99.99% (65546 / 65552 bytes classified; 6 bytes unknown).

T = whole iNES file (16-byte header + 32768 PRG + 32768 CHR = 65552). Status: incomplete (6 unknown bytes).
Checkpoint maps/pass-001.json, generated/pass-001, verification analysis/pass-001-verification.json
(byte_identical true). Baseline created this pass (maps/baseline.json, generated/baseline).

| Area | Code Observed | Code Static | Data | Padding | Image | Unknown |
|---|---|---|---|---|---|---|
| Header 0x0000-0x000F | 0 | 0 | 16 | 0 | 0 | 0 |
| PRG bank 0 $8000-$9FFF | 5158 | 2981 | 49 | 0 | 0 | 4 |
| PRG bank 1 $A000-$BFFF | 3494 | 3317 | 1381 | 0 | 0 | 0 |
| PRG bank 2 $C000-$DFFF | 0 | 0 | 8192 | 0 | 0 | 0 |
| PRG bank 3 $E000-$FFFF | 1540 | 1812 | 4775 | 63 | 0 | 2 |
| CHR banks 0-3 | 0 | 0 | 0 | 0 | 32768 | 0 |

Execution coverage (separate metric): 6877 unique opcode addresses, many from artificial RAM-warp
states. Scenarios: title, difficulty, rooms 1-77 (warp), death, game over, ending. Commentary not
started. Details: analysis/investigation.md, analysis/scenarios.json, analysis/handoffs/round-01-disassembly.md.
Toolkit: 2 confirmed bugs, 1 missing feature (analysis/toolkit-issues.md).

## Round 1 commentary (pass-001) - COMPLETE

Current-source readability complete for all ranges (code $8000-$BE1F, $ECC3-$FFB2; all data, padding,
vectors, header, CHR; unknown ranges have boundary notes). Classification unchanged (65546/65552).
commentary.py verify: byte_identical true; reading copy refreshed. review.json 499 entries reviewed,
594 units; editorial audit pending. New leads L005-L007. Handoff: analysis/handoffs/round-01-commentary.md.

## Round 1 redirect (attempt r01-a01) - done
Input pass-001, map unchanged (65546/65552). Ready: L005 ($F2A7-$F2B2 Data -> Static code, two print-label
routines for unused TextPtr 19/20 MUSIC/SOUND EFFECTS) and L001 (6 unknown $60 bytes -> Static code
orphan rts, moderate; rejection review in handoff). L006 $D418 split = body of room list 32 (comment fix);
L007 $0730 path observed artificially (-> QuitToTitle -> Reset); S10/S11/S12 visited, S13/S14 added.
Recommendation: disassembly round 2. Handoff: analysis/handoffs/round-01-redirect.md.

## Round 2 disassembly pass (pass-002)

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

Checkpoint maps/pass-002.json, generated/pass-002, analysis/pass-002-verification.json (byte_identical true).
L005 verified: $F2A7-$F2B2 Data -> Code Static, PrintString of TextPtr 19 MUSIC and 20 SOUND EFFECTS
(no caller known). L001 accepted after review: 6 x $60 at $92E0-$92E2, $9E88 and $FC1E-$FC1F -> Code
Static rts at confidence 0.6, reachability unresolved. L006 and L007 are comment-only and passed to
commentary.

Per bank (Code Observed / Code Static / Data / Padding / Image / Unknown):
- Header: 0 / 0 / 16 / 0 / 0 / 0
- PRG bank 0: 5158 / 2985 / 49 / 0 / 0 / 0
- PRG bank 1: 3494 / 3317 / 1381 / 0 / 0 / 0
- PRG bank 2: 0 / 0 / 8192 / 0 / 0 / 0
- PRG bank 3: 1540 / 1826 / 4763 / 63 / 0 / 0
- CHR: 32768 Image

No gameplay this pass. No new toolkit issues (analysis/toolkit-issues.md). Commentary needs to update 5
changed regions. Handoff: analysis/handoffs/round-02-disassembly.md.

## Round 2 commentary (pass-002) - COMPLETE
Map changed, so round-1 commentary moved to analysis/round-1/commentary/ and a fresh baseline prepared.
Round-1 source carried; 5 changed regions rewritten (OrphanRts_92E0/9E88/FC1E, PrintMusicLabel,
PrintSoundEffectsLabel); L006/L007 comment fixes; 113 generic branch labels renamed (0 remain); raw RAM
operands replaced with WriteOnly_* symbols. verify byte_identical true (game.asm d0b2d2bf...); reading copy
refreshed; review.json 500/500 reviewed, 599 units; editorial_audit pending (audit not run).
Redirect question: level-end RoomPtr entry vs RoomNumber off-by-one (L007).
Handoff: analysis/handoffs/round-02-commentary.md.

## Round 2 redirect (r02-a01) - terminal for classification
Checkpoint pass-002 unchanged (100.00%, 65552/65552, 0 unknown; state/map sha256 7f2a4df6... re-checked).
No classification challenges found. Resolved L007: there is no off-by-one, because room N uses table
entry N-1 (the next room is pre-drawn). Levels are left through a teleporter strip (tiles $D0-$D3, block
52) in rooms 15/39/74, followed by the level-end room, the time tally and A, which goes to the next level.
S14 is now visited. S15 was added (level-3 exit to ending, visited) and S16 (high-score entry,
unavailable). ShipDeath*/ShipDestroyedFlag turn out to be the level-teleport sequence, not player death.
Seven commentary-ready notes (C1-C7). Ready leads: none; L008 is an optional provenance refresh.
Recommendation: proceed to final acceptance with a commentary-only update applying C1-C7.
Handoff: analysis/handoffs/round-02-redirect.md.

## Round 3 final acceptance (commentary) - COMPLETE
Pre-check: 4132 executed PRG opcode addresses (title, gameplay, room 1->2, level-3 teleporter/end,
ending) - 0 in non-Code regions, 0 mid-instruction (analysis/redirect/r02-a01-followup/).
Applied C1-C7: level-teleport renames (LevelWarpTimer, LevelTallyFlag, LevelWarpArrived,
LevelWarpEnterEndRoom, StartNextLevel, LevelIndex, NextLevelStartX/Y, SfxWarpNoise), entry N-1 = room N
indexing, teleporter block 52, Block70Header, LevelEndQuadOffset note. review.json 500/500 regions,
600 units reviewed; editorial_audit reviewed (commentary/editorial-audit.md). `commentary.py audit` ok,
byte-identical (game.asm adb63d51...), reading copy refreshed. Map/state unchanged (7f2a4df6...).
New toolkit note TK-004 (docs mismatch). Handoff: analysis/handoffs/round-03-final-acceptance.md.

## Coordinator terminal handoff (2026-11-30)

- Final status: orchestration workflow reached its terminal handoff — whole-ROM classified.
  ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).
- Final checkpoint: pass-002 (maps/pass-002.json = maps/current.json; analysis/pass-002-verification.json), byte-identical.
- Commentary: commentary/source (500 review entries, 600 units, all reviewed); commentary/audit.json ok/byte_identical/editorial_audit = true; commentary/editorial-audit.md; reading copy commentary/reading-after.asm refreshed.
- Leads: L001-L007 resolved/verified; L008 (optional Observed-provenance refresh for 25 already-classified code regions, no byte change) deferred — not required for classification.
- Residual uncertainty (documented, not unknown bytes): six orphan rts bytes $92E0-$92E2/$9E88/$FC1E-$FC1F Static Code conf 0.6 with no caller; $F2A7-$F2B2 no caller; formats of room data (L002) and music data (L003) partially understood; $FFB7-$FFBA no reader; write-only RAM roles; level-end evidence from RAM-warped states.
- Archive preparation: archive-options.json written (handoffs, round-1 commentary history, pre-check README selected; copied round-1 instruction files omitted). No archive executed, no cleanup performed.
- Toolkit issues: see analysis/toolkit-issues.md (TK-001..TK-004).
