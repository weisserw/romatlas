# Round01 redirect continuation checkpoint 2

This is an interruption handoff for the same active redirect attempt, `r01-sound-policy-20261212`. It is not a completed redirect pass, a terminal exhaustion finding, or authorization to begin disassembly. Promising, bounded work remains. No classification, source, ROM, toolkit, archive, or publication changes were made.

## State and supported proposals

The input checkpoint remains `r01-disassembly-final`, with 197,160 of 262,160 bytes classified and 65,000 unknown. The map SHA-256 remains `3c3d0eccb26ca034e329be7170c4759c11d9b18ff5b75718dadc0f67c750c49f`. The current-source commentary gate was already complete before this investigation.

Ready leads R01-R3 through R01-R17 propose **52,699 bytes**, none accepted. `analysis/leads.json` preserves the exact ranges, contexts, evidence, recipes, and history. `analysis/redirect/r01-sound-policy-20261212/unknown-ledger.json` retains the exact 65,000-byte complement and nonoverlapping proposal intersections. `unproposed-residual-ranges.json` contains the remaining **12,301 unproposed bytes in 19 intervals**. Do not count proposed bytes as classified.

Completed findings are recorded in `research-notes.md`, with primary artifacts in the same attempt directory. Existing sound/object work was reused, not replayed. New proposals since the previous handoff include modulation tables and the independent APU routine, sound payload data, sprite code/data, the score-comparison continuation, race code/data and fixed sprite effects, and menu code/data. R01-R16 specifically excludes the already proposed R01-R13 24-byte score gate. Bare return opcodes were not swept into code.

## Latest completed operations, not yet packaged

The **fixed service graph has completed**: `fixed-service-graph.json` contains 1,420 instructions, an empty pending queue, and 23 lower-bank barriers. `fixed-service-list.txt` is the readable listing; `fixed_graph.py` is the exact recipe. It starts from accepted and already-ready fixed code, follows direct fixed targets, and records lower targets rather than inventing their bank contexts.

Compared with accepted regions and existing ready proposals, this graph exposes **230 additional unknown instruction bytes**. These are not yet added to a lead:

- CPU `$F4D8..$F4DC`: restore the saved pair after the accepted race-entry wrapper.
- `$F4FA..$F50E`: save the pair, select 8/9, call `$9553`, preserve the result in `$14`, restore the pair, and return that result.
- `$F83E..$F8F6`: the display-command service called by accepted NMI code at `$FF26`. It uploads tile rows and optional attribute bytes, handles nametable boundaries, clears command flags, and processes up to two pending command records. The next two bytes `$F8F6/$F8F7` are a data lookup and must be split from code.
- `$FC2E..$FC3A`: the missing racer-sprite allocation branch between already represented continuations.
- `$FF08..$FF12`: clear pending column flags and rejoin `$FF29`.

The full decoder evidence is saved, but mapper/stack contracts and exact intervals still need to be packaged and independently reviewed. The graph alone is not a claim that every lower-bank barrier uses the same context.

The **course prefix page inspection has completed**: `course-prefix-review.json` preserves all 46 complete pages, 11,776 bytes, physical `$14010..$16E10`, CPU `$8000..$AE00` in pair 10/11. Every page shows strong non-code patterns: palette-like records, repeated low-domain metatile/attribute cells, uniform runs, and bounded coordinate/property lists. It ends immediately before the represented `$AE00` routine. There were no direct memory references into this prefix in the saved object-handler graph, and no supported code target enters it. Specific full course schemas remain unresolved. A generic Data proposal is promising after the fresh worker verifies these primary patterns and the boundary/context argument; it has **not yet been added to a lead**.

No RPC or shell job is currently running. The last graph session handle was `75090`; it returned completion and an empty pending queue. All earlier ending, sprite, race, and menu jobs also completed. A process check at this checkpoint found no `python3` or `romatlas` process. There are no pending writes.

## Progression result

The noncheat/high-score artificial route was exercised from the clean Pluto action snapshot. Score bytes `$075F/$0763/$0767=05/57/30` and `$07DC=0` were set **before** race completion. The supported `$0603=0D` finish route was reused. After encountering the shop, a justified `$04C8=FF` initial-shop branch bypassed purchasing at the next panel rebuild; `$89=5` completed the supported text wait. Exact patches, input sequences, partial advances, and two execution-timeout errors are retained in the ending logs. A timeout was not treated as rollback or terminal failure.

