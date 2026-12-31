# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly in progress

Input is the initialized mapper 2 workspace, no checkpoint or incoming leads. Baseline pending.
## Round 1 disassembly · pass-001 · incomplete

ROM classification: 100.00% (131084 / 131088 bytes classified; 4 bytes unknown).
| Physical section | Code | Data incl. text and padding | Unknown | Observed code bytes |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 0 | 0 |
| 0 | 3600 | 4591 | 1 | 1090 |
| 1 | 2854 | 5338 | 0 | 0 |
| 2 | 0 | 8192 | 0 | 0 |
| 3 | 3362 | 4830 | 0 | 677 |
| 4 | 0 | 8192 | 0 | 0 |
| 5 | 4 | 8188 | 0 | 0 |
| 6 | 485 | 7707 | 0 | 216 |
| 7 | 1490 | 6702 | 0 | 725 |
| 8 | 0 | 8192 | 0 | 0 |
| 9 | 2471 | 5720 | 1 | 0 |
| 10 | 3208 | 4984 | 0 | 1512 |
| 11 | 1602 | 6590 | 0 | 530 |
| 12 | 0 | 8192 | 0 | 0 |
| 13 | 1470 | 6722 | 0 | 327 |
| 14 | 7700 | 490 | 2 | 4146 |
| 15 | 4610 | 3582 | 0 | 1872 |
| All | 32856 | 98228 | 4 | 11095 |

892 annotations, 892 with evidence, 52 named.
Unknown physical offsets are $0195B, $13D78, $1C38C, $1D278.

Byte-identical baseline and [pass-001](pass-001-verification.json). Internal validation passed, [export](../maps/pass-001.json) validated and generated [source](../generated/pass-001/game.asm) verified. Map SHA-256 d6d1e490130f695677785e4fcfce6c5420972eac2ce8b84e6cb644b0d89dc456. State saved with map.save. Counts from [internal state](state.json) via [metrics](pass1/metrics.py). No incoming lead IDs. No prior rejected leads to retry. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Editorial review pending.

### Evidence and reachability

* Physical offsets include the 16-byte header. Page n maps effective 8 KiB slots [2n,2n+1,14,15]. Fixed code can run across pages. Null switch slots indicate unresolved or immaterial context for static fixed paths. Observed fixed routines use representative actual contexts with all alternatives in [all.json](pass1/all.json). Header and page tails match iNES UxROM and the repeated SEI/JMP stub before three words. Switchable pages point to $BFF1. Only the fixed $FFFA words select NMI $C11F, reset $FFF1 and IRQ $C19E. [Vector discovery](pass1/vectors.json) reached 35 candidates with a 100-instruction limit, no diagnostics. Observed discovery sample bounded at 30. RPC decode and references verified the reset jump, register save, RTI and $D29C indexed load. The observed sample exhausted its cap.
* $D293 computes 9 times $33. $D31F has 21 records with page, return address, NMI pointer and bank, idle pointer and bank. Initializer is the stacked word plus one, demonstrated by PHA high then low and RTS. First raw pointer hypotheses $8DA8 and $8D5B from analysis.pointers become $8DA9 and $8D5C. Records stop before the incompatible $E4 page and alternate data layout. $C362/$C37D wrap indirect calls with $C397 switching and restoration. The fixed sound gates select page 5, call the $8000 JMP directory at three-byte intervals, then reload $31. No switchable-page code in this graph stores directly to mapper addresses or calls the latch routine.
* [Closure](pass1/classify.py) reads the configured toolkit opcode description, checks direct and relative paths in their physical windows and rejects overlaps and unsupported opcodes. The $C62F BPL loop exits with N set, so $C631 BMI is unconditional and $C633 is data. Callback batches include the four crew lists selected at $983A, page 5 indexed APU handlers whose $0437/$0438 callback slots are rewritten by $86DE, and fixed ship updates using parallel $05CA/$05D3 slots. The callback loop at $DADC pushes $DAF7 to return to $DAF8 after indirect dispatch. Shared $D71F/$D7BB movement and $D9A1 drawing calls, indexed flags and independent returns support the handler boundaries. Related standalone helpers include repeating frame masks over $1D, paired coordinate carry and borrow routines over $04AD/$04BD and $04CD/$04DD, and complementary status returns $C91D and $C922. These are structural inferences with no claim that all selectors occur. [Build](pass1/build.py) adds page trailer stubs and separately records annotations, bank views and provenance. [Candidates](pass1/candidates.json) sent via map.annotate.
* [Gap review](pass1/check.py) used with argument all. Checked routine-adjacent pointers, indirect consumers, repeated patterns and apparent CPU runs. Long false positives are interleaved words at $0408D, $0C2F9 and $1607E or repetitive masks and low-value rows. Packed graphics-like streams and mixed layout ranges are generic data where individual subformats lack proof. The text directory's 230 starts all meet the next zero terminator. Page 4's 20 grid pointer intervals fit 4 times low seven count bits plus 11 exactly, ending before $13D78. No new hardware or decoder compatibility claims.
* [Gameplay](gameplay.md) and [replay](scenarios.json) include all releases, snapshots, budgets, edits, controller routes and captures. The initial timeout advanced 2288169 cycles. Reset for the main route kept prefix coverage. Aggregates across branches are a union, unsuitable as a chronological trace. Capacity zero deliberately discarded detail, [summary](pass1/all-summary.json) shows 7998584 dropped and zero aggregate losses. Natural controls reached navigation, tactical, course, transporter prerequisite and mission update. VASH editor edit at $80 and state changes at $07BA, $34 and $28 reached Captain assignment, engineering and both terminal summaries. [Result](pass1/result.png) and [failure](pass1/failure.png) are artificial. Across all traced windows 8347 instruction keys collapse to 5253 physical opcode starts, 4861 natural and 392 additional artificial. The corresponding 10270 natural and 825 additional artificial code bytes exclude static-only conclusions. Repeating play did not offer a direct way into the four isolated residuals. Separate ending unconfirmed.

