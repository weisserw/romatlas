# Round 01 redirect: combined batch ready for disassembly

The same redirect attempt `r01-sound-policy-20261212` is now phase-complete with a combined ready batch, not terminal ROM exhaustion. Continue to independent disassembly review, then full current-source commentary and redirect. Do not treat proposals as accepted or skip either later gate. No ROM, map, internal state, restored source, toolkit, archive or publication changes were made.

Input checkpoint remains `r01-disassembly-final`: **197,160 / 262,160 classified (75.21%), 65,000 unknown**. Map SHA-256 is `3c3d0eccb26ca034e329be7170c4759c11d9b18ff5b75718dadc0f67c750c49f`; input ROM SHA-256 remains `9d5a7003705438e7b006f99910e64044230b971f5066d449a414f1b672bb384e`. Full current-source commentary gate is `analysis/handoff-r01-commentary.md`.

`analysis/leads.json` preserves all history and ready R01-R3 through R01-R19: **64,995 proposed bytes**, none accepted, no overlaps. Exact physical ranges, contexts, concrete recipes and evidence are in each lead. `analysis/redirect/r01-sound-policy-20261212/unknown-ledger.json` retains the exact accepted-map complement and proposal intersections. Independent disassembly should validate the complete batch together, challenge localized issues without discarding unrelated evidence, and preserve Static versus Observed distinctions.

## Combined findings and reusable evidence

All artifacts below are under `analysis/redirect/r01-sound-policy-20261212/`.

- R3–R10: coherent sound dispatch handlers, object state/contact graphs, fixed helpers and consumer-anchored/patterned sound/object data; modulation aperture and independent APU pulse routine. `sound-handler-graph.json`, `object-handler-graph.json`, `fixed-helpers.json`, `sound-payload-review.json`, `sound-object-small-data.json`, `object-data-review.json` and their saved readable lists provide exact evidence. Sound payload excludes independent code and isolated `$8BFF`; no blanket bank classification premise.
- R11–R12: sprite graph and independent list mover, consumer-related frame/animation and packed payload. `sprite-handler-graph.json`, `sprite-normal-list-contract.json`, `sprite-payload-review.json` preserve bounded static contracts and full data bytes.
- R13–R17: high-score ending gate, complete race/menu direct graphs, independent PPU routines, mapper-preserving sprite effects and patterned race/menu data. `race-handler-graph.json`, `race-fixed-continuations.json`, `race-data-review.json`, `menu-handler-graph.json`, `menu-independent-contracts.json`, `menu-data-review.json` and `menu-f4be.json`. Completed graphs have empty pending queues; prior race guard result is historical, and was resumed rather than replayed. R16 excludes R13 overlap.
- R18: **388 Code bytes** from final DMC stop routine, independent four-racer object adjustment, saved fixed graph continuations, banked surface query and multiply. `final-frontier-code-contracts.json` contains exact decode, physical/context boundaries and stack/MMIO/bank contracts. `final-frontier-decodes.json` is the bounded targeted primary decoder record. `fixed-service-graph.json` (1,420 instructions, empty pending queue, 23 explicit lower-bank barriers) was reused, not regenerated. Temporary mapper selections/restoration are explicit; fixed location does not imply a universal lower-bank context.
- R19: **11,908 Data bytes**, including the **11,776-byte** course prefix `$14010..$16E10`, plus exact small object tables, display offsets, finite sprite/racer policy tables, and packed/copyright footer before vectors. `course-prefix-review.json` retains all 46 complete pages; `final-frontier-data-review.json` preserves full bytes/hashes and practical role inspection. Generic Data claims do not invent full course schemas or original generators.

Mechanical detail for review: `$BA73` skips racer on **carry clear** from `$FC9B`; carry set takes the adjustment path. This is recorded mechanically, without asserting successful proximity contact or natural invocation. The neighboring `$BAC8/$BACA` data proposal does not assert complete global selector bounds. Multiply `$FAE5` returns low-byte initial A × initial Y in A; `$40/$41` become zero, Y becomes FF. `$F666` returns its map byte in `$40`, not necessarily A after mapper restoration.

## Residuals and assessment of remaining avenues

Only **five unproposed bytes** remain, exact list in `unproposed-residual-ranges.json`:

| Physical | CPU/context | Remaining uncertainty |
| --- | --- | --- |
| `$00C0F` | `$8BFF`, pair 0/1 | `$98`: modulation aperture ends before it; descriptor begins next byte. Scalar/padding versus TYA remains ambiguous. |
| `$17A1D` | `$BA0D`, pair 10/11 | RTS after non-fallthrough JMP and before independently patterned eleven-byte data. |
| `$17BF1` | `$BBE1`, pair 10/11 | Middle of three RTS bytes; adjacent supported returns do not independently establish this entry. |
| `$1B0C7` | `$B0B7`, pair 12/13 | RTS after a non-fallthrough text loop and before next supported routine. |
| `$1BB2F` | `$BB1F`, pair 12/13 | Extra RTS after independently supported nametable-clear return and before next routine. |

`residual-primary-evidence.json` and `residual-rejection-review.md` provide localized primary evidence, independent constraints, competing interpretations and actual insufficiency reasons. Generic unknown meanings are not the barrier; code-versus-data is materially ambiguous in these singleton cases. No identified concrete pointer/selector/format route discriminates their roles. Arbitrary PC execution or absorbing bytes to close gaps would add assumptions. A later accepted/failed proposal or new entry contract may reopen them. This is a ready-batch handoff, not an incomplete-terminal claim based on these five bytes; coordinator can inspect the saved reasoning now and again if relevant after disassembly.

Connected sound/object/sprite/race/menu investigations followed credible continuations and independent routines/data opportunities rather than stopping at a first ready lead. The final fixed graph/prefix frontier was closed with exact contracts. Other previously identified independent gameplay and ending avenues were also investigated: the artificial noncheat/high-score route progressed beyond Pluto through ending dialogue into **Planet X**, with representative acceleration/fire/turn controls and **550 actual fetch contexts**. `planetx-probe-log.json`, `planetx-observed-contexts.json`, `planetx-action.png/json`, ending logs and `analysis/scenarios.json` preserve exact patches, routes and results. This does not establish natural reachability, Planet X completion, final credits or whole-game completion. A further win/credits search currently lacks a new concrete structural question or supported distinct shortcut; do not replay broad gameplay unchanged merely to demand execution of static code proposals.

No live server, RPC, shell job or pending write remains. Scratch/storage reviewed; 24 GiB free and no deletion performed. No further phase started. The next useful action is independent review/classification of the combined batch, using the saved evidence rather than repeating completed graph or gameplay runs.
