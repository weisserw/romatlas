# Round 3 disassembly handoff: COMPLETED (classification 100%, ROM not yet complete)

- Input: round2-disasm and analysis/handoffs/round-2-redirect.md.
- Checkpoint: `round3-disasm` (maps/round3-disasm.json, generated/round3-disasm, analysis/round3-disasm-verification.json: ok, byte_identical,
  map sha256 b188f8e4...). maps/current.json and analysis/state.json match it.
- ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
- Code 60,860, Data 86,612, Image 114,688. Per-bank table: analysis/progress.md.

## RD2-L02: verified
CHR 8K banks 14 and 15 (physical 0x3C010-0x4000F) changed from Image to Data.

| Physical range | Regions | Content |
|---|---|---|
| 0x3C010-0x3C883, 0x3D010-0x3DB57, 0x3E010-0x3E757 | 61 `ChrScreen_XX` (XX = ChrScreenTable offset) | PPU write lists; each region includes its padding, the exact list end is in the evidence text |
| 0x3C2B2-0x3C2BF | `StoryScene1PpuTemplate` | 12-byte record for QueuePpuStrings and 2 $FF |
| 0x3EA10-0x3EF36, 0x3F010-0x3FFDA | `MessageText_Bank1E`, `MessageText_Bank1F` | 96 messages, 95 distinct texts, each ending with $FF |
| 0x3C884, 0x3DB58, 0x3E758, 0x3EF37, 0x3FFDB | 5 unlabelled | $FF fill: 1,932, 1,208, 696, 217 and 53 bytes |

Checks:
- v_chr.py runs all 63 table records as WritePpuStringsDirect would. 61 are used, 2 are empty. Lists do not overlap, are at most
  244 of the 255 bytes read, and write only to $2000-$2FFF. The text of each bank is contiguous from first message to last terminator.
- Besides LoadChrScreen and the text printer, two routines read CHR directly. CutS1_InitPart5 reads `ChrScreen_60` and patches it.
  StoryInit_Scene1 reads $8F bytes from $1C:$220.
- Correction to r2-a1: the 26 bytes at 0x3C2A6 are not leftover. StoryState_Scene1 patches and queues the record at
  ChrReadBuffer+$82, which is 0x3C2B2. Only the two $00 bytes at 0x3C2B0 have no known consumer.
- Not pattern graphics: every constant, room-header and dialogue-table value for CHR banks is at most $1B. Only ReadVramToBuffer
  selects $1C-$1F, and the next NMI mode handler or screen set-up restores the bank.
- Story run S25: 220 of 220 sampled text bytes match ROM. In 12 traced frames of text, banks $1C-$1F had 12 PPU reads, while
  bank $1A had 196,656. The 12 frames that include the scene 3 set-up had 1,032 reads, which is four list loads plus text.
- CHR 4K banks $00-$1B: the contact sheet (sheet.py) shows tiles in all of them, and none is read as data by known code. They stay Image.

Limits: the trace covers story scenes only. For other screens the no-graphics claim rests on the static check of bank values.

## Next: commentary
- RD2-L01 (ready, unchanged) and RD3-C01 (new). The source and review must be updated for round3-disasm: labels CHR_Bank_14 and
  CHR_Bank_15 no longer exist.
- Fix the StoryState_Scene1 comment: the queued record has 7 tiles, not 4.
- Then the final editorial audit and byte-identical verification.

No new toolkit issues found. No server is left running.
