# Investigation ledger

Initial checkpoint had no reviewed regions. See the round entries below for subsequent decisions.

## Round 1 disassembly — pass-001

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Internal union is continuous from $00000 to $20010 exclusive. 22,881 code bytes in 11,451 instructions and 108,207 non-code bytes including the header. All 630 regions carry evidence. Aggregate fetch coverage spans 3,307 instruction starts (6,480 bytes, including artificial observations). Full commentary and editorial review pending. No incoming lead IDs.

| Physical 8 KiB PRG | Code | Other classified | Unknown | Fetched bytes |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 0 | 0 |
| 0 | 0 | 8192 | 0 | 0 |
| 1 | 0 | 8192 | 0 | 0 |
| 2 | 0 | 8192 | 0 | 0 |
| 3 | 0 | 8192 | 0 | 0 |
| 4 | 0 | 8192 | 0 | 0 |
| 5 | 0 | 8192 | 0 | 0 |
| 6 | 638 | 7554 | 0 | 426 |
| 7 | 0 | 8192 | 0 | 0 |
| 8 | 0 | 8192 | 0 | 0 |
| 9 | 0 | 8192 | 0 | 0 |
| 10 | 3273 | 4919 | 0 | 1760 |
| 11 | 5979 | 2213 | 0 | 1241 |
| 12 | 5156 | 3036 | 0 | 1097 |
| 13 | 1138 | 7054 | 0 | 355 |
| 14 | 5845 | 2347 | 0 | 914 |
| 15 | 852 | 7340 | 0 | 687 |

[Verified baseline](baseline-verification.json) and [pass-001 rebuild](pass-001-verification.json) both byte-identical to input SHA-256 72faa25c81e9535b39b5e2b2242e930bc55ff0d1131f9baf1920930d43692ce8. map.validate succeeded. Saved [internal state](state.json), [current export](../maps/current.json), [checkpoint](../maps/pass-001.json) and [assembly](../generated/pass-001/game.asm). Pass map SHA-256 bcf70bdbdde7973fb457901b6086a042c666306487ff3d1d08655b29d2716bca.

Evidence in [scenarios](scenarios.json), [bank-aware listing](d1/listing), [gap inspection](d1/review), [traversal](d1/walk.py) and [annotation definitions](d1/annotate.py). Title, jump, field and menu by normal input. Artificial transitions reached the overhead world, mountain, dialogue, boss, opening doors and terminal message. No claim of unaided completion. No unresolved physical gaps. Next review static-only entries, inline dispatch boundaries and readable behavior across the generated source. [Toolkit issues](toolkit-issues.md) — no toolkit issues found.

### Structural decisions and reachability

* Verified reset/NMI vector targets against initialization and PPU save/restore code before static discovery ([reset](d1/rootc000.json), [interrupt](d1/rootc0f6.json), 500-instruction cap, static only). The toolkit stops early at conservative stores. Extended with [walk.py](d1/walk.py) using physical analysis.decode successors and actual fetched roots. Earlier exploratory result in d1/result is superseded. That script cached a decoder run past a 16 KiB boundary and incorrectly reused relative branches based at $C000 for $8000. Constraining each cached instruction to its starting bank removed conflicting reset paths. Final listing checked for overlaps and unofficial opcodes, with neither found. No trial was mapped before review.
* Mapper 2 logical bank b in this listing denotes effective slots [2b,2b+1,14,15] at $8000. Fixed code uses [null,null,14,15] when the selected pair is not intrinsic. $C0EC writes X via the identity table. $C111 selects bank 6 for $8CA9 and $C144 selects 3 for the frame tail at $8000 after fixed sound work. $C53E selects 6 for $9235. $C173 reads parallel task bank and handler entries, then tail-jumps. Eleven populated entries feed matched routines and five slots are zero. $D341 and the associated fixed actor handlers operate with bank 5 from $B2B3/$B2FE, sharing the saved substate on stack, slot $1E and $08 progress counter with $B0CB and related code. Banked callers rely on restoration by fixed transfer code through $C193 indexed by current task. $E235 dispatches sound operands via LE words $E246 through $E259 to routines advancing stream Y and channel fields. No claim that all conceivable nibbles are valid.
* Verified 31 inline tables after $C0DB calls. The dispatcher consumes the JSR return address and pushes high then low from PC+1+2A for RTS. The [counts](d1/walk.py) stop at coherent handler entries with shared variable contracts, branch joins and calls. Examples include task/substate arrays at $804F/$806A in bank 6, 33 object kinds independently mirrored at bank 5 $8093, $B13B columns and fixed $D356, plus matching PLA paths consuming the mode pushed by $D34D. Null slots do not seed code. These bounds describe the inline data, without asserting that every entry can be selected. No fallthrough past paired BCC/BCS at $934C or BEQ/BNE at $944C in bank 6.
* Two inferred entries merit explicit review. $C780 starts immediately after the mode-indexed 0F/10 pair and sign-extends the ASL carry into $00, then enters the same variable-count shift loop as four callers at $C78A, here with Y=3. Bank 6 $9354 follows a four-byte $40-stride sequence and transforms the $FF stack cursor using $C55D, matches the $9235 path's bucket/threshold/field lookups, and loops over the two $038A/$040E bitplanes with a count and balanced RTS. These register and buffer dependencies independently support code, even though direct callers are unresolved.
* [Gap audit](d1/review) gives physical non-inline intervals, leading bytes, indexed bases and referring offsets, sample JSR-like coincidences and constant runs. Cross-bank reads were resolved separately. $C791 streams eight-byte groups from a source with bank in low three bits and page high bit forced. Bank 6 $8618 expands 63 packed entries. Transfer size is eight times the $8892 count (zero means 256), plus $800 per destination low-bit repeat. Intervals cover the first two banks and all except local $2E70–$2FFF in bank 2. The latter repeats aligned plane rows with all-zero second planes and border motifs through the next tile set. Title and epilogue queues use the same encoding. $C1D4/$C805 select bank 4 for area dictionaries and $C34C selects 6 for $B000 background data. Bank 3 dialogue has 31 pointers meeting the first message and FE/FF grammar. Nine epilogue records exhaust $A600–$A6DE plus final zero at $A6DF. The final F2 D5 FC audio pattern precedes alternating bytes at file $1FE45. Generic constant islands were checked for indexed reads, repeating patterns and conflicts. Zero-run boundary EA bytes recur immediately before aligned sections, including bank 3 $A1FF followed by more zeros. No isolated NOP execution inferred. Specific semantics within packed layouts, exact source grouping, unused selectors and natural use of static routines remain open.
* Timing probe [test.py](d1/test.py) halted on its 30 s limit at frame 37, superseded by [bounded windows](scenarios.json). An early exploratory route 40 neutral, 4 Start traced, 90 neutral reached the empty cliff [view](d1/start.png). Its initial pager was interrupted because next_offset remains at total, fixed by checking total in play.py. Final samples have zero aggregate drops. Detail capacity zero intentionally discards detail, exact counts retained in each JSON. Step budgets completed on the retained routes. Replay room and victory writes are based on $8553/$8654 and $D412/$D41E. Story shortcut leaves graphical residue from skipped setup. No evidence of a natural boss defeat or correct full end presentation.

