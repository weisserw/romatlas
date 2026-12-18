# Handoff: round 2 disassembly

Phase complete. Input pass-002, output pass-003 (byte-identical). Map: maps/current.json, same as maps/pass-003.json. State: analysis/state.json.
ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
R1-L06 is done: all three proposals accepted. R1-L07 is still ready, for commentary.

## Physical ranges changed against pass-002

Offsets are file offsets. Everything outside these three ranges is identical, including region ids, labels and evidence.

| pass-002 region | pass-003 region | Id | Label in the map | Change |
|---|---|---|---|---|
| 0x4010, 1792 bytes, Data | 0x4010, 1 byte, Data (02:8000) | 216 | BankId_2 | Shortened, renamed (was Bank2_TilemapA) |
| | 0x4011, 767 bytes, Data (02:8001-82FF) | 3220 | PitchScreen_B2_8001 | New |
| | 0x4310, 193 bytes, Data (02:8300-83C0) | 3221 | PitchScreen_B2_8300_Shared | New |
| | 0x43D1, 831 bytes, Data (02:83C1-86FF) | 3222 | OverviewMap_UpperLeft | New |
| 0x12BE4, 35 bytes, Data | 0x12BE4, 16 bytes, Data (09:ABD4-ABE3) | 1031 | dat_09_ABD4 | Shortened |
| | 0x12BF4, 19 bytes, Code (09:ABE4-ABF6) | 3218 | sub_09_ABE4 | New, 8 instructions |
| 0x1515A, 37 bytes, Data | 0x1515A, 32 bytes, Data (0A:914A-9169) | 1442 | dat_0A_914A | Shortened |
| | 0x1517A, 5 bytes, Code (0A:916A-916E) | 3219 | sub_0A_916A | New, 3 instructions |

## For commentary

- Reuse all other notes unchanged. The eight regions above need new or corrected notes and review entries.
- notes/2.txt, $8000 (OverviewMap_LeadIn): the single block is now four. The pitch screen starts at $8001 and runs into the shared part.
  The upper-left overview page starts at $8300, so its base label belongs on the shared region, not on $83C1.
- notes/9.txt, $ABE4 (UnusedCode_FixedHighlight): remove "The map classifies it as data". The routine and the table before it are now separate.
- 0A:916A needs a name.
- No caller was found for either routine. Do not claim that they run, or that they are dead.
- commentary/uncertainties.md: the two suspected classification errors and the bank 2 entry are settled. commentary/ was not edited in this phase.
- Then apply R1-L07 from analysis/handoff-r1-redirect.md.

Toolkit: TK-005 added (NES map.annotate needs `"id":0` for a new region). No blockers.