### Questions for commentary and redirect

All four residuals are individual $60 bytes. No direct caller or executed fetch in the reviewed physical windows. Distinguish a one-byte return stub from an inline terminator or alignment byte. For comparison $00F28 was fetched, $1CF07 is selected by the decompressor table and $1D053 has a direct JSR. Check for local macros, encoded continuations or a repeated structural contract before extending that inference.

* $0195B ($994B page 0) follows exactly four option lists of lengths 17, 25, 17 and 25 and precedes $994C, the first display callback. Test for a null-choice callback or list epilogue outside those counts.
* $13D78 ($BD68 page 4) follows the last grid's FF 00 and precedes called $BD69. Test higher-level grid container termination independently from per-record bounds.
* $1C38C ($C37C fixed) lies between JMP ($36) and the second page-switch wrapper. Test a default callback contract against initialization of $36/$37 or $39/$3A. Raw address hits in packed data alone are insufficient.
* $1D278 ($D268 fixed) follows an RTS ending RAM code emission and precedes $D269 NMI work. Test for a separate return landing or upload fragment. No textual or structural assumption that the four bytes share an origin.

### Round 1 · commentary in progress

Input pass-001, map d6d1e490130f695677785e4fcfce6c5420972eac2ce8b84e6cb644b0d89dc456. Coordinator confirmed disjoint classified counts and four residuals.

### Round 1 · commentary accepted for redirect

[Commentary handoff](../commentary/progress.md) covers 896 intervals. [Rebuild](../commentary/verification-round-1.json) byte-identical, maintained source hashes checked. Coordinator inspected reading-after.asm at ProjectGates, CheckPassword and ExpandPatterns through ParsePackedHeader. Signed scaling, rank and special-mode branching, token classes, prefix skips and plane boundaries are explained in place. No address suffixes found in sampled checks. No lead IDs consumed or emitted. See [corrections and questions](../commentary/uncertainties.md) on the pause packet and grid lookahead. Final audit pending.

### Round 1 · redirect in progress

Same pass-001 and four residuals. Review the corrected premises and independent alternatives.

### Round 1 redirect • pass-001 • incomplete

Unchanged d6d1e490130f695677785e4fcfce6c5420972eac2ce8b84e6cb644b0d89dc456. [Exact residuals](redirect/r1-boundaries/bounds.txt), [rejection review](redirect/r1-boundaries/review.md), [leads](leads.json). Added R1-crew, R1-grid, R1-blank and R1-pause as blocked. Zero proposed or accepted. $0195B excluded by counted choices, $13D78 read incidentally with following code, $1C38C lacks a vector slot, $1D278 follows a video packet writer. No discriminator between spare bytes and empty returns. [Artificial progression](scenarios.json) includes orbit, transfers, Borg destruction, victory and another assignment. No remaining supported test after review. Coordinator assessment pending. [Report](toolkit-issues.md) — no toolkit issues found.

### Coordinator rejection review · pass-001

