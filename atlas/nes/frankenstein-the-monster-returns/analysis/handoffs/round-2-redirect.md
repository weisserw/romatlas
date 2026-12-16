# Round 2 redirect handoff: COMPLETE (attempt r2-a1)

- Input checkpoint: round2-disasm, 262,160 / 262,160 bytes classified, 0 unknown. Map, state, ROM, source and toolkit not changed.
- Attempt directory: analysis/redirect/r2-a1/ (scripts, evidence/, identities.json).
- Recommendation: one more short cycle. Two leads are ready; both are in analysis/leads.json.

## Ready leads
| ID | For | Claim |
|---|---|---|
| RD2-L02 | disassembly, then commentary | File 0x3C010-0x4000F (CHR_Bank_14 and CHR_Bank_15, 16,384 bytes) is Data, not Image: 61 screen lists, 96 text messages, $FF fill, 26 leftover bytes. |
| RD2-L01 | commentary | 11 entries with exact labels, the corrected statement and evidence. Clearly wrong today: upper/lower doors swapped in RoomExit_Entr1E, "no player update" in NmiMode04_DoorOpen, TextScene as "ending". The rest are confirmations and names. |

Closed: RD1-L08, R1-L08, R1-L11, R1-L12 (reasons in leads.json).

## Answers
1. CutS1_P4_Done -> CutS1_InitPart5: confirmed by execution, through the game's own transition. The boss HP before it was patched.
2. NmiMode 1-4/16 and main mode 9: all seen on screen. Names hold, except that TextScene is a taunt before the last fight.
3. Identities: eight bosses named by the game text plus Frankenstein's two forms; 30 rooms entered and described.
4. R1-L12 closed: every PRG data block over 200 bytes has a documented consumer and format.
5. 7,896 executed instruction starts in ten runs; 0 outside Code or off a boundary.

## Not resolved
- ObjType 3, enemy types $09/$0A, $0C, $12 (never visible) and $2B/$2C (unclear). Two placements were tried for some of them; names add nothing to the mechanics already documented.
- Enemy names marked "look" are descriptions from screenshots.
- The She Monster name for ObjType 6 is inferred from one dialogue line and the pairing with type 7.
- Rooms $0F, $18, $19, $22: no entrance or other selector found, not visited.
- No natural playthrough. Bosses were beaten by HP patches; scroll-triggered fights were mostly started by writing NmiMode and SpawnIndex (only room $1D fired its own trigger).

## Gameplay
analysis/scenarios.json S17-S24. With S01-S16, all four stages, every boss room, the stage endings, continue, game over, ending and credits have been visited.
