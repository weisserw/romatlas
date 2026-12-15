# Handoff: round 1, redirect (2026-12-15)

- **Checkpoint:** pass-001-r2 (analysis/state.json sha256 25101891...d8f9). Map, state and commentary were not changed.
- **Records:** analysis/redirect/r1-a/ (scripts with patches and inputs, proposals.json, observed.json, results.json); analysis/leads.json (L-1 to L-5 and L-7 to L-11 updated, L-12 to L-15 new); analysis/scenarios.json (15 entries added, 5 updated).
- **Bytes:** 393,232 classified, 0 unknown, before and after. Accepted changes: none. Proposed: 30 groups, 37 regions become 94; one byte changes kind.
- **Runtime:** 2,409 newly observed PRG opcodes, all on static instruction starts. None is in an unreferenced run, a lone RTS or 13:$BFDF.

## Proposals for the next disassembly pass
Exact old and new offsets, lengths, labels, kinds and evidence are in r1-a/proposals.json. mkprop.py checks that each group covers its old regions exactly. All are Data to Data at 1.0 unless stated.

| ID | Range | Change |
|---|---|---|
| P-01 | 1:$BE26 (474) | L-7. Stage 24 alternative map: header 6, attributes 21, tiles 84, screen words 4, layout 96 ($BE99-$BEF8), zero bytes 7, filler 256 |
| P-02 | 4:$8882 (470) | Stage 5 alternative map: 13, screens 10, layout 192, attributes 47, tiles 188, leftover 20 |
| P-03 | 2:$9F8C-3:$A1AF (548) | Stage 20 alternative map: 10, 4, two layouts of 160, attributes 42, tiles 168, leftover 4 |
| P-04 to P-08 | 0:$8950, 2:$92EB, 0:$92D6, 0:$94D6, 1:$A881 | Split into single screens (L-13). 0:$96D6 has no pointer |
| P-09 | 11:$A1CE | L-10. One 12-byte record instead of 9 + 3; 11:$A1F3 is its layout |
| P-10 | 11:$A9B3 (333) | Portrait tiles 180, then bomb window layout 80, attributes 12, tiles 48, leftover 13 |
| P-11 | stream $4E1D (721) | L-10. Text 69, unreferenced record 12, portrait layouts 144, attributes 84, leftover 76, tiles 336 |
| P-12, P-13 | 5:$A19E, 5:$A1C6, 5:$A1E0 | 12 pointers + 2 one-sprite records; one metasprite + old-format lists |
| P-14 | 5:$B3DA (190) | Frame 18, frames 20-23, unreferenced 24-pointer table and its 24 metasprites |
| P-15 to P-17 | 5:$A588, 5:$ACE1, 6:$8D14 | Split off frames that no table lists |
| P-18 to P-25, P-27 | tails of banks 3, 4, 5, 7, 8, 9, 11, 13 | Exact ends of the last structures, then filler |
| **P-26** | **13:$BFDF (1) + $BFE0 (32)** | **Code 0.6 to Data 0.95, merged into the filler** |
| P-28 to P-30 | 0:$90F8, streams $344C, $560C | Split off unused trailing bytes |

Optional: merge eight low/high byte table pairs (listed in proposals.json). The regions 5:$A204-$A248 and $AC5B-$AC7D need new labels and evidence text: they are not DrawSprites metasprites (L-14).

**Filler rule (L-12):** unused PRG space holds the CHR ROM byte at the same place (PRG bank b, offset x = CHR $2000*b+x). 848 bytes in eleven runs match exactly (underlay.py). 7:$BFFD-$BFFF do not match and stay unexplained.

## Commentary corrections needed
Source lines are from commentary/source; edit the notes in commentary/annot.

**Contradicted by the emulator**
- prg00.asm:62 Stage02_ScreenIndex: "7 columns x 1 rows ... bytes not read through this table". The second row is read.
- prg02.asm:192 Stage17_ScreenIndex: the sixth pointer is read.
- prg03.asm:112 Stage23_ScreenIndex: the last two pointers are read.

