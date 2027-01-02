# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 | pass-001

No incoming leads, rejected historical attempts or outgoing classification leads. [Analysis overview](progress.md), [scripted milestones](scenarios.json), [verification](pass-001-verification.json), [map](../maps/pass-001.json).

Physical offsets include 16-byte header. In these notes page means 16 KiB MMC1 PRG page b with effective slot indices [2b,2b+1,14,15]. Execution in the last page is fixed at $C000. $C736 resets serial control and $C745 writes the control from $7A (1E). $C720/$C72C save/select and restore the low page via $76/$77 and $C781. NMI switches for audio and restores. Static fixed code has null low slots when only the high pair is needed. Observed views retain the full slot tuple. No RAM uploads assumed.

Validated $C600/$C7A9/$C85B by reset setup, NMI register saves plus DMA and IRQ RTI. [Discovery](r1/discover.py) yielded 24 static candidates with no diagnostics or exhausted budget [here](r1/vectors.json). It stopped conservatively at calls. [Control flow](r1/cfg.py) joins accepted physical fetches with bounded static descent, deduplicating by physical instruction in these unique execution windows. Direct branches, jumps and calls use compatible pages. Low-window calls from fixed code have independently fetched targets and immediate bank selections at call sites. The tool pointer probe on $E0A0 is corroborated by $D048 decoding command * 2, PHA high and low of $CFDF, indirect JMP and handlers calling $D155 to advance script state. The object dispatch at page 3 $8120 uses $58 slots, $A2A3 words and stacked $816B. Nearly monotone handler addresses bounded by the complete doubled-byte index space match repeated slot reads/writes, coordinate changes and RTS stubs. Mission stream and spawner dispatch use $E9E5 and $ECD5 similarly. Self-address values at $ECD5 are only data. No claim that every table index is reachable. Discarded an early traversal treating the self-address as an entry, which ran into an illegal opcode and conflicted with the directory itself. Final traversal has no overlaps or illegal stops.

[Annotation script](r1/map1.py) records the additional sibling routines with exact entry contracts and data rationales. [Gap audit](r1/check.py) screens large intervals for missed store/call paths. Strong apparent runs correspond to offset arrays, repeated tile masks and F1 music references. Inspected neighboring boundaries, references, constant columns and sample rows through tails. $1CAB8 is a 55 pair between delay return and controller entry with no supporting read or complete code unit. Tail bit patterns are generic data with no claimed generator, unused status or fill purpose. Header and CHR extents follow inspection.

Seven one-byte RTS endings are inferred Static, separately from execution. File offsets CB08, D1B9, D92E in page 3 follow tail jumps to $828D (clear slot, twice) or $95F6 (update helper). Next byte in each case starts an independently called or table-defined routine at $8AF9, $91AA, $991F. In the fixed page, 1DA17 and 1DD24 follow matched indirect-argument wrappers tailing into $D998 and $DCDE. 1DDB0 and 1DDCD follow paired OR/AND script handlers discarding two stack bytes then jumping to $D048. Next entries $DA08, $DD15, $DDA1 and $DDBE all have distinct command pointers. Across these same banks 17 other JMP/RTS pairs have independently supported RTS entries, including identical jumps to $828D and $D048. All seven unresolved one-byte inter-routine seams in the pre-inference traversal share this exact terminal idiom. Both banks have larger distinct inline data and no pattern of alignment to a common modulus here. An arbitrary filler explanation would require a repeated preference for precisely the local return opcode after terminal jumps, including matched wrappers at unrelated alignments, without an indexed data role. Taken together this supports trailing return instructions. No fallthrough, live entry or historical assembler convention claimed. Prioritize independent review if a competing use appears.

Trace protocol in [play.py](r1/play.py) and [sample.py](r1/sample.py) uses emulator.step frame budgets, explicit replacement of port 1 buttons and snapshot branches. Named snapshots are session-local. Rebuild them via scenarios. Boot used a second server from reset, with identical frame 180, 283, 526, 619 and 750 controls and matching state samples. Each r1 sample JSON stores summary then deduplicated contextual starts [file offset, CPU PC, effective slots]. Capacity zero, kind Instruction, detail buffer drops expected by design, no aggregate drops, no budget stops. Trace cleared before sampled branches, input reasserted. Frame windows are (start,end] in elapsed frames. boot 0–180, title 180–211, mission 682–707, play 850–856, skip 863–872, continue 291–300, password 362–373 are controller-only. Artificial samples are stage27/32/34/38 780–787, finalplay 775–781, boss 775–780, duel 790–799, ending 961–968 and staff 4323–4329. $83 changes before transition at clean pre. $CFB2 uses it to reload $A7/8. $E854 consumes pending bit 6 of $87 and reads waves via $88/89. $D359 tests bit 7 to enter $D366 flyoff. The late point is itself an edited branch, replayable from pre. All observed decisions use actual starts, irrespective of edits. File names are found under r1. Counts use union in cfg order and are separately partitioned by natural evidence in report.py.

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

| Physical bank | Code | Data including text/images | Classified | Unknown | Observed code bytes |
|---|---:|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 | 0 |
| PRG 0 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 1 | 1403 | 6789 | 8192 | 0 | 801 |
| PRG 2 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 3 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 4 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 5 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 6 | 7500 | 692 | 8192 | 0 | 1283 |
| PRG 7 | 675 | 7517 | 8192 | 0 | 0 |
| PRG 8 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 9 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 10 | 1918 | 6274 | 8192 | 0 | 1616 |
| PRG 11 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 12 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 13 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 14 | 6471 | 1721 | 8192 | 0 | 2806 |
| PRG 15 | 3854 | 4338 | 8192 | 0 | 2383 |
| CHR 0 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 1 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 2 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 3 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 4 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 5 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 6 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 7 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 8 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 9 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 10 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 11 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 12 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 13 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 14 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 15 | 0 | 8192 | 8192 | 0 | 0 |
| Total | 21821 | 240339 | 262160 | 0 | 8889 |

All 604 regions have structural evidence. 60 initial labels. 4348 unique instruction starts spanning 8889 bytes across trace windows, including 3250 starts spanning 6580 bytes with controller-only evidence. Remaining code is Static. No full execution claim.

## Round 1 redirect | r1-check

[Review](redirect/r1-check/review.md), [exact complement and boundary checks](redirect/r1-check/check.txt), [route](redirect/r1-check/run.txt). Seven Static RTS suffixes supported, generic data retained. The scene token walk closes at 1A9C2 and no selected regular dialogue contains plus. Status simulation yields a conditional success path through all eleven markers. Tested controller skip, Continue timing, edited late selection and Game Over. No proposed or accepted classification changes.