I accept the [redirect review](redirect/r1-boundaries/review.md) after checking [the comparison](redirect/r1-boundaries/bounds.txt), its [method](redirect/r1-boundaries/bounds.py), the [last-grid trace](redirect/r1-boundaries/sentinel) and the relevant maintained [assembly](../commentary/source/game.asm). This supersedes the earlier RAM-code premise. The four lead records are retained for possible new evidence. None is ready.

* R1-crew · $0195B. SelectCrewOption consumes the counted eight-byte choices. A zero vector exits through ChoiceDisplayWait already. Even a whole-image search for $994B or its stacked predecessor finds no word. Callback adjacency alone leaves an equally plausible separator.
* R1-grid · $13D78. The installed base is genuine. DispatchObject needs a nonzero selector and would read a word extending into ResetViewMotion. The artificial reads $BD68/$BD69 in slots [8,9,14,15] match the third projection's coordinate lookahead, with scale zero. Nineteen other pairs overlap the next grid. This is evidence of a read but cannot distinguish spare storage from an empty return.
* R1-blank · $1C38C. JumpToVBlank is an indirect tail transfer with a continuation in the caller. Its idle counterpart has no trailing stub. ScreenHandlers supplies the vectors directly. Packed-region literal matches have no corresponding vector path.
* R1-pause · $1D278. PauseBackground emits immediate tiles, publishes QueueTail and returns before this byte. SingleVideoAccess starts after it. Neither the video packet nor the next routine uses this extra byte as an entry or field.

Independent support for other single RTS entries includes designated dispatch slots, control edges or fetches. These four have no comparable contract. Their common opcode at different boundaries does not establish a repeated data layout either. A new caller is not required, but neither structural interpretation resolves the competing one. No further discriminating method identified. Artificial victory and subsequent reassignment address the remaining practical progression question. No new round warranted.

### Terminal handoff · round 1 · pass-001 · ROM incomplete

ROM classification: 100.00% (131084 / 131088 bytes classified; 4 bytes unknown).

The display rounds up. Retain physical $0195B, $13D78, $1C38C and $1D278 as unknown. No ready [leads](leads.json) after the reviewed redirect. The coordinator workflow ends here. Reopen only with a new discriminator or changed evidence.

The configured release binary validated [state](state.json) and [portable map](../maps/current.json). Both match the [checkpoint](../maps/pass-001.json) and frozen commentary inputs. [Checkpoint rebuild](pass-001-verification.json), [final verification](../commentary/verification.json) and [audit](../commentary/audit.json) are byte-identical to the unchanged input. [Editorial review](../commentary/editorial-audit.md) covers 896 regions and 1,693 unit records, with [current reading copy](../commentary/reading-after.asm) and [maintained source](../commentary/source/game.asm). No toolkit issues found. See [report](toolkit-issues.md). Archive selection in [archive-options.json](../archive-options.json) preserves the additional handoffs, metrics, plan and review. Only the editing notes README is scratch. Nothing archived or published.

## Round 2 disassembly · pass-002 · user-authorized exception

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

The map covers the full image under the explicit user batch authorization. Structural evidence still supports 131084 bytes (32856 code and 98228 data). The other four count only under the exception. Before editing, the saved state and current export matched pass-001 exactly. The disjoint physical complement including the header matched `[[6491,1],[81272,1],[115596,1],[119416,1]]` in decimal offset/length pairs.

| Physical offset | Length | CPU alias | Effective PRG slots | Prior blocked lead and ambiguity |
|---|---:|---|---|---|
| $0195B | 1 | $994B | 0,1,14,15 | R1-crew lies outside the counted choices |
| $13D78 | 1 | $BD68 | 8,9,14,15 | R1-grid has incidental coordinate lookahead across the next routine |
| $1C38C | 1 | $C37C | `*,*,14,15` | R1-blank has no established callback slot |
| $1D278 | 1 | $D268 | `*,*,14,15` | R1-pause follows the video packet writer's return |

Switch slots marked with a star are immaterial for fixed addresses. Each $60 could be a spare byte or an empty return. The [review](redirect/r1-boundaries/review.md) and [blocked leads](leads.json) stand. No new experiments, gameplay or reachability claims. Only these four bytes received generic Data of unknown meaning via map.annotate (Manual, confidence 0, IDs 893–896). All 892 prior annotations remain unchanged, yielding 896 total and 52 named.

