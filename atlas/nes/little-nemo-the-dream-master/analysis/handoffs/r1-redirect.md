# Round 1 redirect handoff

## Result
- No classification error was found. Code, data, text and image totals stand; 22 zero bytes should change from Data to Padding.
- All four commentary questions are answered. The ending and the ground movement of forms 2, 7 and 8 are covered.
- The bank error reported for 15:$E743 is not in the map. The commentary note about it is wrong.
- One low-priority lead (R1-META-01) and 14 text corrections are ready. Another redirect round is not justified.

## Checkpoint
Input and output are the same; map, state, source, commentary and ROM were not edited.
- maps/pass-002.json = maps/current.json = analysis/state.json: sha256 dbe6918f20f678931d477da6defca4680e9991b97fef61cf1150ee5824ee6d4f
- commentary/source/game.asm: sha256 03deb48d927fe7cf4a864dfba1accca9cb2de1d533a49e54801838d1511db7aa
- Unknown bytes: 0. Bytes proposed for a kind change: 22.

Scripts and logs are in analysis/redirect/r1/. Every runtime test starts from a saved stage snapshot. "Artificial" means RAM was edited: the player moved, life refilled, or a value set as stated.

## Classification audit
| Check | Result | Evidence |
|---|---|---|
| Opcode fetches against map kinds | 13,046 of 18,938 opcodes now seen running (11,089 before). None outside Code | t_reads.log, t_cov.log, t_cov2.log, t_cov3.log, t_forms.log, t_climb.log |
| PRG data reads against map kinds, 39 frames in 13 states | 87 of 399 data and text regions read; no read hit Code or Padding | t_reads.log |
| Code never executed in round 1 (82 regions) | Every region ends in a return or jump and has a caller or a handler table entry. 51 of them are still not executed | audit.txt, t_cov.log, t_cov2.log, t_cov3.log |
| Data that decodes like code | 9 regions contain a run that decodes; none has a caller, and all are tiles, pointers or scripts with a known reader | audit.txt |
| Padding | 11 regions, all zero, each directly after the last used byte. Five shape pointers hold $BFC8, the first padding byte of bank 11, which confirms that edge | audit.txt, orphans.py |
| Calls from the fixed banks into $8000-$BFFF | 11 call sites. Eight have one bank, which is right. The two sound calls have no bank in the walk; traces show 12/13. $E743 is below | bankctx.txt |
| Internal header | PRG sum $6598, CHR sum $5FFA and check byte recomputed and equal | not saved as a log |

The data-read check takes the last PRG read of each instruction, so it is a sample, not proof for the regions it did not reach.

**15:$E743 `jsr $B7CF`.** The walk followed this call with banks 1, 7 and 8. Bank 7 does not decode there and added nothing. Bank 1 lands on code that is reached anyway. Following it only with bank 8 gives the same opcode set; not following it loses the 36 opcodes of Block_Smash. In the game the target ran with PRG banks 6, 8, 14, 15 (mouse form, artificial).

**98 orphan bytes in the metasprite area.** All are explained:
- 64 bytes are the offset lists of shapes $0E, $18, $1A, $1B, $20, $22, $8A, $8B and $91. The shape tables point to them, but no frame header names these shapes.
- 30 bytes are the ends of shapes $2E, $4F/$51, $4D, $BB and $65, which are longer than any frame needs.
- 4 bytes (10:$9632) are the last two tile pairs of animal frame $4B. Its shape $BB has 15 entries; the header uses 13.

**CHR banks $12, $13, $18, $19.** NightSeaTileBanks (14:$D1DE) holds $0C, $10, $12. The toy train code steps chrBank1 through $16, $18, $1A. Both sequences were seen running: the first from an idle unedited snapshot, the second after a warp. Each value selects a 2 KiB pair.

## Behaviour tests
| Claim | Result | State |
|---|---|---|
| Manta ray dives use only the fifth vector | Confirmed. 120 of 120 poked random states took it; 19 of 120 kept the chosen start X. Three dives in a fight fit too | artificial entry; the three dives used the game's own random numbers |
| groupCount+2 stays up after a star burst | Confirmed. It rose to 20 while 1-3 objects of the group were alive. Only stage setup clears it; an area change does not (from the code) | artificial entry |
| A bat below the player flies away | Confirmed. Player 64 px above: 69 px down. Player 80 px below: 86 px down, as the 70/64 factor predicts | artificial |
| King orb aimed right and down faces left | Confirmed, 5 of 5. Right and up faces right, 4 of 4 | artificial |
| Sprites one pixel lower right of the view's left edge | Confirmed. Y 102 at -1 px, 103 at 0 px | artificial |
| Forest palette | It animates a full-height waterfall, one step every 4 frames | artificial |
| Status bar | Covered from the bottom up, uncovered from the top down, no sliding | natural (Right held) |
| Penguin rain index 11 | Confirmed: a piece at camera X + $BD | window number poked |

