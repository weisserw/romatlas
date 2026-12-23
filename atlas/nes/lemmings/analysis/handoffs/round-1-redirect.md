# Handoff: round 1, redirect

- Input: checkpoint pass-001, 0 unknown bytes. Changed: research and lead records only.
- Records: `analysis/redirect/r1-open-questions/result.md` (all answers, kind of evidence, scripts), `analysis/leads.json` R1-01 to R1-14.
- No byte changes kind and no boundary moves. **No further disassembly round is needed.** A short comment-only commentary edit is.

## Answers
| Question | Answer | Kind |
|---|---|---|
| Rating on briefings | Missing for Tricky, Taxing and Mayhem | natural |
| Digger on floating or dying lemmings | Used up without digging; in traps it also cuts the rise short | artificial |
| States 12, 20, 21 | As commented | assisted (level select; state 12 also cursor and slot) |
| Trap kind 2 | Collapsing floor; the comment is wrong | assisted (level select) |
| Explosions | Class 2 erased, class 1 kept; tileset 1 not completed | artificial |
| Shrug to builder or basher | Builder: one wrong tile for one step. Basher: none | artificial and static |
| Loader, song start | Traced, no fetch outside Code | natural |
| Whole levels | Tricky 11 and Taxing 11 completed; Mayhem 18 timed out at 3 of 13 | assisted |
| Region | US 1992 well supported, not proven | static and sources |

## Commentary corrections
The first two are wrong; the residue comments are incomplete:
| Label | Current wording | Observed / new wording |
|---|---|---|
| LemmingWalk, @triggeredTrap | "Only starts the animation. The terrain class at its place does the killing." | The trap tiles are class 0 and Fun 16 has no deadly tile. New: "Only starts the animation. It is a collapsing floor: the last frame leaves a gap, and lemmings fall through it." |
| AssignMiner, @leaveShrug | "so a shrugging lemming may then show wrong tiles while it walks to its place" | New: "so a builder shows one shrug tile for a single step. A basher starts at once, because a shrug always begins at a whole tile height." |
| BuildResidueBank0 | "No structure was recognised." | Equal to EndingCrowdPatternTiles from +3160 |
| BuildResidueBank1 | "the end has no recognised structure" | 1,140 bytes preview tiles, 180 bytes older LevelPreviewTable (pointers $190 higher), 104 bytes ending crowd tiles |
| BuildResidueBank2, 3, 4 | "share bytes with each other and with collision masks of bank 1" | Bank 2: 1,776 bytes of bank 1 at the same address. Bank 3: 408 of bank 2, then 1,776 of bank 1. Bank 4: 1,648 of bank 1. Then the same 1,424 bytes as bank 1's tail |
| BuildResidueBank5 | same sentence as banks 2-4 | 2,468 bytes preview tiles, the older table, 104 bytes of unknown origin |

Useful additions:
- TriggeredTrapTiles, AnimateTraps, TRAP_TRIGGERED: call it a collapsing floor.
- AssignDigger: in the two trap states with a height table the write sets the table index to 6.
- StaleProgramImageInChr: one edit older; it still has menu block $B3 (4 bytes at $F4C9), so later data sits 4 bytes higher.
- StalePasswordText: its first 4 bytes are the end of PasswordRatingUpdates in that build; the other 28 were left-overs there too.
- uncertainties.md: close items 1 to 5, item 7 (boundary confirmed) and "its version is unknown"; update the residue entry and the region entry.

## Challenge review of the weakest classifications
| Claim | Decisive evidence | What it rules out | Strongest alternative | Verdict |
|---|---|---|---|---|
| Tails of banks 0-5 are data | Every segment equals known data, except 104 bytes | Code in the matched parts | The 104 bytes are code: no plausible run there | Data stands |
| Residue in banks 6 and 7, stub gaps | Decoded from every start: at most 10 plausible instructions in a row, against 36 to 139 in real routines. Strong single-bit bias | A coherent routine | Encrypted or packed data: no reader exists | Data stands, origin unknown |
| StaleProgramImageInChr is data | Coherent older code at origin $E000, but in CHR ROM | Nothing about its content | Mark as Code: the CPU cannot fetch it here | Data stands; content is well understood |
| StaleResetFragment, UnreferencedStartFalling, stub copies are code | Real instruction sequences, equal or nearly equal to live routines | Data tables | None credible | Code stands; "dead" rests on static search and partial tracing |
| Metasprite44 is 9 bytes | 17 bytes would cover Metasprite45 and part of the pointer table | Four stored parts | None | Boundary stands |
| Unreferenced patterns | Own pointers, valid grammar, exact ends | Padding | None | Stands |

The code scan tests documented opcodes with plausible operands. It would miss a very short fragment.

## Unresolved
- Origin of 104 bytes in bank 5, 485 before the cutscene code, the last 31 of bank 6, 779 in bank 7 and the stub gaps. No reader and no matching source in the ROM; further search has little prospect.
- Explosions in tileset 1; a solved Mayhem level.
- Difference between the US and European versions; needs a second dump supplied by the user.
