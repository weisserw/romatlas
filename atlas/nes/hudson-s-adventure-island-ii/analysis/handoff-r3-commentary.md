# Handoff: round 3 commentary

ROM classification: unchanged, 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). This phase did not change the map, state, ROM or toolkit.

- Checkpoint: generated/pass-003 (maps/pass-003.json, sha256 ddb848ab...). Source: [commentary/source/game.asm](../commentary/source/game.asm), built from commentary/tools/notes.
- Scope: lead L12 (D01-D18) and the names of [handoff-r3-disassembly.md](handoff-r3-disassembly.md). All classified source is commented; remaining ranges: none.
- Verification: verify is byte-identical (source sha256 01276a7e...). Reading copy refreshed: commentary/reading-after.asm.
- Audit: passed, 2642 regions and 2806 units ([audit.json](../commentary/audit.json)).

## Findings

- D01-D18 and every name of the table are in the source, and no old name is left. Two details differ from the proposals:
  the fairy makes half a turn, not a full one (D06), and 6B is OBJ_LAVA_BALL_LONG_PAUSE (optional item of the disassembly handoff).
- Six further small faults were corrected before an interruption; see [editorial-audit.md](../commentary/editorial-audit.md).
- After the interruption a rebuild from the notes gave exactly the existing source, so nothing was half applied.
- Closing spot check by the commentary agent: 18 random code units, three per bank A-F, none from the r2-review sample. One was a block of fixed jump entries.

| Found in the spot check | Correction |
|---|---|
| ChooseNextNode: "up to four steps" | It moves over at most three finished nodes, and then takes the highest open node |
| CompanionJumpStep | Floor tiles are tested only from step 16 on |
| QueueMetatileTiles | It also queues columns, when bit 7 of the address high byte is set |
| 42 spare jump entries named after their low address byte, for example SceneBank_Spare0C | Numbered per bank, SceneBank_SpareEntry1 and so on |

The audit command does not detect such two-digit suffixes. A separate comparison of every global label with its own address now finds only object, sprite, palette, sound and stage numbers that agree by chance.
Other comments with a number of steps, tries or slots were searched, and those that looked doubtful were compared with the code: no further error.

## Unresolved

Identity of ids 28, 2E and 38; ids 00 and A3-A7; song names; PRG checksum 43E7; object flag 20. Details: [uncertainties.md](../commentary/uncertainties.md).
Routines outside the two samples have had no second reader, so small errors of detail are still possible.

## Deferred, optional

- The map still has the 42 address-suffixed spare labels and LavaBallSlow (6B). Rename them if the map is rebuilt for another reason. review.json shows the map labels.
- Song names need someone to listen to the music.

No question needs another redirect round. No toolkit issues found.
