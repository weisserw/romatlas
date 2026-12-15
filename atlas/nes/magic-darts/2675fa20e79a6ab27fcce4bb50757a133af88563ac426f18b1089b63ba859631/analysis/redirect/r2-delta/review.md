# Round 2 redirect · pass-002 · incomplete

[Plan](plan.md) · [check](check.py) · [result](result.txt) · [prior reasoning](../r1-structure/review.md) · [source](../../../commentary/source/game.asm) · [readability and verification](../../../commentary/progress.md). Reproduce from workspace root with `python3 -B analysis/redirect/r2-delta/check.py`. State, current map and pass-002 SHA256 d9fa958a17bc523b97923a12ac4e552932ee5afca8bf3139ae1cdfa43a824b0f. All previous region records unchanged. R1-01 already accepted 18 Static bytes. No new proposals, acceptances, map edits or runtime claims here.

## Internal map complement

262154 of 262160 classified. Hex intervals exclude the end. Lower slots are immaterial to the fixed sound code. Each row is unresolved between empty returns and inert separators.

| Physical | CPU | Effective PRG slots | Neighbor IDs and source |
|---|---|---|---|
| 03E20–03E22 | BE10–BE12 | 0,1,14,15 | 289 PackLowerDigits / 290 AppendSprite, 8039–8062 |
| 03E48–03E4A | BE38–BE3A | 0,1,14,15 | 290 AppendSprite / 291 SelectController, 8062–8090 |
| 0CAFD–0CAFE | CAED–CAEE | ?,?,6,7 | 583 ResetVoice / 584 SoundDebugNumbers, 13999–14089 |
| 1CAFD–1CAFE | CAED–CAEE | ?,?,14,15 | 855 ResetVoice / 856 SoundDebugNumbers, 18893–18983 |

## Rejection review

Rechecked [literal words, branches and aligned exits](../r1-structure/check.txt), [padding, indirect jumps and stack patterns](../r1-structure/context.txt), [handler words](../../r1/pointers.txt) and current source. The [new instructions](result.txt) at $CDC3 compare a locally maintained sentinel and encode the same target twice (14559, 19453). [Independent consumer check](../../r2/verify.py) puts DMC pairs at that target. This supports the fragment without a caller. It supplies neither a new return convention nor an edge to another gap. Unlike this fragment, each extra $60 has a complete one-byte decode but no relationship to a producer, branch or stack argument that distinguishes code from padding.

The two double gaps follow a final digit store and a sprite count increment, each already terminated by RTS. Their 40-byte spacing includes the entire sprite routine. A continuing stride lands inside controller processing. Ordinary even alignment needs neither pair. Each extra byte, considered separately, could still be an empty return or part of a two-byte separator. The single sound byte after the duty store and RTS could align the debug block, but the duplicate engine reproduces that same boundary and provides no independent evidence for alignment. The established zero fills do not demonstrate a $60 alignment convention. Uniformity here is precisely repetition of the adjacent exit opcode. These facts cannot distinguish generic non-code from return stubs even without demanding a specific data format.

The earlier negative scan excludes ordinary local branches and literal pointers, including stacked address-minus-one words. The sound targets use a 16-word table or $C6BE minus an eight-bit operand (17524–17539, 18201–18214). Display dispatch reads adjacent handler bytes (20985–21000). These give no matching constructor. The new [alternate-bank check](result.txt) also tests implicit continuation after a write or JSR across every accepted instruction alignment modulo 16 KiB, including second bytes. Only the four existing RTS instructions end there. No mapper write or JSR could supply these fallthrough or ordinary return PCs from another mapped routine. This does not exclude arbitrary stack synthesis. No supported producer was found. Forcing entry would only test RTS.

The unresolved last-opponent helper (9849), alternate sound setup (18591), copied vectors (12130) and debug displays have defined bodies, with no new selector or call into these spans. [Commentary](../../../commentary/uncertainties.md) and raw gaps show no other unclassified stream, graphics container or data tail. [Scenario checklist](../../scenarios.json) and [routes](../../gameplay.md) cover alternate scoring, Winner, High Score and title return. Shared countdown dispatch and no identified campaign leave no promising later milestone. Further input permutations cannot distinguish these layouts on present evidence.

An independent stub directory, calculated entry or consistent separator convention could reopen individual bytes. No actionable method remains on this evidence. No ready leads. Final editorial audit pending. No toolkit issues found ([report](../../toolkit-issues.md)). Start and handoff had 24 GiB available and 188 KiB scratch.