**Contradicted by the bytes**
- prg00.asm:190 and :314 (stages 10 and 14): the extra words are valid screen pointers. They were not seen read.
- prg04.asm:568 EffectTable: 41 entries ($80-$A8), not 43. $A9 and $AA in uncertainties.md are filler.
- prg05.asm:2473 Destro_Sprites: entries 20-23 are valid, 19 is null. prg05.asm:267 BulletShot_Sprites: "entries 12-15" are two one-sprite records. prg05.asm:297 and :1675: frames 2-11 and claw frames 2-4 use the old format.
- prg11.asm:483 PortraitBlizzard_MetatileTiles also holds the bomb window data.
- prg13.asm:4203 Ambusher_DefaultState is filler, not a BRK.
- prg01.asm:260, prg04.asm:313 and :573, prg07.asm:4585, prg08.asm:4521, prg09.asm:4627, prg13.asm:3501: the extents and the origin of the filler are now known.

**Confirmed at run time; remove "not observed"**
- prg07.asm:2699 Vulture: wrong jump, no visible effect.
- 7:$B6D5: missile hit points come from $000A.
- 12:$8116: no recovery for a driver.
- 9:$A58E: the hook soldier uses the rope even with the player below.

## Rejection review
| Claim | Decisive evidence | Strongest competing reading | Verdict |
|---|---|---|---|
| 13:$BFDF is Code (BRK) | Equals the underlay, as do the 32 bytes after it | Intended $00 that matches by chance (1/256) | Rejected; Data |
| 15 lone RTS are Code | None equals the underlay; each follows a jmp or rts | $60 as a table byte | Kept; could rise to 0.85. Reachability unproved |
| 17 unreferenced runs (272 bytes) are Code | Balanced decode; not underlay | Data that decodes by chance | Kept at 0.85. Reachability unproved |
| Leftover blocks (2:$888C, 4:$8A44, 3:$A1AC, 11:$AAF3, 1:$BEF9) are Data | Not underlay, inside data, no reader found | Read by an indexed access not seen | Kept as Data; purpose unknown |
| Old sprite lists are metasprites | They parse exactly as $80-ended records | Metasprites with odd tiles | Kind kept, label rejected |
| Extra screen index rows are unused | Reads seen in stages 2, 17, 23 | Reads by another table | Rejected for those; stages 10 and 14 open |
| HURRY UP table is one entry short (L-11) | The scene only starts after part 3; mission 6 has two parts | Another caller | Rejected; five entries are enough |

## Milestones
All of these start from RAM-patched states and prove no natural reachability, except the two password starts.

- **Bosses defeated:** Roadpig (4-4), Condor (1-1), Sea Ray (2-1), Fang II (3-1), A.G.P. (4-1), Cobra Bugg (5-1). Boss HP was not patched; damage came from planted shots.
- **Vehicles:** flyer (4-3), walker (3-3) and crawler (4-2) boarded, driven, fired and left.
- **Actions:** upward attacks for all six members, bomb planting with its window, game over after losing everybody.
- **Quests (inputs only):** password ZND39N5XF gives 1-1 in quest 2; GDDSN5SZ4 gives 6-1 in quest 3. No other stage was played in these quests.
- **Freeze (L-5):** explained in 4-1. Our planted shots left a stale path number, and 13:$B4DE then loops for ever. The game's own shot routine always sets it. The 3-4 freeze was not reproduced in four runs, so there it is only the likely cause.

**Not reached**
- HURRY UP in mission 6: cannot occur (static).
- Crawler in 2-3 and 6-1: the camera did not scroll to it. The one in 4-2 was used.
- Any boss fight without patches.

## Residuals
- Purpose of the leftover blocks, the record at stream $4E62, the table at 5:$B408 and the palettes at 0:$910B.
- Extra index rows of stages 10 and 14 at run time.
- L-9 rests on two missiles; one showed 12 hit points instead of 14 in its first frame, probably already hit.
- Whether any unreferenced run can be reached.

## Another round
Justified, and small: one disassembly pass for P-01 to P-30, then the commentary corrections above. More runtime work is not needed for classification.
