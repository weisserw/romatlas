# Investigation ledger

Round 1 disassembly. Region evidence lives in `maps/current.json`; this file holds the reasoning behind the non-obvious decisions and their limits. Limits below are as of round 2 (pass-004).

## Strong
- Traced code: `analysis/tools/trace_static.py`. All 13,005 observed opcode starts (`analysis/observed.json`) fall on its instruction starts with no conflicts (`cmp.py`). The toolkit's own static discovery (`xcheck.py`) proposes no start outside the map either, but it was seeded from this map's code entries, so it checks boundaries and not entry points.
- Data formats: metasprites, 99 stage headers, sound streams and VRAM packets are parsed end to end by `analysis/tools/model.py` with the layouts their consumers use.

## Static inference, with limits
| Range | Decision | Basis | Limit |
|---|---|---|---|
| Bank 16 $8000-$8A25 | Code/Data copied from bank 24 | Byte-identical at the same addresses | No traced bank write selects it; never seen executing |
| Bank 25 $B503-$BFFF | Code/Data copied from bank 22 | Byte-identical at the same addresses | Same |
| 30:$DDFD-$DE1E | Older copy of $DDD6-$DDF7 | Byte-identical; fixes $DDFD as an operand byte and $DDFE as a JMP | No caller found |
| 30:$DE24-$DFD9 | Data | All 438 bytes equal the end of the world map, 31:$FC9A-$FE4F | No reader found for this copy |
| 30:$DFDA-$DFFF | Code | Same sequence as $C1CC; start, jump and four local calls are the live addresses + $1E0E | No caller found; cut off by the bank end |
| 28:$9822-$984F | Code | $9822 is the end of the mirror image of the loop at $982E; $984B repeats $97D5 | No caller found |
| 23:$AE7D, 23:$AED4, 18:$AA8C | Code | Complete instructions that rejoin live code | Cannot be reached: the two branches before each cover both cases |
| Banks 11 and 12 whole; tails of 5, 8, 10, 13, 14, 15 | Generic data | Flat, biased bit density; no traced code, pointer or bank select reaches them | Origin unknown. "Never written memory" is an inference from the noise, not a fact |
| Zero runs at bank ends | Generic data | Uniform $00 | Fill purpose not proven |
| CHR ROM | Image | PPU pattern space only, no CPU mapping | 96 of 128 pages seen fetched in single-frame samples |
| 29:$B9E0, 30:$C885, `*_Unref_*` records | Data | Lie between parsed records with the same layout | No reader found |
| Most jump tables | Bound taken as "ends at its lowest target" | Consistent with following code | Only 22:$BAEA and 22:$AAA4 have explicit counts |
| Roots without a caller (`analysis/tools/roots.json`) | Code | Complete routines between classified neighbours | Entry never shown |

## Corrections made in this pass
- pass-001 labelled banks 5 and 8 wholly as attributes/collision. Only 24 attribute pages and 4 collision pages are used; the tails are generic data (fixed in pass-002).
- pass-001 and pass-002 labelled 97 bytes of banks 28 and 30 as data while their evidence text called them code remnants. Re-examined and split in pass-003: 87 bytes are code, 10 are data.
- Semantic names such as `ProbeOffsets` are descriptive guesses from their consumers.

## Redirect round 1 (attempt r1a, 2026-12-23)
Question: which code/data decisions above can be broken? Result: none failed. Two Data/Data borders are not where the map puts them (RD-004, RD-005). Scripts and outputs: `analysis/redirect/r1a/`; proposals: `analysis/leads.json`.

| Decision | Attempt to break it | Result |
|---|---|---|
| Bank 16 copy | How far does the match with bank 24 go? | $8000-$8FFF identical, including the zeros after $8A25; ends where bank 24's second module starts at $9000. Stands |
| Bank 25 copy from $B503 | Does the copy start inside an instruction? | No: $B503 follows an RTS in bank 22, and the unused object pointers $AF-$CF of bank 25 all hold $B503, the end of its live data. Stands |
| 28:$9822-$984F | Do the pieces fit a real routine? | $9822 is the end of the mirror image of the loop at $982E; the rebuilt head starts at $9819, where its branch points. $984B repeats $97D5 with the same table behind it. Stands, no longer weak (RD-001, RD-002) |
| 30:$DFDA-$DFFF | Do the odd call targets make sense? | Start, jump and four local calls are all the live addresses + $1E0E. Stands (RD-003) |
| 30:$DE24-$DFD9 | Is the map copy partial? | No, all 438 bytes match up to the end of the live map; $DFD5-$DFD9 belong to it (RD-004) |
| Caller-less roots | Search every reference, pushed return address and fall-through (`roots_check.py`) | Five roots in bank 19 do have a caller: $A3AA, $A85D, $AE85, $B26E, $B6A2 are pushed as return addresses at $A03C, $A573, $AB6B, $AFA8, $B32D. Others are vector slots or return points of bank-switched calls. The rest are complete routines without a caller. Stands |
| Jump tables (109, 1,132 entries) | Any entry that is not an instruction start, is overlapped, or leaves a gap before the code (`jump_tables.py`) | None. 108 tables are followed directly by code, 22:$AAA4 has an explicit count. 480 targets seen executing. Stands |
| Generic data | Compare with random bits of the same density, and with the unused ends of proven tables (`residue_tests.py`, `used_extent.py`) | No structure found, and the same noise fills the unused ends of the level tables from the byte after the last used record. Data stands; purpose "never written memory" fits, its origin stays unknown (RD-005) |
| Code behind always-taken branches | Whole-ROM scan (`always_taken.py`) | Three runs: 23:$AE7D, 23:$AED4 (CM-003) and 18:$AA8C. Code by content. Stands |

New execution evidence: 244 more opcode starts (13,005 in total, `r1a/observed.json`, artificial entry), no conflict with the static trace.

Behaviour answered:
- `EX_DUEL_SCENE` is never set by any store in the ROM (RD-006).
- Object $35 comes from spawner 11 in the last stage; $38, $06 and $74 have no creator (RD-007, RD-008).
- MapNode $11: K.O. beating the stage $16 boss in time goes to stage $0C instead of $10 (RD-009).

## Round 2 disassembly (pass-004, 2026-12-24)
CM-001 to CM-003 and RD-001 to RD-005 were each checked against the ROM bytes and all hold; results per lead are in `analysis/leads.json`. No byte moved between code and data.
- RD-005 is applied with narrower wording. The noise starts right after the last used block on most level-table pages, but not on block pages 0C-0E.
- New fact about the noise: its density depends on the half of the bank. In the lower 4 KiB about 70% of bits are set, in the upper about 20%. This holds for all 11 Residue regions and for the noisy page ends (measured with the last used ids in `r1a/used_extent.txt`). It fits memory that was never written, but does not prove it.
- This also settles the optional border move: the unused end of collision page 3 has 70% set bits, Residue_8 has 23%, so the existing border marks a real change.
