# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Pass 1 — structural classification complete, editorial work pending

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

| PRG 8 KiB | Code | Data incl. graphics/text/padding | Classified | Unknown | Observed code bytes |
|---|---:|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 | 0 |
| 0 | 155 | 8037 | 8192 | 0 | 36 |
| 1 | 424 | 7768 | 8192 | 0 | 424 |
| 2 | 1260 | 6932 | 8192 | 0 | 996 |
| 3 | 298 | 7894 | 8192 | 0 | 40 |
| 4 | 1134 | 7058 | 8192 | 0 | 1121 |
| 5 | 532 | 7660 | 8192 | 0 | 483 |
| 6 | 63 | 8129 | 8192 | 0 | 63 |
| 7 | 0 | 8192 | 8192 | 0 | 0 |
| 8 | 2188 | 6004 | 8192 | 0 | 73 |
| 9 | 0 | 8192 | 8192 | 0 | 0 |
| 10 | 1990 | 6202 | 8192 | 0 | 239 |
| 11 | 0 | 8192 | 8192 | 0 | 0 |
| 12 | 2939 | 5253 | 8192 | 0 | 678 |
| 13 | 5455 | 2737 | 8192 | 0 | 1017 |
| 14 | 6851 | 1341 | 8192 | 0 | 4098 |
| 15 | 2412 | 5780 | 8192 | 0 | 1467 |
| Total | 25701 | 105387 | 131088 | 0 | 10735 |

All 588 non-overlapping regions have evidence, 86 labels. [Internal map](state.json), [export](../maps/current.json) and [checkpoint](../maps/pass-001.json) match. [Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) rebuilt byte-identically. Validation passed and [source diagnostics](../generated/pass-001/diagnostics.json) are empty. [Count method](r1/report.py) checks the physical union against the original file and the observed subset against trace contexts. Source [game.asm](../generated/pass-001/game.asm) awaits commentary and full editorial verification. No incoming leads. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Routes](scenarios.json) and [gameplay](gameplay.md) document natural title and first-room play, modified later rooms, encounter, exit, bonus, game over, high scores and ending. 12,012 structural instruction starts, of which 5,093 were fetched in sampled windows. Natural 3,055 starts / 6,386 bytes, additional artificial 2,038 starts / 4,349 bytes. Remaining 14,966 code bytes static only. No claim of complete execution. Contexts and scripts in r1, detailed reasoning in [investigation](investigation.md). Next, review every source region for commentary with special attention to dispatch conventions, mixed graphics transfers, actor handlers, frame callbacks and recurring data. Full workflow completion pending.

### Pass 1 basis and limitations

- Mapper 2. In this section page n means the 16 KiB unit at file 16+n×16384. Pages 0–6 map to $8000 via effective [2n,2n+1,14,15]. Page 7 always maps to $C000 and low slots are left unspecified for its structural views. Actual low banks retained in [scenario records](scenarios.json). No RAM code attributed to ROM. $C020..27 contain mapper-safe selector values. These stores occur in fixed code. Banked service calls generally restore page 6 in fixed code. No switched-page absolute mapper stores in accepted graph.
- [Vector check](r1/vectors.py) validated NMI FE03, reset C032, IRQ F791 and static discover_context, 37 candidates with no diagnostics or budget exhaustion. $CA24 pointer hypotheses independently matched the $CA07 type dispatch, four normal setup families plus type 4 at $8EE9 selected by $C43A. [CFG](r1/cfg.py) supplements that conservative traversal with accepted fetch contexts, explicit immediate bank changes and assembly-consistent service, return and dispatch contracts. [Decoder helper](r1/dump.py) reads the configured toolkit's opcode descriptors. All 12,012 starts have official instruction boundaries, no overlap, no indirect edges followed on pointer value alone. Fixed-page calls into page 6 with no local selector were checked against frame/room context and object contracts. $C028 JMP reset lies immediately between selector bytes and delay helper, exact reset destination and corresponding startup role, no entry claimed.
- Pages 0–5 begin with contiguous 3-byte service stubs to routines ending in returns or tail transfers. Indexed dispatchers have the doubled selectors, adjacent aligned words and common exits or call conventions. Page 1 $8313 sound commands via $8326 operate on stream cursor $C3 and channel state $0700+. Page 6 $807A effects via $80B4, $A3C5 actor updates via $A3D8 returning to $A3D2, $B637 spawn routines via $B648 operating on $0500+ via slot allocation at $9B56. Fixed $D154 uses $D28B with queue counters and completion at $D163. Null entries and base addresses overlapping prior code are excluded as entry evidence. Page 6 $810F consumes collision cell X/Y and submits $D16C work, $9B98/$9BE5/$9C47 initialize distinct allocated types, $9C8F calls $A32E to convert cell bits into object coordinates. These signatures support even unobserved entries.
- Fixed NMI sets stack and page 6 then dispatches title mode or jumps through $03/$04. X high and Y low installed by $F7F5 identify $E1B2 and subsequent screen handlers that reconfigure PPU and converge on wait or mode transitions. $CAD3 mirrors $CAC4 with alternate settings. $CEF1 tests the attribute mask computed by $CEFB, paired with OR and clear helpers. $DFC2 sets the same pointer consumed immediately at $DFC6. $E480 repeats the PPU shutdown and score return at $E448. $E637 sets the $06D5 flag tested by $E191 before shared secret feedback. $DA19 performs 16 rounds of division, $DA31 tries successively smaller root bits and $DA59 returns both square halves. All 256 split values tested exactly. These structural contracts do not establish natural callers.
- [Gap inspection](r1/insp.py) combined mapped operand references, local disassembly, control barriers and format checks. In particular the code island at page 6 $9C8F splits two short arrays. No unassigned code-like flow remained. [Annotation script](r1/classify.py) records exact bounds and tests. Page 2 and 3 nonempty tile source/count pairs concatenate to $9BF5 and $BD03 respectively. $CDED dimension products exactly partition rectangles, including $ECAF..F790. Page 0 $A401 transfers 250 tiles from $A764, crossing sprite data and the $AC00 routine, so those bytes retain their primary roles. The $AC15 transfer reads into the FF run and its full extent is included. Page 6 $8000..8039 has recurring tagged pairs and address-like trailer, generic noncode only. Same restraint for small unreferenced permutations at $A7F7 and fixed $DE6A, and four $D287 bytes bracketed by RTS and indexed words. Exact semantic interpretations of these, some graphics margins, sound stream subdivisions and hidden selectors remain open.
- Bounded exploratory 320-frame continuously traced startup timed out at 60 s. Switched to short traced windows with untraced travel, zero detail capacity (detail intentionally discarded, aggregate drops 0 in inspected summaries), no reliance on truncated steps. Use buttons arrays, not the legacy single-button protocol example. The initial $FF story run retained only its first 18 traced frames. Independent terminal.py and extra.py branches supersede the long wait. The short exit attempt is superseded by door.py with sufficient edge travel. No unresolved ID-based leads or unsupported unknown ranges. Preserve artificial provenance if reviewing the mapped paths. Stop this pass at the verified checkpoint.