The observed dialogue said: “YOU HAVE PROVEN”, “TO BE THE GREATEST RACER”, “OF YOUR SPECIES”, “WE WILL TAKE YOU BEYOND”, and “TO PLANET X”. It then transitioned to a distinct checkerboard race. `planetx-probe-log.json` confirms planet `$4E=10`, race `$51=0`, and race mode `$93` advancing from 1 to 3. Representative acceleration/fire/turn inputs were exercised, followed by three traced frames. `planetx-observed-contexts.json` retains 550 actual contextual roots; `planetx-action.png/json` preserves the result. `analysis/scenarios.json` has appended clean-ending and Planet X visits. No natural reachability, Planet X win, final credits, or full game completion claim is made.

## Exact unresolved frontier

Resume redirect directly. The following intervals remain unproposed; do not start a new baseline, round, disassembly, or unchanged graph replay.

| Physical offset | Length | Current disposition / next method |
| --- | ---: | --- |
| `$0011E` | 35 | CPU `$810E..$8131`, pair 0/1. Coherent independent DMC-stop service: disables `$4010`, uses saved DMC owner `$014E`, saves/clears/restores `$0168`, changes the selected stream flag, and calls `$81DD`. Review its supported channel/stack/MMIO contract; no live caller is required. |
| `$00C0F` | 1 | CPU `$8BFF`, byte `$98`, between modulation pages and descriptors. Still materially ambiguous. Do not absorb it merely to close the gap. |
| `$14010` | 11,776 | Prefix review completed as described above; verify and package generic Data if supported. |
| `$17A1D` | 12 | CPU `$BA0D..$BA19`, pair 10/11. First byte is an unreferenced RTS; following 11 bytes have a clear scalar pattern `FF 00 01 07 00 01 02 03 04 05 06`. Split these claims and inspect consumers. |
| `$17A83` | 84 | CPU `$BA73..$BAC7`. Coherent object/proximity steering code: load object coordinates through `$56/$54`, use `$FC9B`, scan four racers, adjust heading/speed using `$BAC8/$BACA`, and fall through to represented `$BAC7` RTS. Needs exact decode and an independently supported object-array/scratch/bank contract. |
| `$17AD8` | 12 | CPU `$BAC8..$BAD4`, patterned scalar values `00 80 0E 0E 0A 0A 08 08 06 06 04 04`. Inspect consumers and package exact data bounds. |
| `$17BF1` | 1 | CPU `$BBE1`, bare RTS. Localized ambiguity; opcode alone is insufficient. |
| `$1B0C7` | 1 | CPU `$B0B7`, bare RTS. Same safeguard. |
| `$1BB2F` | 1 | CPU `$BB1F`, bare RTS after a supported nametable-clear routine. Same safeguard. |
| `$1F4E8` | 4 | Fixed graph now supports the restore-pair continuation at `$F4D8`. Package after contract review. |
| `$1F50A` | 20 | Fixed graph now supports `$F4FA` result wrapper. Explicitly select pair 8/9 for `$9553`. |
| `$1F676` | 18 | CPU `$F666`: selects pair 2/3, reads `($6A),Y` with Y from `$40`, stores result in `$40`, restores the pair. Object graph calls this entry, so review that concrete wrapper contract. Not reached by the fixed-only graph. |
| `$1F84E` | 186 | Fixed graph supports `$F83E..$F8F6` code (184 bytes); split the final two-byte lookup at `$F8F6/$F8F7`. Inspect direct lookup consumer and exact endpoints. |
| `$1FAF5` | 21 | CPU `$FAE5`: eight-bit shift/add multiplication, called by sprite animation code at `$83EB`. It stores initial A/Y in `$40/$41`, accumulates the low-byte product in A, and uses Y as the eight-iteration counter. Derive and record the exact contract/clobbers. Not reached by the fixed-only graph. |
| `$1FC3E` | 12 | Fixed graph supports allocation continuation `$FC2E..$FC3A`. |
| `$1FC9B` | 16 | CPU `$FC8B`, low-domain attribute/property table consumed by the accepted sprite allocator. Inspect index transformation and complete bytes. |
| `$1FD1A` | 32 | CPU `$FD0A`, racer-type policy table with repeated zero/one/FF patterns; existing sprite code is a concrete consumer. |
| `$1FF18` | 10 | Fixed graph supports `$FF08` column-pending flag clear and jump to `$FF29`. |
| `$1FFCF` | 59 | CPU `$FFBF..$FFFA`, packed-bit prefix followed by ASCII copyright/date/author bytes before the known vectors. Inspect local bounds and consumers; generic Data may be sufficient without naming the packed prefix. |

After these supported continuations, reassess any remaining credible opportunities. The tiny ambiguous intervals require a localized evidence-policy reasoning review if they survive. No terminal rejection review has been performed because useful methods and proposals remain. Do not force a terminal conclusion or treat this interruption as exhausted research.
