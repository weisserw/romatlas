# Round 1 redirect · pass-001 · incomplete

[Internal map](../../../maps/current.json) SHA-256 1a1fe98f61b626f27441b113d1b10de2a8541aa928807dda68cda9d3cbe796c4. [Original counts](../../investigation.md) unchanged. 393218 of 393232 classified, 14 unknown. Zero bytes proposed or newly accepted. [Plan](plan.md), [commentary handoff](../../../commentary/progress.md), [questions](../../../commentary/uncertainties.md), [assembly](../../../commentary/source/game.asm). No toolkit issues found.

## Complement and rejection review

Each row is one physical byte ($60), hex including header. Slots are [14,k,?,15] under MMC3 inversion, with k the listed switchable bank or unknown for fixed 14 and 15. Other slots need no specific selection. Neighbor columns give adjacent map IDs. Source lines refer to the pass-001 commented assembly.

|File|Bank|CPU|Left/right|Line|Claim|
|---|---:|---|---|---:|---|
|6895|3|A885|998/1009|2907|double return|
|A499|5|A489|1364/1354|6799|double return|
|CD1D|6|AD0D|268/693|10078|queue suffix|
|CF3C|6|AF2C|117/732|10429|dispatch|
|D65B|6|B64B|54/833|11067|dispatch|
|11674|8|B664|1066/1183|15254|double return|
|117CB|8|B7BB|1109/1276|15529|title tail|
|11847|8|B837|285/647|15613|lookup suffix|
|1187D|8|B86D|1110/1253|15667|title tail|
|1C0D9|14|80C9|391/1351|25290|double return|
|1E7FA|15|E7EA|1035/1228|31406|double return|
|1F6C2|15|F6B2|906/1179|34054|setup tail|
|1F6FC|15|F6EC|1179/1219|34091|setup tail|
|1F81F|15|F80F|396/726|34357|double return|

**Population test.** Run `PYTHONPATH=analysis python3 analysis/redirect/r1-boundaries/cohort.py` at workspace root. [Population](population.txt) precedes the two manual trims in [r1map](../../r1map.py). All 12 singletons share $60. Two dispatch lengths were manually chosen in [r1graph](../../r1graph.py), leaving ten ordinary exit gaps. Both parities occur, excluding universal even alignment. FF runs elsewhere support a different bank-fill convention. This is positive evidence for deliberate placement of return-shaped separators. It disfavors unrelated arbitrary data. It cannot distinguish retained return instructions from inert one-byte spacers using the return opcode. Exit adjacency itself follows from tracing through fallthroughs. A copied template would duplicate either role. The larger gap at 120AE ends with a real data $60, the third Y coordinate in 40 50 60 (lines 16202–16308, MenuCursor clamped to 0–2). Neither class can inherit all $60 suffixes.

**Controls.** [Control comparison](cohort.txt) finds 35 accepted RTS after absolute JMP, one after RTS, each with an independent reference bypassing the preceding exit. This is a selected graph population, so no inference of mandatory live use follows. [Pointer tests](check.txt) and [collision bytes](collisions.txt) include target minus one and nearby immediate splits. No credible independent entry emerged. The sole extra inline match at 134DA for B664 belongs to bank 9's local MenuStep dispatch (19597–19612, 19839), distinct from bank 8. These checks constrain ordinary references, leaving computed paths possible.

* Double returns. At 6895 and 1C0D9 branches converge one byte earlier. A499, 11674, 1E7FA and 1F81F already return after the store, register write or adjusted bank call. Control 12F80 is explicitly selected by 12F05. Apparent 80C9 words are CMP #$80, and 80C8 also occurs in repeated records. E7EA appears within descending values EC EB EA E7 EF ED and F80F within sprite tuples. The detached SelectProgramBank at 1E7FB has its own balanced PHA/PLA and mapper sequence. None supplies a second return contract.
* Title tails. Lines 15404–15469, 15484–15532 and 15622–15671 show three related four-state routines. Case two BNE skips over a tail jump to a real RTS at 11751, 117C1 and 11873. In both clones case three calls the fade and effect helpers, then JMP B766 enters shared flag handling ending in its own RTS. Each next helper is independently targeted at gap +1. The extra byte is ten bytes past the case-two RTS with no corresponding skip. This is the strongest redundant-epilogue pattern, but the identical pair copies the same break between case code and helper. Neither the four words nor the shared epilogue needs a further stack operation. An inert boundary byte fits equally well.
* Setup tails. 1F6BF JMP F350 and 1F6F9 JMP E1DB transfer into scoreboard setup and frame loop (33390, 30177). ModeInitializers selects the next routines at 1F6C3 and 1F6FD. Comparable jumps in [controls](cohort.txt) usually continue physically with a different routine directly. No fixed-width slot or local exit bypass explains these as stubs.
* Dispatch. Bank 6 receives the first call through 1004B with $99 gated out and a 00/10/20 initial selection (10354–10426, 12961–12980). The second uses 1FCCB after ResultSide chooses 00/10 (34173–34198, 35456). The nested paths increment low cases or reset state, including reentry at 03 (10651, 10769). Even allowing every high nibble, DispatchIndex pops the JSR return and reads an indexed word (31196). The next possible words are AD60 and 2060, neither an entry to AF2C or B64B. [Controls](cohort.txt) at F510 and 6F40 explicitly select their adjacent RTS as case zero. Here case zero begins one byte later. This excludes those specific table-extension and automatic-return interpretations. A detached return and a table separator remain indistinguishable.
* Queue suffix. Lines 9956 and 9672 set ACFD and AD05. The consumer at 33024 reads count, two address bytes and count payload bytes, testing FF before advancing. File CD0D and CD15 each have 04 23 CA, four copies of 55 or 00 and FF. The second stops at CD1C. The earlier 26 address words and glyph selection (9450, 9713–9729, 9980–10010) use much smaller indices. CD1D lies outside both records. A terminating FF does not make the following byte another record or establish a return.
* Lookup suffix. TitleBankPair uses masked 0–1 and base +2 with descending 6–0 (11665, 117D4). File 1183E–11846 covers 3C 3E and 7C through DC by $10. The next $60 breaks that progression, and 116EA selects the following routine at 11848. This rules out extending either known lookup. For both suffixes a single detached constant or spacer remains plausible alongside an RTS. Neither inherits the ten-exit population automatically.

These comparisons address structural role separately from execution. An independent path with a usable stacked return, a comparable template with a functional slot in the same position, or a bounded reader covering a residual could discriminate those alternatives. No such lead survived. Forcing a PC or sweeping selectors would assume the disputed interpretation.

## Progression and stopping point

[Scenarios 14–17, zero based](../../scenarios.json) and [script](play.py) preserve snapshot rebuild, edits, controls and traced windows. The artificial tournament route reached [portrait](3480.png), [final message](3891.png) and a black [fade](4108.png) with state reset. No separate staff roll or sampled reset-vector instruction claimed. Direct field case 2 gave garbled tiles. Restoring clean and entering case 1 first reached [field play](2215.png) with directional and button input. [Fetch comparison](compare.txt) against the graph in [compare.py](compare.py) found no new instruction outside accepted code, including in setup. Context aggregates lost no rows, detail was discarded. Results cover sampled windows only. Natural championships, every roster and pitch variation, and accurate hit setup remain unverified. Further permutations have no identified distinct structural test after reaching the terminal screen and representative field play. No boss system identified. No ready leads. Coordinator review pending.
