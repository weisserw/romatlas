# Investigation ledger

## Round 1 disassembly (2026-12-20). Checkpoint pass-001b; verification in analysis/pass-001b-verification.json

### Architecture facts established
- MMC1 in 16 KiB PRG mode. The last 16 KiB (8K banks 14/15) is fixed at $C000.
- Bank select routine: $E70F writes A serially to $E000. $25 holds the current bank.
- Each 16 KiB bank ends with a reset stub at $FFE0, followed by vectors NMI=$D02A, RESET=$FFE0, IRQ=$D02A.
- Fixed-bank JMP table at $D02A-$D080.
- Game-mode dispatcher: $E645 uses mode $01 with the 20-word table $E681, mixing fixed-bank handlers with the bank entry points $8000/$8003.
- Per-bank state dispatchers: `lda $02; asl; tax; lda tbl,x; jmp ($0026)`. The tables end at their own first handler:

  | Bank | Table | Entries |
  |---|---|---|
  | 0 | $8017 | 13 |
  | 0 | $8058 | 21 |
  | 2 | $8012 | 2 |
  | 4 | $801D | 7 |
  | 6 | $801D | 7 |
  | 8 | $8017 | 7 |
  | 10 | $8017 | 7 |
  | 12 | $8017 | 9 |

- Two-level object dispatch through `jmp ($0011)`. The first-level tables are at $F03C (fixed), $89EC (b0), $8752 (b4), $86A8 (b6), $85D0 (b8), $8289 (b10) and $86C2 (b12).
  - Lists are accepted only when they are directly followed by their own first handler code. This rule is "self-bounded"; see tools/tables2.py.
  - 16 fixed-bank lists, plus one in bank 8 and one in bank 10, are not self-bounded. They stay unresolved (lead L002).
- CHR loader $EC50 (JMP-table $D057) copies X tiles x 16 bytes from ($0F) to PPU ($12:$11).
  - Graphics are stored as count-prefixed raw tile blocks.
  - Bank 2/3 holds a 24-entry block pointer table at $807B. Its blocks chain contiguously from $80AB to $BDDA.
  - Bank 0 holds an 8-record table at $9572. Its four blocks chain from $9592 to $BFD5.
- DPCM: $D311 reads the 4-byte records at $C000 and writes $4012/$4013. The samples are at $C040-$CFFF.

### Evidence methods (tools in analysis/evidence/round-1/tools, run from a former scratch/ directory)
- Observed: trace contextual roots from scenarios S1-S7 (ctx.json, 11k root/context pairs).
- Static: a local recursive descent (trav.py/build.py). Fixed-bank code gets context [null,null,14,15] and cannot resolve $8000-$BFFF targets. Switchable code keeps its own 16 KiB pair.
  - Result: 0 conflicts, 0 illegal opcodes, and no BRK on any static path. The toolkit decoder validated every region.
- Gap sweep (annotate3.py): 17 small gaps (427 bytes) were accepted as code. Each one tiles exactly, follows a terminator, and every control target lands on a boundary or on established code.
- Data:
  - Tile blocks anchored by loader call sites or pointer tables, with CHR RAM byte matches (chr.json, 8 states).
  - The DPCM table and samples.
  - Uniform runs of at least 64 bytes.
  - The reset stub filler and vectors.
  - Observed ROM data-read runs of at least 4 bytes (reads.json). Isolated dummy reads are excluded (TK-004).
- Artificial: the final stage (S7) was entered by writing $0019=4. Code observed only there is labelled Observed in the map. The evidence strings for banks 10/11 note that this state was artificial.

### Remaining unknowns (43,508 bytes; per-bank counts in progress.md)
- Music/sound data: lead L001.
- Unresolved object handler lists: L002.
- Bank 0 text and menu code: L003.
- Stage level/map tables at the gap starts referenced by stage code: L004. The gap-start references are bank 4 $9305, bank 6 $C374 file 0xc384, bank 8 file 0x105d0/0x10f2c, bank 10 file 0x14284, and bank 12 file 0x1955f.
- Odd 8K banks 7, 9 and 11 still have 3.7-4.1 KiB unknown each.

### Lead outcomes
- No leads existed before round 1. Leads L001-L006 were produced (analysis/leads.json).

