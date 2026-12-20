# Round 2 redirect handoff

- Input checkpoint: `pass-002`. ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown). Proposed byte changes: 0.
- Status: complete. Map, state, source and toolkit are unchanged.
- One ready lead, **L8**: 30 corrections in [corrections.json](redirect/round-2/corrections.json), 16 for errors and 14 that add an explanation. Names and comments only.

## Main errors (L8)
- `TileNameCursor` is not a cursor. It is the exclamation mark for the LETS PLAY JEOPARDY! messages.
- `FontBoardValues` and `TilesBoardSpacer` are wrong names. The first is the upper half of the board title; the second holds the dollar values.
- `WaitSprite0Split` waits almost seven scanlines, not the rest of one (measured).
- `TextSkillEasy`, `TextPromptBlank` and `NmiPhase_SkillPrompt` describe the wrong screen line.
- `FaceTileBase` holds the first tile minus one. `PortraitTable` lists portraits 4-7 in reverse.
- Countdowns last one second longer than their start value.
- Two sound-effect group comments covered twelve effects they do not describe.

L8 renames five regions, so the map labels and the source must change together.

## What was reviewed
- **Constants from round 2:** each changed line was read against its routine. No misleading constant and no wrong PPU address, sprite attribute or cursor shape was found.
- **Data comments:** most bank 0 tables and texts, all tile scripts, and the attribute, sine and effect tables were decoded from the ROM. Topic and song groups were checked by structure only.
- **Group comments:** sound except for the effects above.
- **Open items:** answers are under `answered_uncertainties`. The purpose of five `DelayLoop`-style waits is still unknown.

## Rejection review
The [round 1 review](round-1-redirect-handoff.md) was checked against the ROM and source. Its closures stand.

| Closure | Check made here | Limit |
|---|---|---|
| L1, `TextLessThanFive` | New evidence: extra end marks in its middle line make it unprintable as ordinary records | Does not prove the bytes dead |
| L3, portrait 6 | Pointers 9 and 10 lead to code at $C358. Its two reaction routines use only 0, 5 and 8 | Concerns portrait 6 only |
| L5, code without a caller | Claims only that no route was found, and rests the Code type on decoding. This is the right scope | $BC97 ($8E) stays unexplained |

Also found: the third pattern in `BoardRowTiles` is never drawn. No byte's type is in doubt, and no further test would change a conclusion.

## Next
Apply L8 in a short disassembly and commentary round. No later redirect is needed unless that work finds something new. No new toolkit issue.