| Physical section | Code | Data incl. text and padding | Unknown | Observed code bytes |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 0 | 0 |
| 0 | 3600 | 4592 | 0 | 1090 |
| 1 | 2854 | 5338 | 0 | 0 |
| 2 | 0 | 8192 | 0 | 0 |
| 3 | 3362 | 4830 | 0 | 677 |
| 4 | 0 | 8192 | 0 | 0 |
| 5 | 4 | 8188 | 0 | 0 |
| 6 | 485 | 7707 | 0 | 216 |
| 7 | 1490 | 6702 | 0 | 725 |
| 8 | 0 | 8192 | 0 | 0 |
| 9 | 2471 | 5721 | 0 | 0 |
| 10 | 3208 | 4984 | 0 | 1512 |
| 11 | 1602 | 6590 | 0 | 530 |
| 12 | 0 | 8192 | 0 | 0 |
| 13 | 1470 | 6722 | 0 | 327 |
| 14 | 7700 | 492 | 0 | 4146 |
| 15 | 4610 | 3582 | 0 | 1872 |
| All | 32856 | 98232 | 0 | 11095 |

Data includes one manual byte each in banks 0 and 9 and two in bank 14. Observed code counts reflect prior annotations only. The [state](state.json) passed map.validate before and after annotation. map.save and map.export produced matching state and [current export](../maps/current.json). The validated [pass-002 map](../maps/pass-002.json) has SHA-256 `5e7815d3d0a1b67709b9b8a43099b9996e55e6cc97770bb929969008e493b4bd`. [Generated source](../generated/pass-002/game.asm) [rebuilt byte-identically](pass-002-verification.json) against the unchanged ROM. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

Handoff for commentary and audit — use pass-002, preserve the four Manual qualifications and retain pass-001 history. Editorial verification for this checkpoint remains pending.

## Round 2 commentary · pass-002

[Prior commentary](round-1/commentary/) preserved intact. [Current handoff](../commentary/progress.md) covers all 896 regions and 1,697 reviewed unit records, including four generic Data [exceptions](../commentary/uncertainties.md) of unresolved meaning. No deferred source ranges. [Fresh verification](../commentary/verification.json) matched all 131,088 bytes and the [reading copy](../commentary/reading-after.asm) was refreshed. Coordinator editorial review and strict audit pending.

## Round 2 redirect closure

Checked [pass-002](pass-002-verification.json) against internal state and current export. All 896 regions tile physical [$00000, $20010) exactly. Unknown complement is empty across the header and all 16 PRG banks. The 892 pass-001 records are unchanged. Only IDs 893–896 close the previous gaps by user authorization as Manual Data of unknown meaning at confidence zero. Code versus data remains unproven for each.

The [round 1 review](redirect/r1-boundaries/review.md) and [boundary checks](redirect/r1-boundaries/bounds.txt) still apply. R1-crew falls outside the counted lists. R1-grid lookahead crosses into known code. R1-blank lacks a demonstrated dispatch slot. R1-pause sits between a return and the next separate entry. None distinguishes a spare byte from an empty return. All four [lead records](leads.json) remain blocked pending independent evidence of use or layout.

No new experiments or reachability claims. Zero leads added, updated or ready. Zero bytes proposed or accepted in redirect. Proceed to coordinator editorial review and strict audit with the four [exceptions](../commentary/uncertainties.md) intact.

## Round 2 terminal handoff · pass-002 · accepted under the batch exception

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Structural evidence covers 131084 bytes. Only the four physical pairs `[[6491,1],[81272,1],[115596,1],[119416,1]]` count by explicit user exception. Generic Data with Manual provenance leaves their meaning and possible empty-return role unresolved. See the [conclusions](investigation.md) and [lead history](leads.json). No ready leads or pending source ranges. No change to execution evidence.

The [portable map](../maps/current.json), [state](state.json), [checkpoint](../maps/pass-002.json) and frozen commentary inputs match. Both map validations passed. The [checkpoint](pass-002-verification.json) and [maintained assembly](../commentary/source/game.asm) rebuilt byte-identically. The [editorial review](../commentary/editorial-audit.md) and [strict audit](../commentary/audit.json) cover 896 regions and 1,697 unit records. [Verification](../commentary/verification.json) matches the current source hashes. [Reading copy](../commentary/reading-after.asm) refreshed.

[Archive options](../archive-options.json) retain the exception and [verified NES profile](gameplay.md). Seven extra documents selected. Only prior generated instructions and scratch notes are omitted. No archive, cleanup or publication performed. [Toolkit report](toolkit-issues.md) — no toolkit issues found.