## Round 1 redirect (2026-12-21), attempt analysis/redirect/r1-a, input checkpoint pass-001b
- Static verification of every commentary structural question and of the whole unknown complement (43,508 bytes):
  - Proposals are in analysis/redirect/r1-a/proposals-all.json (573 items) and cover 43,503 bytes. The 5 residuals are lone $60 bytes in bank 10 (lead L014).
  - Fixed/music/SFX work was done directly (tools/music.py, sfx.py, gen_fixed.py). The menu, car+river, cave and maze+space areas were done by static sub-workers following analysis/redirect/r1-a/BRIEF-static-workers.txt, then cross-checked: every Code item tiles exactly, 110 handler lists point only at code, and there is no overlap between items.
- L001: confirmed and bounded. L002: its premise is wrong (it is the SFX engine). L003/L004: consumed into L010-L013. L005: progression reached the bosses, key award and ending. L006: bypassed.
- Runtime checks (artificial):
  - car goal handler code observed;
  - cave ending player states observed;
  - space list-reached handler code observed (151 opcodes);
  - no executed opcode fell in any proposed Data item.
- Corrections to commentary:
  - car goal handler ends at 37124;
  - cave room spawn pointers are 30, not 31;
  - the VRAM helper entry is $E95B;
  - the bank 8 $956B 'code' is a stream table;
  - Space_ScreenSpawnPtrs has 34 entries.
- Details: analysis/handoffs/round-1-redirect.md.

## Round 2 disassembly (2026-12-21). Input pass-001b; checkpoint pass-002 (analysis/pass-002-verification.json, byte_identical=true)
- Result: 100.00% classified (131,088 / 131,088 bytes; 0 unknown). Per-bank counts are in progress.md.
- Batch: all 573 r1-a proposals (analysis/redirect/r1-a/proposals-all.json) were applied, plus the 5 L014 residuals. The 634 annotations are listed in analysis/disasm-r2/apply-log.json. Provenance is Static, with confidence 0.9 for high items and 0.6 for medium ones. The evidence string names the proposal ID and lead and states reachability separately. Artificial-scenario execution is noted, but is never recorded as Observed provenance.
- Independent verification (not rubber-stamped):
  - verify_props.py checked overlaps, kind conflicts, code tiling and termination, branch/JMP/JSR targets landing on instruction starts, word-list targets, and r1-a coverage against Data.
  - Only the intended conflicts appeared. The 6 flagged lists are list-pointer tables or contain $0000 slots.
  - Manual primary checks:
    - Music: StartMusicChannel $D112 reads $D3F9,y. UpdateMusic $D13D uses 3-byte events: bit 7 marks a control note; $FF stops; $FE resets the offset (loop); any other value is a rest that still consumes 3 bytes.
    - FIX-07: lda $956B,y at $955D/$9563; word $956D points to a $FF empty stream.
    - Chains: cave sprite layouts give 49 records ending exactly at $B230, 47 of them with self+3 pointers. Menu block maps give 34 and space block maps 61, each ending exactly at the stated boundary.
    - CAVE-75: $A5EC-$A60B decodes as two routines, matching the L015 page-cross proof.
    - FIX-24: $FF00 bit-noise; generic Data, medium.
- Judgement on isolated $60 bytes (L014), reviewed against evidence-policy.md:
  - A lone RTS is not accepted on its own. The in-code-stream cases are each sandwiched between established code and sit directly after a tail JMP/RTS, an idiom that recurs at many sites in banks 4, 10 and 12. The competing 1-byte-data reading has no consumer. They are kept as Code at medium confidence.
  - The $60 bytes between SFX data objects are generic Data. No reachability is claimed for either group.
- Runtime verification:
  - 7 traced scenarios (R2-*; analysis/disasm-r2/tools/exp_play.py), 14,110 executed-opcode offsets in total including the r1-a files. All of them are instruction starts inside Code regions of pass-002 (evidence/covcheck-pass-002.json).
  - Statically classified code newly seen executed (164 opcodes) is in the space screen-30 run, plus small counts in maze, select, river and cave.
  - The Space stage clear was reached: keys 0->4 and the key screen. The start state is artificial.
- Remaining uncertainties, all non-classification: L016 (maze final key, push boss, natural boss hit, unreferenced items' reachability) and L017 (commentary refresh against pass-002, applying the r1-a corrections).
