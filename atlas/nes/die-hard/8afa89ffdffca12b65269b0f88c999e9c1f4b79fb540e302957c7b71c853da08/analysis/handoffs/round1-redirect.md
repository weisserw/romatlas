# Round 1 redirect handoff (attempt r1-a1) - READY LEADS

- Input checkpoint: pass-002 (maps/pass-002.json, map sha256 017176ea...; 99.76%, 633 unknown bytes).
  Commentary gate: complete (round1-commentary.md part 2). Redirect changed research/lead records only:
  analysis/state.json and maps/current.json unchanged (hashes in analysis/redirect/r1-a1/protected.sha256),
  input/game.nes unchanged, toolkit untouched. Emulator ran on a scratch copy of the store
  (scratch/r1a1-store.json) through analysis/redirect/r1-a1/daemon.py.
- Research directory: analysis/redirect/r1-a1/ (scripts, JSON evidence, shots/, session.log).

## Result
Every one of the 633 unknown bytes now has an evidence-linked proposal (unknown-ledger.json):
427 data (403 + 24 text), 206 code (123 routine, 81 dead-jmp slivers, 2 rts; $C7D0 rts lower
confidence). The L1-004 audit found 17 bytes of heuristic "data" in bank 6 that are code.
Proposed vs accepted: 0 bytes accepted yet - classification is left to the next disassembly pass.

## Ready leads (analysis/leads.json)
| Lead | Bytes | Proposal | Key evidence / recipe |
|---|---|---|---|
| L1-002 | 302 (8 spans, bank 2) | Data | levelblocks.py: $8000-$93CF is partitioned by the pointers of LevelHeaders 0 and 7 (LevelPrgBank 2); spans lie in level-0 map ($8000-$81DF, 32-byte rows) and level-0/7 metatile tables ($8594-$87AF, $91A8-$93CF). Observed data Reads with bank ctx [4,5,14,15] inside these spans during level 0/7 loads (reads_lvl0/7_summary.json). |
| L1-003 | 125 data + 82 code + 1 | per ledger | $AFDC = text stream 23 (textwalk.py; 24/24 bytes read on the game-over screen); $BB3A = SplitSprites OAM records; bank 6 $8F09/$9542 = music streams (sndwalk.py tiles $8BA2-$A5A1 with no errors); $FF6B = bank-7 tail filler; 27 dead `jmp` slivers (each after jmp/rts, target = known instruction start in the same routine) + rts $BC85 (target of dead jmp $BC7F); $C7D0 lone rts (its only "read" is the RTS dummy read of PC+1). |
| L1-001 | 123 (fixed $EF32-$EFAC) | Code, Static, no known caller | Only reader of LevelSize ($0493, computed by LoadLevelHeader); Multiply16 contract like MapCellPointer; rts-bounded between FindListEntryCA and CenterCameraOnPlayer; no $EF32 word/jsr/push pair (xrefcheck.json). |
| L1-004 | 17 (bank 6) | Data -> Code | $845B (12 B) = noise-stream SkipArgs twin (adc $0C/$0D, jmp SndNoiseReadByte $83FC); $879B (5 B) = `lda #$01; jmp SndChannelSkipArgs` handler not in the 10-entry table. Static audit: 0 control-flow targets into data, no RTS-trick pushes (xrefcheck.py), short-run scan (shortcode.py). Runtime: 7818 covered offsets over 10 artificial later-game scenarios, 0 in data/unknown; 2245 offsets of Static code newly observed (covaudit.json, artificial states). |
| L1-007 | 1 | Code | IRQ vector $C2E4 RTI; split from InitTable079F_Src ($C2E5, 32 B). |
| L1-009 | - | optional | Specific-role refinement using sndwalk.py / textwalk.py / levelblocks.json once unknowns are closed. |
| R1-010 | - | commentary | Name new code (EF32 routine, SndNoiseSkipArgs, SndCmdSkip1, IrqHandler, slivers); add confirmed RAM/game semantics below; fix "first floor" wording. |

Recipe for the disassembly pass: apply unknown-ledger.json dispositions with map.annotate (exact
file offsets, CPU views, bank contexts: bank 2 [4,5,14,15], bank 4 [8,9,14,15], bank 5
[10,11,14,15], bank 6 [12,13,14,15], fixed [null,null,14,15]); split 0x1846B/12 and 0x187AB/5 to code;
split 0x1C2F4/1 to code; then checkpoint (run.py checkpoint pass-003) and verify byte identity.
Expected: 100% classified if all proposals survive independent review ($C7D0 may stay data/unknown).

## Gameplay progression (scenarios.json updated)
- Correction: round-1 inputs used `{"button","pressed"}`, which the NES adapter ignores (TK-006);
  snap_play0 is the attract demo (return $98EB on the stack). Real input form:
  `{"buttons":[...],"port":1}`.
- Real game snapshot: analysis/redirect/r1-a1/snap_game0.json (floor 32, LevelIndex 3).
- RAM contract: LevelIndex $0497 (0 = floor 4, 1-6 = floors 30-35, 7 = roof); MainState $049A
  (GameplayLoop exits when nonzero: 2/3 elevator menus, 4-7 area exits +-LevelIndex, $0D/$0E blasts,
  $0F game over/ending, $10 cut-scene); PlayerHealth $AC; EventStage $AD (7 -> finale frame on the
  roof); StoryFlags7A bit3 / StoryFlags78 bit5 choose among four ending texts.
- Visited (artificial patches, observed execution): floors 4, 31, 33, 34, 35, roof + finale frame,
  both blast sequences, cut-scene, elevator menus, all four endings, Hans game-over.
  Shots: analysis/redirect/r1-a1/shots/. Floor 30 attempted only (stair/reload entry not natural).

## Deferred avenues (with reasons)
- Natural caller for $EF32 / dead slivers / orphan sound handlers: exhaustive xref and push-pair
  scans found none; code role rests on contracts, reachability stays unresolved (not needed).
- Floor 30 visit: needs the ElevatorLevel/TransitionMask contract for elevator A; same bank-0 data
  family already exercised - low value.
- Unpatched full playthrough: not needed for classification; costly at 20 Hz with a 4-minute clock.
- Detailed format decoding of banks 0/1 maps, scripts and sound bytes (L1-009): optional refinement.
- Toolkit: TK-006 added (input form). No toolkit change made.

## Cycle recommendation
Another disassembly -> commentary -> redirect cycle is warranted: apply L1-001/002/003/004/007,
then commentary R1-010 (+L1-008 confirmations). No terminal rejection review is needed (not terminal).