## Round 1 redirect • pass-001

[Read-only audit and closure checks](redirect/r1-a/handoff.md) found three ready corrections R1-sprites, R1-axis and R1-spawn. Counted records and zero-delay restart establish two data boundaries inside apparent zero runs. Scroll propagation confirms axis reversal. Dispatch and standalone code review found no new entry. No outstanding unknown bytes or further identified actionable avenues.

## Round 2 disassembly — pass-002

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

All 634 regions carry evidence. Only prior IDs 10, 11, 414, 415, 525 and 526 changed, with four new Static data splits. Sort by offset for traversal. Code, views and fetch evidence are unchanged. 22,881 code bytes and 108,207 other bytes. Saved [scenarios](scenarios.json) document 3,307 fetched starts covering 6,480 bytes including artificial routes. Normal menu and field, patched overhead, mountain, NPC, boss attack, doors and final text already cover representative milestones. No separate credits path identified after $A711 clears the task. Further replay would not distinguish these data boundaries. No new state edits or execution claims.

* R1-sprites verified. [6,7,14,15] $806F/$8074 and $80BF–D7 select directories at $8139 and $8674. Forward parsing matched every distinct pointer to 71 player and 164 actor records. $993B needs six tuples including Y at file $D963 before fill at $D964.
* R1-axis verified. [12,13,14,15] $855A–74 loads $8716 with X=1 and $86CA for X=0. $919F/$91AA route $17/$16 to $10/$11. $C117 resets the latch before horizontal then vertical $2005 writes. $16 wraps at 240. Swapped names on the original 76-byte columns.
* R1-spawn verified. [12,13,14,15] $AB22–AB97 handles delay, packed repeat and cap, repeat delay, variant and position. Simulating cursor progress yielded 11 lists from 12 pointers. Eight records from $AD20 require restart zero at file $1AD58. Fill begins $1AD59. [10,11,14,15] area 02 key 01 selects 11 at $9AE1–E3 and task 8 selects bank 6 $AB0F. Static case only.

[Independent checks](d2/verify.py), [listing](d1/listing), [map edits](d2/apply.py), [lead history](leads.json). No retries warranted without contradictory evidence. New splits separate directories and records. No change to natural selector or standalone helper uncertainty.

| Physical 8 KiB PRG | Code | Other classified | Unknown | Fetched bytes |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 0 | 0 |
| 0 | 0 | 8192 | 0 | 0 |
| 1 | 0 | 8192 | 0 | 0 |
| 2 | 0 | 8192 | 0 | 0 |
| 3 | 0 | 8192 | 0 | 0 |
| 4 | 0 | 8192 | 0 | 0 |
| 5 | 0 | 8192 | 0 | 0 |
| 6 | 638 | 7554 | 0 | 426 |
| 7 | 0 | 8192 | 0 | 0 |
| 8 | 0 | 8192 | 0 | 0 |
| 9 | 0 | 8192 | 0 | 0 |
| 10 | 3273 | 4919 | 0 | 1760 |
| 11 | 5979 | 2213 | 0 | 1241 |
| 12 | 5156 | 3036 | 0 | 1097 |
| 13 | 1138 | 7054 | 0 | 355 |
| 14 | 5845 | 2347 | 0 | 914 |
| 15 | 852 | 7340 | 0 | 687 |

map.validate succeeded. [State](state.json), [current export](../maps/current.json) and [checkpoint](../maps/pass-002.json) SHA-256 5a29f8ce1f5e4f60d95f7a7d97fc24f938d64702485b81bbac769eef80531f22. [Assembly](../generated/pass-002/game.asm) [verified byte-identical](pass-002-verification.json) to 72faa25c81e9535b39b5e2b2242e930bc55ff0d1131f9baf1920930d43692ce8. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Full current-source commentary and editorial audit pending.