## Unused sounds and object types
- Sounds $0B, $13, $1D and $1E cannot be requested. Every Sound_Queue call loads a constant except one, which reads StageMusic (stages 0-9), and that table holds none of them. The queue has no other writer.
- Types $0E, $4E and $4F cannot be created. Spawning takes its type from the stage object lists or from direct calls, and none gives these values. Types $0A-$10 are never spawned through the table either; form code calls their handlers directly.
- New: type $35 (flame pointing right) is also never placed.
- New: type $4F could not exist even if it were placed. Platform_Create has no branch for variant 4, so it would make an ordinary vertical platform.

## Gameplay gaps closed
- S20: the roll shows 14 pages and ends with PRESENTED BY CAPCOM. Then the sprite title "The End" fades in and all tasks stop. **There is no return to the title.** The picture did not change in 1500 idle frames or after Start, A and B. Artificial start (boss-defeated task set by poke).
- S21: forms 2, 7 and 8 walk on the ground (1.5, 1.125 and 1.0 pixels per frame; the mouse met a wall after 20 pixels, so its speed is from the code) and jump. Forms 2 and 7 cling, climb and leap off walls. The form was poked; mounting by candy did not work in these runs.

## Lead
R1-META-01 in analysis/leads.json: seven map records (evidence text, one entry split at 8:$B7CF, 22 bytes Data to Padding). Ranges and recipe are in the entry. Gain: 0 newly classified bytes.

## Proposed commentary corrections
| Place | Old | New |
|---|---|---|
| uncertainties.md, Bank context | "The static walk of phase 1 resolves this call to bank 7" | The walk tried banks 1, 7 and 8; the map is right. Confirmed in the game with bank 8 |
| PaletteTask_Forest | "three background colours (probably water)" | three colours of the waterfall; remove the entry from uncertainties.md |
| StaffRoll_NextPage @rollFinished | "change two sprite colours for 16 frames, then set the final ones" | fade in the hidden sprites "The End": colours 22-23 equal the sky ($21) until now |
| Sprites_StaffRollNemo | "Nemo's head and body at the window." | first 10 sprites Nemo, last 14 the words "The End" |
| Dialogue @clearPage (game.asm line 37614) | "The bar is blanked line by line from the bottom..." | text is right but belongs to NpcMessage_Run |
| MantaRay_ChooseAttack @diveIn | "So the draw repeats until it is at least $CC..." stands before the code it explains | move it to the four BCC after @chooseVector |
| ObjectFrames, AnimalFrames ("not reached from any frame table"), uncertainties.md | bytes without a user | last two tile pairs of animal frame $4B, see above |
| Shapes | shapes $0E, $18, $1A, $1B, $20, $22, $8A, $8B, $91 are not labelled; their bytes run on in the list before | label them; note that no frame uses them and that $2A, $6B, $76, $7C, $BD point to the end of the list |
| FlameRight_Spawn, FlameRight_Update | no remark | no stage places type $35 |
| PlatformSpare_Spawn | "Variant 4. No stage places this type." | add: Platform_Create has no case 4, so this would create type $4B |
| UnusedTailBank9, UnusedTailBank13 | Data in the region header | Padding, after the map lead is applied |
| PaletteTask_NightmareSlow | no remark on the stage test | the branch for stage 9 is never taken; only stage 8 starts this task |
| uncertainties.md, mistakes section and last line | "None was tested in a running game" | manta ray, group count, bat, king orb, penguin rain and sprite Y were confirmed in r1 redirect |
| handoffs/r1-commentary.md (history, leave as is) | "The status bar is uncovered from below" | uncovered from the top; the source comment is already right |

## Deferred
- Frog_HorizontalMotion, the double count in Eyeball_Spawn and stripCount: read from the code only. They have no visible effect to test.
- Mounting forms 2, 7 and 8 by feeding: each form's movement code is covered, and mounting was seen in round 1 for the frog. A longer scripted approach would add little.
- Regions still not executed: listed at the end of t_cov3.log. Some did run between traced frames (their objects appeared). Others need particular collisions or menus; their role and bounds are established from the code.
- Kana tiles as a leftover of the Japanese version: needs that version, which must not be downloaded.

## Recommendation
Apply R1-META-01 and the corrections, then run the final editorial audit. No open question would change a byte's classification, so no further redirect round is needed.
