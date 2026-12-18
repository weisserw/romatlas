# Handoff: round 2 commentary

ROM classification: unchanged, 100.00% (262160 / 262160 bytes). This phase did not change the ROM, map, state or toolkit.

- Source: commentary/source/game.asm, prepared fresh from generated/pass-002 and built from commentary/tools/notes.
- Verification: byte-identical (source sha256 c1d52f55...). Audit: passed, 2642 regions and 2806 units. Reading copy: commentary/reading-after.asm.
- Coverage: 837 routines and 106 fixed jump entries, 1863 data tables, 1582 further branch labels. No generated label and no routine without comment.

## Applied

| Lead | Result |
|---|---|
| L7 | All 29 corrections checked in the code and present. The two bank symbols came from a first-match bank context; the narrowest one now wins |
| L6 | 168 OBJ_ constants in code, scripts, opcode operands, definitions and spawn lists, with one description each. Uncertain pictures are worded as such |
| L8 | 27 sound names, also in the stage records. The stages listed for the music names match the stage records |
| Pass 002 | Split routines have their own headers. Dinosaur attack frames, slope angles and player tables already had the right names in the source |

## Review

All 837 routines were reread against their comments, so the unknown subset reread in round 1 does not matter.
About 40 wrong or misleading statements were corrected; examples are in commentary/editorial-audit.md.
Data was reviewed by format. Object descriptions were not compared with every script. One reviewer, no second reader.

## Open

Ids 28, 2E, 38; ids 00 and A3-A7; land form of 55; song names; PRG checksum 43E7; object flag 20. Details: commentary/uncertainties.md.
No question needs another redirect round. No toolkit issues found.

## Files

- analysis/round-1/commentary/ is a checked copy of the round 1 commentary (74 files, identical).
- scratch/commentary-r1-original/ is the moved original directory. It is redundant and may be deleted by the user.
