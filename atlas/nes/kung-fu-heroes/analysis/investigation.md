# Investigation ledger

### Initial state before round 1

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## R1 disassembly result

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

| Physical unit | Code | Data including padding and graphics | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 0 | 0 | 8192 | 0 |
| PRG 1 | 6581 | 1611 | 0 |
| PRG 2 | 7918 | 274 | 0 |
| PRG 3 | 3364 | 4828 | 0 |
| CHR 0 through 3 each | 0 | 8192 | 0 |
| Total | 17863 | 47689 | 0 |

98 static regions with evidence in state.json. No incoming leads. No remaining unknown ranges. Structural pass complete subject to review. Reachability, commentary and broader fidelity separate. Baseline verified, then map.validate passed, maps/current.json exported and [pass-001 verification](pass-001-verification.json) byte identical for ../generated/pass-001 from ../maps/pass-001.json. ROM SHA256 58b49cf83a18bc563ed50b06339d17a6f6768dd555860d6f4f68a2b7a71af9a6. Map SHA256 fbdd939dc9dbc75bd0f0a769168b983d78e044cc288dd15e1de5cd17d6e4dcf0.

[Scenarios](scenarios.json) include 1-1 natural play (1458 distinct traced instructions), forced mid/late stages and ending (446 and 255 distinct offsets in selected late and ending windows). All sampled coverage matched static boundaries, zero additional code bytes. [Toolkit issues](toolkit-issues.md) records NES-01 input mismatch. Use buttons arrays. Next review the structural edge cases in [investigation](investigation.md) and annotate source behavior.

### R1 structural record

All addresses below CPU hex, physical offset = CPU minus 7FF0. PRG context [0,1,2,3] throughout, CNROM switches CHR only. Vectors at physical 800A reset/IRQ A6D8 with SEI/CLD, stack and PPU setup, NMI A742 with DMA, PPU writes and RTI. scan1.py discovery returned 892 candidates and unresolved indirect E740. This includes false fallthrough after inline dispatch. cfg1.py uses analysis.decode successors with explicit barriers and supported entries, 8352 distinct instructions. map1.py records physical boundaries and evidence. Scripts describe initial pass, not intended to overwrite later work. r1.py singular input helper was exploratory and ineffective, follow scenarios.json instead.

E72E pops JSR return, doubles A and consumes inline LE address then jumps through $0D. analysis.pointers confirmed first two A7B2 offsets. Five dispatch sites bounded by next handlers or selector constraints (CMP 12, CMP 1A, E8A5 sequences, high three bits). Null words excluded. B349 doubles type then indexes lists with low state nibble, JMP ($02). LE targets align with slot operations on $0600,X, updates and shared returns. B346 branch into B349 operand would BRK on X mismatch, retained normal instruction layout. BFFD and C011 branch on known nonzero, C01B and D5A4 follow complementary branches. No overlapping accepted instructions. Static-only alternates including skipped JMP tails and stack-unwind paths have separate contract evidence in map. Reachability unresolved. Review especially isolated CB14 tails, patched stubs, CFDB and DCA4 operand remnants. The latter two single bytes cannot fit independent instructions and match corresponding relocated sequences. Repeated 5-byte fragments after CHR writes resemble obsolete mapper loops but current jumps bypass them and backedges enter operand bytes, so generic non-code residue.

Checked indexed references and runs in 8000-A4AF (object, animation, screen, audio and numeric arrays), ED7E-FFFF (note patterns, DMC ranges, command streams, trailer and vectors) and CHR banks including mixed records in bank 2. Data subformats and original partitions remain provisional. A954 uses $CD as initial stage after countdown. A9E7 renders stage group and within-group number. ABA2 increments and tests group completion modulo 32. Forced mode 17 via $1E exercised this contract independently of normal victory. No claims of natural completion.

### Redirect R1
[Boundary review and resource proofs](redirect/r1/findings.md), [checks](redirect/r1/check.log) and [progression](scenarios.json). Pass-001 exact unknown complement empty. No structural proposals. Editorial refinements available for row, phase and room tables.
