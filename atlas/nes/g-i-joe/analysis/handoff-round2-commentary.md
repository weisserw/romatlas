# Handoff: round 2, commentary

- **Scope:** commentary for checkpoint pass-002 (2,598 regions). The map and analysis/state.json were not changed.
- **Source:** commentary/source. It is generated from commentary/annot; see the README there before editing.
- **Round 1:** kept complete in analysis/round-1/commentary, with the scripts of that time in analysis/round-1/tools.

## What changed
- All regions changed by pass-002 have names and comments. Notes were carried over by address; notes for merged or split regions were replaced.
- Pointer tables are now written as `.addr` lines with a note per entry (wordtables() in analysis/tools/consts.py).
- The corrections listed by round-1 redirect were checked against the code and made. One statement of redirect was wrong: it puts HURRY UP after part 3. It comes after part 4 and before part 3.
- commentary/uncertainties.md was brought up to date, with a list of settled items.

## Check of existing comments, first part
Read by the same worker who edits the comments, against the instructions. Routine counts are approximate. "Wrong" counts routines with at least one wrong statement or name; corrections already listed by redirect are not counted.

| Bank | Routines read | Wrong | Share | What was wrong |
|---|---|---|---|---|
| 6 | 20 | 4 | 20% | debris speed, a reason, two wordings |
| 7 | 40 | 11 | 28% | polar speeds four times too low; bombs, turret frames, Destro limits |
| 8 | 45 | 0 | 0% | - |
| 9 | 45 | 5 | 11% | shot count and start height (CableSoldier), Shadow delay, rocket called a retreat, hook offset, two state constants |
| 10 | 45 | 5 | 11% | HURRY UP place, portrait row count, bomb sign movement, status screen cursor and colours |
| 11 | 6 | 0 | 0% | all routines of the bank |
| 12 | 50 | 3 | 6% | part order with swapped names, an attribute row that is never written, A/B button |
| 13 | 50 | 4 | 8% | lift direction, crush rule, carrier entry side and wait time |
| 14 | 60 | 3 | 5% | column position when scrolling, row count; six labels said Left for the right side |
| 15 | 70 | 3 | 4% | two diagonal moves, which sprite banks are exchanged |
| Total | 430 | 38 | 9% | |

The figure 430 was an estimate. A count over the listings gives 513 routines shown in full.

- Every wrong item found was corrected.
- Banks 6 and 7 showed a pattern (Speed is 1/16 pixel with the angle routines). Nearly all their code was read, and every place that sets Speed was checked in banks 6-15.
- Comments that give a speed for MoveForward, MoveForward16 and MoveVertical with an immediate operand were compared with that operand, listed by script.

## Second part
### Remaining routines
The other 247 routines of banks 6-15 were read against their instructions (list in commentary/progress.md).

| Bank | Read | Wrong | What was wrong |
|---|---|---|---|
| 6 | 3 | 0 | - |
| 7 | 8 | 1 | first tile code (Agp_SwitchTiles) |
| 8 | 32 | 0 | - |
| 9 | 14 | 0 | - |
| 10 | 21 | 2 | row count called last row (DrawPrgScene), vertical direction (Opening2) |
| 12 | 25 | 3 | UploadHudExtra parts, effect threshold is $88 (StartSound), HurtTimer frames and gun set (DrawPlayerFrame) |
| 13 | 22 | 0 | - |
| 14 | 75 | 5 | CrossedColumn returns carry, not Z; FindMetatileDraw; queue limit; CHR slots in ClearScreen; FadeOut |
| 15 | 47 | 5 | status window raster steps (Top, Stage, Hud), story raster steps (one renamed IrqStoryTextOn) |
| Total | 247 | 16 | 6% |

Two routines of the first part turned out to be wrong as well: DrawScene (row count) and ExpandPrgRow (attribute format). They were missed there.

### CHR overlays
All 24 were compared with a disassembly of their bytes; 4 had a wrong statement: OverlayPasswordInput (fixed passwords 3 and 4), OverlayPartIntro (keys), OverlayShowPassword (nine symbols in one frame), OverlayGameOver (texts are TACTICS FAILURE and TIME UP). The lock list of OverlayStageSetup lacked stage 4. The RAM notes for ProgressFlags and SndPriority were corrected.

### Data named by script
A separate parser read the comments back and compared them with the bytes and with the pointers that reach each region. It covered every region of these types, not only a sample. It was not kept in the workspace.

| Type | Checked | Wrong | Result |
|---|---|---|---|
| Screens | 118 | 0 | rows, stage and position by map record and index |
| Metatile sets | 27 stages | 0 | tiles = 4 x attributes; every number used on a screen exists |
| Stage palettes | 27 stages | 0 | reached by the map record |
| Object lists | 200 | 3 incomplete | two lists run on into the next region; one region holds six lists |
| Metasprites | 687 | 25 | sprite count; the script skipped one operand byte of move commands |
| Sound streams | 121 | 0 | notes, channel, users, callers |
| Scene records | 28 | 28 | "row length, height" are 0 in all of them; same sentence in every record |

The three generators in analysis/tools/autoname.py were fixed and the types checked again: no metasprite count differs, and the object list and scene notes agree with the bytes.

### Block comments
Added in MoveHudSplit, ScreenToVramAddr and TextToVramAddr. In the other routines of this part the header explains the long runs.

## Verification (2026-12-15)
- `commentary.py verify`: byte_identical true, after the last edit. analysis/tools/diff.py: no difference.
- archive.py recipe and render in a temporary directory: the same 23 files. Nothing was archived.
- review.json and reading-after.asm were refreshed. `commentary.py audit` fails because editorial_audit is pending.
- 0 generated branch labels, 0 unresolved notes. 18 old-format sprite lists keep their address in the name (BulletShot_OldList_*, OverlordClaw_OldList_*).
- Runs of 20 or more instructions without a comment: 577. The longest is 89 (an interrupt sequence). In the second part each one met was compared with its header.
- input/game.nes is unchanged (sha256 e922150d...d8a6). The emulator was not run.

## Weak spots
- Every routine, overlay and region of the seven data types above has now been checked once, by the worker who also edits. The two misses found by chance show that some wrong details remain, most likely in banks 10, 12, 14 and 15.
- Not checked again: the numbers in descriptor, palette-set and metasprite-table notes (their pointers are .addr lines and therefore proven by the byte-identical build), and the hand-written notes of other data tables.
- Names of enemies, effects and sounds are descriptions.

## Left over
- analysis/scratch still holds four cache files (ins.json, loc.json, names.json, walk.pkl). Deleting them was not permitted in this session. They match the current source; mksource.py rebuilds them. Delete them before working on another baseline.

## Leads (analysis/leads.json)
- L-16, new: IrqSetupHandlers should start at 15:$F387. The word at $F385 belongs to IrqFirstHandlers.
- L-17, new: the map label PlayerStateHandlers_B002 is wrong; it is the player shot table.
- L-18, new: 12:TiltAttributes never writes attribute row $23D0. Needs a run.
- L-11: order of the parts corrected. L-13: object index tables support the extra screen rows, also in stage 10.
- L-19, new: attribute table of Rock'n Roll's portrait is 8 bytes short. Needs a run.
- L-20, new: 11:$B165 should be split into six object lists.
