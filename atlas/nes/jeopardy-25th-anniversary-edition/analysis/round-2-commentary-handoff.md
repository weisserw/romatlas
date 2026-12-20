# Round 2 commentary handoff

- Status: complete on checkpoint `pass-002`; no remaining ranges. ROM classification is unchanged at 100.00% (131088 / 131088 bytes; 0 unknown).
- Source: `commentary/source/game.asm`. Reading copy: `commentary/reading-after.asm`.
- Verification: byte-identical rebuild. `commentary.py audit` passes with 774 regions and 847 units. An in-memory `archive.py` recipe from a fresh baseline restored the exact source.
- The round 1 commentary was moved unchanged to `analysis/round-1/commentary/`.

## Checker (`analysis/tools/check_commentary.py`)
| Check | Before | After |
|---|---:|---:|
| ROM pointers in split immediates (new check) | 12 | 0 |
| Numeric immediates | 1,449 | 791 |
| of which explained on the line | 0 | 146 |
| Raw ROM / RAM operands, address-like or generic names | 0 | 0 |
| Code regions without a purpose comment | 0 | 0 |
| Data regions relying on a group comment | 255 | 255 |

The checker now takes another listing as an argument and reports the remaining immediates by kind. They are zeros (263), masks (131), comparisons (78), small additions (68), loaded values (65) and loop counts (40), besides the 146 above.

## L7
All 16 corrections are applied, with the amended FormatScore text and the LoadBoardFont correction. The split-pointer check found more than the six listed:
- `PlayKeySound` chose its sound channel with the raw far-call numbers `$0C` and `$03`. They are now `<FarStartNoiseEffect` and `<FarStartPulse1Effect`.
- The four `FarCall` copies set the page `$80` as a number.

The map labels `DrawBorderBottomRow`, `UnreadByteAfterTileBases` and `Portrait5_Expression2Unlisted` are used in the source. `QuestionPrefixText` was added above its 16 named records, so every map label is now present.

## Also corrected while rereading
- `PrintClueText`: the branch called "lower position" moves the clue up, to row 5. It is now `@upper_position`.
- `ClueTimedOut`: the loop called `@hide_timer` hides sprites 0-4. The timer digits are sprites 6-9, so it is now `@hide_cursors`.
- `AnimateGlobeLetters`: letters behind the globe are also mirrored.
- Two compare-and-branch pairs, in `TitleScreenFrame` and `ResultFrame`, have no effect and now say so.

## Note for the next worker
- Do not write ca65 `.define` macros called like functions, such as `ROW(3)+1`. ca65 takes the rest of the operand as part of the argument. The source uses plain expressions, such as `NAMETABLE+9*SCREEN_ROW+3`.

## Markdown for the archive step to classify
`archive.py` will ask about these files, besides this one:
- `analysis/round-1-disassembly-handoff.md`, `analysis/round-1-commentary-handoff.md`, `analysis/round-1-redirect-handoff.md`, `analysis/round-2-disassembly-handoff.md`
- `analysis/redirect/round-1/report.md`
- `analysis/round-1/commentary/`: `AGENTS.md`, `prompt.md`, `workflow.md`, `progress.md`, `uncertainties.md`, `editorial-audit.md`

## Open
No new question for redirect and no ready lead. Remaining uncertain meanings are in `commentary/uncertainties.md`. No new toolkit issue; TI-3's workaround (`VOLUME_FADING`, `Portrait0_Expression0`) is kept, and new names avoid the pattern.
