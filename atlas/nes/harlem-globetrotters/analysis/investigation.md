# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 · pass-001

No incoming leads. Internal map validated and [pass-001](pass-001-verification.json) verified byte-identical. See [scenario ledger](scenarios.json), [source handoff](d1/handoff.md), [toolkit report](toolkit-issues.md). No toolkit issues found. Static investigations and their limits follow.

* [Vector discovery](d1/discover.json) using [ten roots](d1/discover.py) returned 143 candidates, all corroborated by the connected walk. Its indirect target diagnostic is the $AD84 jump through $DD. The [extended walk](d1/walk.py) and [physical results](d1/flow.json) integrate accepted contextual opcode fetches, direct targets and return continuations. No overlapping instruction boundaries, unresolved illegal decodes or missing retained ROM starts in that walk. The local length reader uses the configured toolkit repository's opcode descriptions. Map validation independently checked instruction spans. [Builder](d1/build.py) records every classification decision via map.annotate. Do not rerun against a populated store.
* Startup [trace](d1/reset.json) follows $BFC5 at physical $03FD5 until $BFF4 writes the last MMC1 bit, then $BFF7 at physical $1C007 jumps into $C001. Replicas at each 16 KiB tail share this complete instruction stream. The first seven have $FFC4 RTI and $FFC5 reset high aliases. The last vector words select $C7AF/$BFC5/$C729. Only actual low-alias fetches have Observed provenance. Startup $C006 sets control $1E through five writes at $F94D, leaving pair 14/15 fixed. $F98F writes five bits at $FFFF. $C054 selects [10,11,14,15] and calls $9000. $C074 selects [12,13,14,15] and calls $91C3. $C737, $C745 and $C757 explicitly bracket menu calls with pages 5 and 6. $D6B2, $D6EC and $D72F access page 5 tables before restoring 6. Transfers save and restore $D3. The pointer-fed screen loader temporarily maps page 0. $F500 selects sample pages but the corresponding bodies are FF runs. Structural slack does not imply that those bytes cannot be read.
* $EFE2 pops the return word, reads the next LE callback into $44, advances the continuation two bytes and waits for NMI $C885. $C825 independently shifts transfer flags into the $C875 vector lookup via $0203. $F669 unpacks a wrapper mask using four one-byte and four word slots, correcting the caller return. $F159/$F189 take four/two bytes, $F87A/$F814 take eight/four, $EFBD/$F113/$F12B take two. $F6F5 retrieves coordinates and terminated text, returning after the terminator at $F7B3. All inline ranges are barriers, including text in switch pair 10/11.
* Page 5 $9E53 bounds the ten statistics rows, $9E9A loads their addresses and $9EAC dispatches. Page 6 $A575 and $AAE4 mask four direction bits, double, skip zero vectors and dispatch through $06 to handlers using the selected-player lists. $AD18 has ten compatible entries before the script initializer at $AD2C. The larger compare constant at $AD71 cannot justify interpreting the following code as more words. $E2CA limits the command table at $E256 to forty entries with handlers returning to the sound loop or channel reset. Generic data extents combine table patterns, consumer references and adjacent routines. The [builder](d1/build.py) contains the range-specific evidence, including repeated small bytes at $9DC8 and the nonfunctional NOP/KIL sequence at $9342. Neither requires a precise table schema.
* Additional static contracts include $A1F2 feeding the six selector bytes into $F500, $AFBF comparing the current and target player coordinates before joining $AFDA, $B738 testing $C1-$C3 and calling $B67E, $C469 supplying matching A/X player indices to $C477, $EF1A unpacking the $E8 mask then queueing $EF28, and $E15F/$E16D, $B0A9/$B0B7/$B0BE and $F5CD-$F601 sibling pointer helpers. $F602 shifts an eight-bit factor through a two-byte accumulator. $F68C advances Y, mask and X and rejoins $F67B or $F694. $F594 has the same X-countdown delay contract as $F59C. These structural claims imply no natural selection.
* [Court](d1/court8.png) at frame 1793 is the clean root for all three independent patches. $C8E8 decrements the four F5-based digits at $02EA/B/D/E, with FF separator. $C92C sets $1C on underflow. $C087 consumes it and jumps to $8E58 after delay. $02F0=1 selects halftime, 3 selects fourth-quarter comparison of $0582-$0587. [Halftime](d1/half9.png), [restart](d1/end9.png) and [overtime](d1/final9.png) confirm distinct outcomes. Each run explicitly restored and reasserted input. The latter two sampled no additional instruction starts after halftime, despite distinct screens. Ordinary match repetition has no obvious bearing on the six residuals. No separate ending credits identified.
* Redirect should evaluate the physical singleton $151EB ($91DB), $15F28 ($9F18), $16073 ($A063) under [10,11,14,15], $1AF39 ($AF29) under [12,13,14,15], $1D6C1 ($D6B1) and $1C010 ($C000) in fixed slots. Four $60 bytes follow another RTS. $AF29 follows an unconditional jump to $AD87. The five addresses have no literal LE match in PRG. The apparent $C000 literal at $1AEDE spans two instructions, and the repeated startup JMP targets $C001, bypassing $58. No direct flow or observed entry identified. Check split-address or stack-built continuations, and whether independent sibling layout supports an epilogue or entry contract. A single plausible opcode alone cannot distinguish a spare return, padding or data. These require inference beyond the available easy paths. This is an incomplete first pass, not terminal exhaustion.

