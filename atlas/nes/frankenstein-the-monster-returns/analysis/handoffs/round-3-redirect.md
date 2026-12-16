# Round 3 redirect handoff: COMPLETE (attempt r3-a1)

- Input checkpoint: round3-disasm, 262,160 / 262,160 bytes classified, 0 unknown. Map, state, ROM, commentary and toolkit not changed.
- Attempt directory: analysis/redirect/r3-a1/ (scripts, evidence/).
- Recommendation: apply RD3-L01 in a commentary pass. No disassembly pass is needed.

## Ready lead
RD3-L01 (commentary): 27 entries with exact labels, old claim, corrected statement and evidence. 16 replace wrong or outdated text,
9 complete a doc, 2 confirm a claim.

## Answers
1. **DlgFinish_Scene12: confirmed, observed.** LDA #$00 sets Z, STA changes no flags, so the BNE is never taken. At runtime KeyItemFlag
   went 0 -> 1 after the bomb dialogue. The control (scene $11) left it 0. The Vampire was put into its dying state by a patch.
2. **Tables: no boundary or kind is wrong.** All 476 PRG data regions were covered: 304 inline word tables by script, 172 others by script or
   reading. Seven table docs are wrong: StoryColourRing, BgPaletteTable, PaletteSetTable, TextArrowData, SndHeaderTable,
   LevelPtrIndex_Bank4, EndSceneSpriteData. Five are incomplete: SpritePaletteTable, NameTileEncodeTable, PwScreenPalette, StoryScene5Tiles
   and the two ChrScreen lists, counted as one.
3. **RAM and constants.** About 60 of the roughly 240 RAM symbols were checked against all their accesses. Four docs are wrong
   (WeaponFlightCounter, ProjCount, PasswordLetters, PlayerJumpDirLock) and four are incomplete. The mode constants match their tables.
4. **CHR screens.** ChrScreen_5C and ChrScreen_7C: no caller; all LoadChrScreen call sites were resolved. ChrScreen_60: read by CutS1_InitPart2.
5. **Enemy types.** $09/$0A fish and $12 hand: static rendering and runtime agree. $0C: same frames as $0B/$0D (static). $2B/$2C: no creator
   and no fitting frames, so unused as far as known. Extra: ObjType 3 is a bat-winged creature (static).

## Limits
- Not decoded: the content of the sound streams, the look of most metasprites, and the meaning of map blocks and terrain classes.
- The RAM check was a selection: symbols with few accesses or a specific claim. Generic object fields and Temp variables were not checked.
- "No caller" and "no creator" are static results over the labelled source.
- Runtime results come from patched states (S26-S28), not from a natural playthrough.

## Is any promising avenue left?
No avenue would change classification or is likely to change the understanding of a system. What remains has poor prospects:
- $2B/$2C, rooms $18, $19 and $22, ObjType $0D, ChrScreen_5C/7C: no reference left to follow; room $0F has no map.
- RAM symbols not checked: each is a small doc check that a commentary pass can do while it edits ram.json.
- Sound stream content: documented format, no open question.
After RD3-L01 is applied, the next step is the final editorial audit and verification.
