# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly • incomplete • pass-001b

ROM classification: 99.99% (65548 / 65552 bytes classified; 4 bytes unknown).

| Physical area | Code | Non-code including text and image | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 0 | 4666 | 3522 | 4 |
| PRG 1 | 5558 | 2634 | 0 |
| PRG 2 | 3160 | 5032 | 0 |
| PRG 3 | 918 | 7274 | 0 |
| CHR 0, 1, 2, 3 each | 0 | 8192 | 0 |
| Total | 14302 | 51246 | 4 |

[State](state.json) has 187 nonoverlapping Static regions with structural evidence throughout. Data 18462, Text 16, Image 32768. CNROM PRG slots [0,1,2,3] throughout, CPU = file + $7FF0 for PRG. [Baseline](baseline-verification.json) and [first checkpoint](pass-001-verification.json) rebuilt identically. The initial text split omitted $CF4C and FE at $CF4D from the ending stream. Corrected with map.remove and map.annotate. Validated state, [current map](../maps/current.json) and [pass-001b](../maps/pass-001b.json) SHA-256 73592f7b6708ed4c9743fecb17460ec0b507882fe6656406a2e8416a1b9297e5. [Final verification](pass-001b-verification.json) confirms byte-identical [assembly](../generated/pass-001b/game.asm), unchanged input SHA-256 cda334d473ae84fbda5df431e6618b46d9541da9fc572bd9035dccfb0df4e33d. Full source commentary and editorial review pending.

[Scenarios](scenarios.json) document 19 bounded runs, evidence, snapshots and per-route gains. Accepted fetch sites 2254 natural including demo (4607 instruction bytes), 2928 union including assisted (6106 bytes). Trace capacity zero, detail intentionally dropped, no aggregate losses. Initial full-trace 230-frame attempt timed out. Segmented trace tails retained instead. Original launch/flight commands used singular fields, yielding neutral input. Replay the effective route in scenarios with buttons arrays, as used for every later run. [Gameplay](gameplay.md) covers later stages and ending shortcuts. No incoming leads or prior rejections.

Four single-byte gaps in PRG 0 at physical $03F3, $044E, $08A7, $08C5 (CPU $83E3, $843E, $8897, $88B5), all $60. First pair follow existing returns, next follows screen pointers, last follows HUD dispatch words. No direct calls or observed fetches, and their preceding routines either return, consume table records or transfer indirectly. Standalone return stubs, redundant epilogues and data remain competing interpretations. Redirect can compare recurring placement relative to small helpers and nonreturning table dispatch with analogous anchored cases, or check for biased/computed entry contracts. A lone opcode alone cannot resolve the role. Continue with full-source commentary and redirect. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

### Evidence behind the accepted graph

[Vector sample](vectors.json) and [dispatch hypotheses](dispatch.json) show reset $8010, NMI $806A and IRQ $80BD. [Graph review](graph-review.json) stores 6681 accepted instruction starts and lengths out of 6766 static candidates, 9600-instruction budget unexhausted. [Reproduction](inspect1.py) and [flow rules](graph.py) use fixed PRG context and independently check roots. $83E4 doubles A, consumes the stacked JSR return and jumps via $98, so its seven callers end before inline words. Counts 7,4,7,5,16,42,7 are bounded by neighboring handlers or a separate pointer group at $C447. Each group leads to coherent mode, HUD, setup, gameplay, object or stage routines preserving the outer return. No claim that all selectors occur. Excluded false paths from linear table decoding and impossible fallthrough at $8891 (DEX terminated at zero), $8BF0 (BPL failed), $A0DE (A in 4–5), $A1A2 (A=8). $8893 is read by $882E, not a mapper store. Disconnected timer, coordinate transfer, bound test and command helpers have individual contracts in map evidence. No fetched start contradicted the graph.

[Map construction](map1.py) records the checked data references, boundaries, types and rationale. Indexed parameter groups interleave with object handlers. Screen RLE, sprite directories, terrain and event streams, sound loops and the FF tail were inspected for conflicting control flow, not inferred from lack of execution. PRG and CHR sums match the boot check. [Count script](report1.py) verifies uniqueness and compares the sampled fetch union to the accepted graph. The scripts are historical construction records, not idempotent edits to the current map.

Practical progression followed $9B62–$9B76 and $982C. Changing page parity into the volcano boss left $04 set with a stalled frame, superseded by page 14 and split disabled, giving a running boss with distorted HUD. Expiring stage 7 timer advanced $86 to loop setup. $BB0F, $CE94 and text progression led to the ending and replay. Further forcing of unsuccessful last-life presentation offers little structural gain for the four unrelated gaps.

## Redirect 1 • pass-001b

[Plan](redirect/001-returns/plan.md), [exact complement and primary checks](redirect/001-returns/audit.txt), [rejection review](redirect/001-returns/review.md). No supported proposal. Four single $60 bytes at file $03F3, $044E, $08A7, $08C5. Stacked return construction, full dispatch domains, DEX exit flags and literal RLE consumption independently narrow the alternatives. Neither standalone code nor separator data has a distinctive contract. Assisted continue and stage 5 segment tests added 424 already classified fetch sites. No remaining justified revised test identified.

## Round 2 • disassembly handoff • pass-001b → pass-002

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

Complete under the user's explicit exception to structural proof. The user authorized **only** decimal physical [offset, length] pairs `[[1011,1],[1102,1],[2215,1],[2245,1]]` as generic Data with Manual provenance and unknown meaning. Before editing, the internal state, current export and [pass-001b](../maps/pass-001b.json) matched byte for byte. An independent scan across all 65,552 physical bytes found exactly these four one-byte gaps, within the ten-byte limit.

In CNROM PRG 0 with effective PRG slots [0,1,2,3], file $03F3, $044E, $08A7 and $08C5 map to CPU $83E3, $843E, $8897 and $88B5 respectively. The first two follow helper returns, the others follow screen and HUD words. The [prior review](redirect/001-returns/review.md) and [checks](redirect/001-returns/audit.txt) leave return versus separator unresolved in all four cases. The four map.annotate additions (IDs 190–193) carry zero confidence in an independent structural interpretation. No execution, reachability, format or semantic claim follows. The original 187 Static regions covering 65,548 bytes are unchanged.

| Physical area | Code | Data, text and image | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 0 | 4666 | 3526 | 0 |
| PRG 1 | 5558 | 2634 | 0 |
| PRG 2 | 3160 | 5032 | 0 |
| PRG 3 | 918 | 7274 | 0 |
| CHR 0, 1, 2, 3 each | 0 | 8192 | 0 |
| Total | 14302 | 51250 | 0 |

All 191 regions cover the image once. Data 18,466, Text 16, Image 32,768. No [lead IDs](leads.json) consumed or produced and no new gameplay or redirect research. [Sampled execution](scenarios.json) remains 2,254 natural sites (4,607 instruction bytes) and 3,352 sites including assisted runs (7,038 bytes).

Validated [internal state](state.json) and [portable export](../maps/current.json). Both match [pass-002](../maps/pass-002.json), SHA-256 `73e1a94e73130ebab9977e3003d49e0682dafe39868ada70028627f0ed85774c`. [Verification](pass-002-verification.json) confirms the [fresh assembly](../generated/pass-002/game.asm) rebuilt byte-identically against the unchanged input, SHA-256 `cda334d473ae84fbda5df431e6618b46d9541da9fc572bd9035dccfb0df4e33d`. Current-source commentary and editorial acceptance pending for pass-002. [Toolkit report](toolkit-issues.md) — no toolkit issues found.