ROM classification: 100.00% (262154 / 262160 bytes classified; 6 bytes unknown).

Incomplete. 25860 code bytes and 236294 non-code bytes in 748 evidence-bearing regions. 2720 distinct traced ROM instruction starts spanning 5669 bytes. 5230 of these bytes have natural fetch evidence. Detail capacity intentionally zero. No aggregate loss or budget stops in retained captures. Source editorial review remains separate.

| Physical area | Code | Non-code | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 00 | 0 | 8192 | 8192 | 0 |
| PRG 01 | 54 | 8138 | 8192 | 0 |
| PRG 02 | 0 | 8192 | 8192 | 0 |
| PRG 03 | 54 | 8138 | 8192 | 0 |
| PRG 04 | 0 | 8192 | 8192 | 0 |
| PRG 05 | 54 | 8138 | 8192 | 0 |
| PRG 06 | 0 | 8192 | 8192 | 0 |
| PRG 07 | 54 | 8138 | 8192 | 0 |
| PRG 08 | 0 | 8192 | 8192 | 0 |
| PRG 09 | 54 | 8138 | 8192 | 0 |
| PRG 10 | 2622 | 5568 | 8190 | 2 |
| PRG 11 | 1355 | 6836 | 8191 | 1 |
| PRG 12 | 4136 | 4056 | 8192 | 0 |
| PRG 13 | 6107 | 2084 | 8191 | 1 |
| PRG 14 | 7565 | 625 | 8190 | 2 |
| PRG 15 | 3805 | 4387 | 8192 | 0 |
| CHR 00 | 0 | 8192 | 8192 | 0 |
| CHR 01 | 0 | 8192 | 8192 | 0 |
| CHR 02 | 0 | 8192 | 8192 | 0 |
| CHR 03 | 0 | 8192 | 8192 | 0 |
| CHR 04 | 0 | 8192 | 8192 | 0 |
| CHR 05 | 0 | 8192 | 8192 | 0 |
| CHR 06 | 0 | 8192 | 8192 | 0 |
| CHR 07 | 0 | 8192 | 8192 | 0 |
| CHR 08 | 0 | 8192 | 8192 | 0 |
| CHR 09 | 0 | 8192 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 8192 | 0 |

## Round 1 redirect · r1-boundaries

[Exact complement and rejection review](redirect/r1-boundaries/handoff.md), [primary results](redirect/r1-boundaries/details.txt), [plan](redirect/r1-boundaries/plan.md). No proposals or map changes. All six singleton interpretations remain ambiguous after comparing 26 return boundaries, repaired stack continuations, seven dispatch paths, script widths, split constants, bank switches and sample extents. The descriptor reader can cross the replicated reset prefixes before $BFF0. No claim of actual playback. See the review for a pitch-table count correction. Previously tested period transitions cover both final-score outcomes.

## Round 2 · [disassembly pass-002](d2/handoff.md)

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The map is complete under the user's explicit exception for six bytes. Independent structural evidence covers 262154 bytes in the original 748 regions, comprising 25860 code bytes and 236294 non-code bytes. The six additional bytes bring mapped non-code to 236300 bytes in total. All 754 regions carry evidence or an explicit decision record. Editorial acceptance is separate.

