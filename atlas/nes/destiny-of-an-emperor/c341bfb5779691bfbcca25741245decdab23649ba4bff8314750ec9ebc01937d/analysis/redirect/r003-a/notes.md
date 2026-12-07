# Redirect r003-a notes (round 3, input checkpoint pass-003)

Checkpoint: maps/current.json = maps/pass-003.json = analysis/state.json sha256
3c0aebbebe54743e273015494a7208c2ac00107740e64a5b6549c48f1de6711d; ROM c341bfb5...937d.
Before: sha_before.txt (2026-12-04, interrupted start). After: sha_after.txt (2026-12-06), identical.
Classification at input: 262160/262160 (Code 35319, Data 226841, Unknown 0, 2240 regions).

The attempt was started on 2026-12-04 and interrupted with no notes. It was resumed on 2026-12-06
from the saved scratch. All probes run from this directory and use analysis/scratch-tools/m6502.py.

## 1. Classification soundness probes (all negative: no correction needed)

| probe | question | result |
|---|---|---|
| soundness.py -> soundness.json | Linear decode of every Code region in its own bank context: illegal opcodes, instructions that cross the region end, fall-through into non-code, jsr/jmp/branch targets in Data or mid-instruction | 0 illegal, 0 straddles, 0 mid-instruction targets. **432 fall-throughs into Data**: every one follows a jsr to an inline-argument routine (PrintMessageInline 281, QueueVramListInline 44, RunInlineRamCode 40, NumberToDecimalInline 19, Add24/Sub24 Inline(Y) 32, JumpTableDispatch 7, ChrUploadInline 4, MarkGeneralsInline 2, DrawSpriteListInline 1, Snd_InlineJumpTable 2). **13 "targets in Data"** are the bank-tail ResetStub copies (`sei; inc $FFD9; jmp Reset $EFC9`) in banks 0-12. The probe mapped $EFC9 to the stub's own bank. But `inc` on a $8000+ address resets MMC1, so bank 15 is fixed at $C000 and the effective target is fixed $EFC9 Reset (Code). This is a probe artifact. 35 fixed-bank calls into $8000-$BFFF have an unresolved bank. |
| inline_check.py | Do the inline-data lengths match each callee's contract? | Every FetchInlineWord user has exactly 2 data bytes and then Code. JumpTableDispatch tables are 8-80 bytes and then Code. RunInlineRamCode blocks are followed by Data (inline word). Consistent. |
| ramblocks.py | Each RunInlineRamCode block decodes at $0601, ends with `jsr $C4FB .word W`, and W+1 resumes in ROM | 40 blocks, 1676 B, 0 illegal opcodes. Two "issues" are model artifacts: 14:$B47F (W+1 = $B508) and 14:$BD65 (W+1 = $BE1D) resume at a later Code instruction, not straight after the block. Both resume points are Code region starts or instructions, and the skipped bytes are Observed code or a second RAM block executed at $0630. No conflict. |
| unresolved_targets.py | For the 35 fixed-bank calls with an unknown bank, is the target an instruction start in at least one bank? | Yes for all 35 (candidate banks 7/8/13/14 match the commentary's far-call annotations). No target lands only mid-instruction or only in data. |
| hiddencode.py | Does any Data region hide code (jsr/jmp to a known entry followed by at least 12 legal instructions)? | 0 strong hits. 6 weak hits (1-5 legal instructions) are in graphics banks 0/1/3 and bank 7 data. They are coincidental. |
| readsincode.py + inline explanation (this pass) | 1147 observed ROM Read events inside Code (tag battle_start_overworld_seed2_step12, banks 8/13) | **All 1147 are explained by execution bus reads.** Each is an operand byte, an opcode, the dummy read of the byte after a fetched instruction, or a branch-target opcode of a fetched instruction (TK-005 behaviour). 0 data-consumer reads hit code. |
| covcheck.py | Is every recorded opcode fetch (phase-1 + r002 coverage, 9123 offsets) a Code instruction start? | 9123/9123 yes. |
| covnew.py (r003 runs) | New fetches from the r003 interior visits | 3518 ROM fetch offsets, 0 outside Code instruction starts. 38 RAM-execution offsets ($0601-$06A4, RunInlineRamCode) are excluded. 2 offsets are new: Static code 14:$8027 (`jsr PrintMessageInline`, Field_Talk "no one there" path) and 14:$802C (inline-resume `jmp WaitAnyButtonThenAfterCommand`). Both are now observed in ordinary gameplay and confirm the inline-resume contract. |
| orphans.py -> orphans.json | Static Code region starts with no known entry. An entry is a fall-through, an inline resume, a decoded jsr/jmp/branch (bank-aware), or a raw word cpu/cpu-1 anywhere | Only 3: fixed $C12C, $C217 (L019) and $D55D (L012). The bank-13/14 L012/L019 fragments match only coincidental raw words (as in r002-a). The orphan set is therefore exactly the known L012/L019 set. |
| immpairs.py | Immediate lo/hi pairs that could build any L012/L019 entry (or entry-1) for an indirect jump | 0 pairs within 12 instructions. Negative. |
| e9a0.py + pointer dump | Any reference to BF 6B at $E9A0-$E9A1 (phys 0x3E9B0)? | No operand or branch reference. One raw word $E99E at 0x17CAA is bank-5 map block data (coincidental). None of the 48 WindowDescPtrLo/Hi entries is below $E9A2, and entry 47 = $EDA8 is the table end. Role still unknown. It stays generic Data. |

Bank-tail reset stub vs CHR uploads (chrsets.py): two constant-source uploads over-read into the
bank trailer. They are bank 2 $B800 ($80 tiles, mode 0, ending at $BFFF) and bank 9 $BE00 ($1F tiles,
ending at $BFEF). Both feed the 7-byte ResetStub and the trailer/vectors into the last tiles of
CHR $1FD8-$1FFF. This is a data read of bytes classified Code. The role of those bytes as the reset stub
is still independently supported: they are byte-identical in all 16 banks and follow the MMC1 reset
contract. The upload simply copies whole 2 KiB / $1F0-byte windows, so the last tiles are
probably unused. The map allows only one kind, and Code is the primary role. No correction is needed.
This could become a commentary note only.

## 2. L009 (graphics tile-set boundaries) - stale `ready`, resolved to `deferred`

L009 was created in round 1 as "labels only" and was never consumed. Bytes are classified generic tile
data, and the commentary documents "boundaries unresolved". Bounded inspection in this pass
(chrsets.py -> chrsets.json) found 10 constant-source uploads with exact extents.
Mode = (A & $0F) >> 2. Mode 0 uses 16 B/tile; modes 1/2/3 use 8 B/tile.

| asm line | bank | CPU source | tiles | mode | PPU dest |
|---|---|---|---|---|---|
| 2526 (RAM code) | 4 | $B800-$BBFF | $40 | 0 | $1800 |
| 5445 (RAM code) | 2 | $B800-$BFFF | $80 | 0 | $1800 (includes bank trailer) |
| 6846 (RAM code) | 3 | $8000-$87FF | $80 | 0 | $1800 |
| 6860 (RAM code) | 3 | $B800-$B99F | $1A | 0 | $1420 |
| 6874 (RAM code) | 3 | $B9A0-$BA1F | $08 | 0 | $0800 |
| 15599 (RAM code) | 1 | $8000-$80BF | $18 | 2 | $1C00 |
| 24624 EnterFullScreen | 9 | $BA00-$BA7F | $10 | 2 | $1000 |
| 24636 EnterFullScreen | 9 | $BE00-$BFEF | $1F | 0 | $1E00 (includes trailer) |
| 27341 LoadFieldChrBank9 | 9 | $BA00-$BDFF | $80 | 1 | $1000 (1bpp-style font, plane + fill) |
| 27447 SetupBattle | 9 | $BEF0-$BF2F | $04 | 0 | $0000 |

The other uploads use computed sources: LoadFieldSpriteChr (bank 4, FieldPaletteIndex*$800),
battle portraits (576-byte records), Obj_UploadTileGraphics and ChrStream_Step. Their set extents
depend on the index domains. Why deferred: the claim is labels-only and has no code/data question.
The final editorial audit accepted the current documentation. A labels-only split of already
classified graphics would trigger a full disassembly/commentary cycle for little porting value.
The extents above are recorded for an opportunistic future editorial pass.

## 3. Gameplay (ordinary button input from r002 town snapshot; no RAM edits)

Route, untraced unless noted, from analysis/snapshots/r002_town_east_house.json (map $7F Zhuo town).
The NES adapter needs the full held set per emulator.input. Each step is buttons/hold frames/idle frames.
- Down 16/6, Left 16/6 x4, Up 16/6 x2 -> (1,4). Snapshot was snap_town_dl (deleted).
- Then B 4/10, Down 24/6, Right 24/6 x3, Up 24/6 x2 -> below the east house door (2,9).
- Then Left 8/6, Up 16/6 -> **house interior map $1B (27)**. Snapshot **snap_town_door.json** (kept). Frame town_door_s04.png.
- Traced from snap_town_door: Up 16/6 x3, Right 16/6 x2, Up 16/6, A 4/30, A 4/60 x3 -> TALK: "There's no one there."
  (house_in_s08.png). Traced: B, B, Right, A, Down, A -> CHECK: "...searched. But found nothing."
  (house_check_s07.png). Coverage: cov_house_in.json, cov_house_check.json.
- From the (1,4) state: Left 16/4 x5, Up 16/4 x3 (town_w_s08.png), then Up 16/4, Up 16/60 -> **map 5
  interior (large house)** (big_house_s05.png). Left x2, Right, Up x4 -> next to the NPC. Snapshot
  **snap_big_npc2.json** (kept). A, A -> message $083, Liu Bei's mother: "Oh, son. You've come home safely. I
  knew you couldn't fail. You are destined to be a great ..." (big_talk_s02/s04.png).
- No shop or inn counter was found in the two interiors visited. The shop was not reached.

Live-screen text check (commentary uncertainty "character map not compared with a live screen"):
- The screen confirms $61 "'", $62 ",", $63 "." and the lowercase letters used in messages $001 and $083.
- **$EC is a period plus end-of-message.** Text_BuildLine `cmp #$ec` puts tile $63 then ends the
  message. On screen, message $001 ends "there." The commentary decoder renders it as `<ec>` and its
  decoded quote drops the period ("There's no one there").
- The screen shows a space after "," and "." ("Oh, son. You've"). The decoder prints "Oh,son.You've".
  This confirms the noted spacing approximation around punctuation/dictionary codes.
These are commentary-only items (no classification effect). They are recorded as lead L021 (deferred).

## 4. Deleted scratch
store_copy.json (server store copy), snap_town_left/dl/r/r2/house_in/house_check/town_w/big_house/
big_npc/big_talk.json (about 5 MB each, superseded by the two kept snapshots and the walk_log.jsonl
routes), and uncited PNG frames. The romatlas serve and proxy processes started by the interrupted
attempt were stopped.
