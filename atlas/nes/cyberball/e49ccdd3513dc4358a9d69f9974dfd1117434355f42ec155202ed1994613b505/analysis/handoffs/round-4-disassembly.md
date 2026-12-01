# Round 4 disassembly handoff (pass-004)

Status: COMPLETE (single pass; only ready map lead R3-3 applied). ROM overall: pending final
editorial audit (commentary). Input pass-003 restored from analysis/state.json (map.load).
Checkpoint: pass-004 -> maps/pass-004.json (== maps/current.json, sha256 4de09ec8a032...),
generated/pass-004, analysis/pass-004-verification.json: ok true, byte_identical true.
ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
Kinds unchanged: Code 34252 (Observed 25413 / Static 8839), Data 95506, Padding 1330, CHR 131072.

## R3-3 (verified/applied)
40 Data regions (9223 B): label + evidence only; offset/length/kind/provenance/confidence unchanged
(map diff checked). Evidence now cites consumer routines from commentary/source/game.asm and
internal sub-table offsets. One new name: PlaySelectHeadingTexts (111433, b13 $B339; commentary had
only a dnote there). Changed ranges (phys+len bank cpu label):
42391+44 b5 $A587 WipeQuadrantOffsets
82321+240 b10 $8181 DemoInputTable
84233+9 b10 $88F9 CrowdChance
86142+3986 b10 $906E OffenseFormations
92762+11 b11 $AA4A MirrorDirTable
93298+14 b11 $AC62 SlotRoleTable
93649+8 b11 $ADC1 ChaseChanceX
94047+3 b11 $AF4F SlotOffsetTable
94736+11 b11 $B200 PassDirMirror
96817+32 b11 $BA21 ClassSpeedCap1P
97186+8 b11 $BB92 ClassWeight
98461+338 b12 $808D PlaySlotRobots
99135+105 b12 $832F CounterDefense
100528+2 b12 $88A0 PreSnapTimeByLevel
105888+624 b12 $9D90 SlotRoleTable12
106759+2432 b13 $A0F7 MessageTexts
109455+33 b13 $AB7F YardMarkerChars
110906+28 b13 $B12A OamSlotOrderA
111242+8 b13 $B27A BallPaletteByHeat
111433+117 b13 $B339 PlaySelectHeadingTexts
116278+3 b14 $C626 SlotMirrorTable
116373+70 b14 $C685 PlayBookPagePtrs
117173+11 b14 $C9A5 DiagonalChoiceTable
117736+8 b14 $CBD8 RookieDefensePlays
118682+4 b14 $CF8A ClockSpeedByChoice
118898+4 b14 $D062 CpuTeamForTeam
119112+60 b14 $D138 TextRowOffsets
119487+364 b14 $D2AF FontTableMode1
119952+10 b14 $D480 PowersOfTen
122354+102 b14 $DDE2 TeamNamePtrsA
122493+102 b14 $DE6D TeamNamePtrsScore
122846+22 b14 $DFCE ClassMaxSpeed
122883+13 b14 $DFF3 HeatGaugeTiles
123138+4 b15 $E0F2 PlayTimerByTeam
123908+7 b15 $E3F4 PortCountByMode
124941+6 b15 $E7FD TitlePortTableA
125818+64 b15 $EB6A CreditsSpriteTiles
127603+150 b15 $F263 NoteTable
127884+8 b15 $F37C MusicSelectTable
129688+158 b15 $FA88 YardMarkerData
Full detail incl. internal labels: analysis/evidence/round4/r3-3-labels.txt.

## Label collisions with commentary/annotations.txt (action for commentary)
39 new map labels equal an annotations `data PHYS NAME` at the same physical start; drop
these `data` lines (annotate.py rejects duplicates once MAPLABELS lists them) and add them to
MAPLABELS: WipeQuadrantOffsets, DemoInputTable, CrowdChance, OffenseFormations, MirrorDirTable, SlotRoleTable, ChaseChanceX, SlotOffsetTable, PassDirMirror, ClassSpeedCap1P, ClassWeight, PlaySlotRobots, CounterDefense, PreSnapTimeByLevel, SlotRoleTable12, MessageTexts, YardMarkerChars, OamSlotOrderA, BallPaletteByHeat, SlotMirrorTable, PlayBookPagePtrs, DiagonalChoiceTable, RookieDefensePlays, ClockSpeedByChoice, CpuTeamForTeam, TextRowOffsets, FontTableMode1, PowersOfTen, TeamNamePtrsA, TeamNamePtrsScore, ClassMaxSpeed, HeatGaugeTiles, PlayTimerByTeam, PortCountByMode, TitlePortTableA, CreditsSpriteTiles, NoteTable, MusicSelectTable, YardMarkerData.
Internal commentary data labels (DefenseFormations, TitleCursorY, PlayReceiverSlots, SongTable,
PlayBookPageChr, RookieOffensePlays, ClassBurstTime, SideShiftDown, TitlePortTableB) are not map
labels and remain in annotations. PlaySelectHeadingTexts is new (no collision).

## Remaining
R3-1, R3-2 (commentary text) and the final editorial audit; then refresh reading copy and final
checkpoint. Residuals unchanged (8839 B Static-only code, no natural-reachability claim for patched
observations, no full compatibility claim). Toolkit: no new issues (analysis/toolkit-issues.md).
Tools analysis/tools/round4/; server stopped; scratch /root/r4d_scratch removed.