The user waived structural proof only for the following physical file [offset,length] pairs, including the header. The loaded map and both pass-001 and current files had exactly this complement before annotation, below the ten-byte limit.

`[[86507,1],[89896,1],[90227,1],[110393,1],[114704,1],[120513,1]]`

[Prior review](coordinator-review.md) left five possible RTS instructions and one possible CLI ambiguous. The row and script dispatches and adjacent exits did not establish separate return entries. Startup jumps to $C001, bypassing $C000. None of those observations resolved code versus data. The [annotation script](d2/annotate.py) used map.annotate for IDs 749–754 in the listed order, each unlabeled generic Data with Manual provenance and zero confidence. Meaning and reachability remain unknown. No new static or execution evidence was inferred.

| Physical offset | PRG bank | CPU alias | Effective 8 KiB slots |
|---|---:|---|---|
| $151EB | 10 | $91DB | 10/11/14/15 |
| $15F28 | 10 | $9F18 | 10/11/14/15 |
| $16073 | 11 | $A063 | 10/11/14/15 |
| $1AF39 | 13 | $AF29 | 12/13/14/15 |
| $1C010 | 14 | $C000 | fixed 14/15 |
| $1D6C1 | 14 | $D6B1 | fixed 14/15 |

[Pass-001](pass-001-verification.json) was preserved. All prior regions compared equal. The internal map passed validation before editing, after editing and after save/reload. The [export](../maps/current.json) matches [pass-002](../maps/pass-002.json) and the saved store with SHA-256 `9edb25386a61b4af3af07c5077dbaaa2e6477a25b96a42df04be027c8914c485`. The checkpoint validated the map and [verified](pass-002-verification.json) a byte-identical [rebuild](../generated/pass-002/game.asm) against the unchanged input.

No [ready leads](leads.json) consumed or produced. No research, gameplay or patches repeated. [Prior execution](scenarios.json) remains 2720 distinct ROM instruction starts spanning 5669 bytes, including 5230 bytes fetched naturally. Next step is current-source commentary and verification. [Toolkit report](toolkit-issues.md) records no toolkit issues found.

| Physical area | Code | Evidence-backed non-code | Manual Data | Classified | Unknown |
|---|---:|---:|---:|---:|---:|
| Header | 0 | 16 | 0 | 16 | 0 |
| PRG 00 | 0 | 8192 | 0 | 8192 | 0 |
| PRG 01 | 54 | 8138 | 0 | 8192 | 0 |
| PRG 02 | 0 | 8192 | 0 | 8192 | 0 |
| PRG 03 | 54 | 8138 | 0 | 8192 | 0 |
| PRG 04 | 0 | 8192 | 0 | 8192 | 0 |
| PRG 05 | 54 | 8138 | 0 | 8192 | 0 |
| PRG 06 | 0 | 8192 | 0 | 8192 | 0 |
| PRG 07 | 54 | 8138 | 0 | 8192 | 0 |
| PRG 08 | 0 | 8192 | 0 | 8192 | 0 |
| PRG 09 | 54 | 8138 | 0 | 8192 | 0 |
| PRG 10 | 2622 | 5568 | 2 | 8192 | 0 |
| PRG 11 | 1355 | 6836 | 1 | 8192 | 0 |
| PRG 12 | 4136 | 4056 | 0 | 8192 | 0 |
| PRG 13 | 6107 | 2084 | 1 | 8192 | 0 |
| PRG 14 | 7565 | 625 | 2 | 8192 | 0 |
| PRG 15 | 3805 | 4387 | 0 | 8192 | 0 |
| CHR 00 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 01 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 02 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 03 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 04 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 05 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 06 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 07 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 08 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 09 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 0 | 8192 | 0 |
| Total | 25860 | 236294 | 6 | 262160 | 0 |

## Round 2 · [redirect closure](redirect/r2-closure/handoff.md)

Pass-002 covers 262160 bytes across 754 contiguous regions. Zero gaps under the six-byte Manual Data exception. Structural ambiguity unchanged. No new research, proposed bytes or ready leads. Terminal under the exception.
