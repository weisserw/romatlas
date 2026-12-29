# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Pass-001 — fixed PRG, mapper 3

[Progress table](progress.md) records byte counts. Classified/unknown by
section are header 16/0, PRG 0–3 8191/1, 8185/7, 8192/0, 8192/0, CHR 0–3
each 8192/0. Total 65544/8. [Verification](pass-001-verification.json)
passed with byte-identical rebuild. No incoming leads to retry.

CPU $8000–FFFF maps by subtracting $7FF0 to physical file offset. PRG
slots [0,1,2,3] remain fixed across CHR writes. Reset $F740 disables
interrupts, sets stack and waits on PPU. NMI $F843 saves registers and
restores them before RTI. IRQ $FFF0 lands in uniform $FF backing, so no
IRQ code inferred. Initial static discovery visited 1,142 instructions,
stopping at indirect $F7CA. [Root batches](r1/find.py) use static-only
analysis.discover_context with 20,000 instruction budget, all pages of
1,000. The five-vector analysis.pointers result at file $77E6 matches
$9270, $9976, $ABC1, $C22D, $8209. $F7A3 bounds the slot, $F7AF doubles
it and $F7C0 loads the vector. Entries use the corresponding slots and
event state. Menu $8222, jump $9F0F and audio $CB18/$CB27 stack indexed
words then RTS. Menu phase transitions with table end at $8734,
$039B < 12 and audio masks bound those dispatches. Runner state 5 at
$9DA8 stacks +11/+10. Paired immediate writes of entry minus one at
$A2DA, $A30A, $A37B, $A397, $A4C2, $A50B, $A554, $A59D, $A5E4, $A62B,
$AB1C, $AB67, $AB9D, $B71F, $B781 and $B854 feed continuations that
update corresponding runner slot, timer and drawing state. These contracts
and converging exits support the connected code. $81EA and $83D7 have
independent copy and menu setup contracts detailed in the map.

[Discovery](r1/discovery.json) records 9,377 consistent opcode starts and
5,666 referencing instructions, no overlap, all official. Final diagnostic
$F7CA is resolved structurally above. [Classification](r1/classify.py)
records the pass logic and inspected data boundaries. This is historical
code for an empty initial store, do not rerun over a later map. Repeated
screen, palette, sprite and audio formats have direct indexed consumers or
matching descriptors. Data groups do not imply exhaustive record layouts.
$AF5A mirrors the nine thresholds at $AF3A but both nearby loops read
$AF3A. $CF98 is a four-byte copy source per $CF81 and $CF84. Executing
$008E/$0091 is RAM coverage. Uniform tail ends before the vectors.
No contradictory sampled fetches. All classification is Static, confidence
0.99 except two inferred entries 0.97. [Scenario evidence](scenarios.json)
links selected PPM and RAM, plus aggregate JSON per window. Detail capacity
zero deliberately drops detail, no aggregate loss. Initial timed step
superseded by saved exact title snapshot. The ordinary and assisted trials
are separate, their union checked against all discovered starts. Remaining
event repetitions are unlikely to distinguish isolated tails.

### Residuals for redirect, inclusive

* $14B9 CPU $94A9. RTS after $94A8, which is the actual target of $9478,
  $947D and $9483. Apparent word $94A9 at $B852 crosses LDA immediate
  encoding. No independent exit contract yet. Compare duplicate terminal
  sequences and any split-address dispatch with the successor at $94AA.
* $327D–327F CPU $B26D–B26F. STA $0391 before CLC/RTS after the same
  store followed by RTS. $B265 bypasses it. Compare the second player
  increment routine $B272 and callers' carry expectations for an alternate
  update entry. A local store is suggestive but its entry role needs review.
* $3513–3516 CPU $B503–B506. RTS plus PLA/TAX/RTS following two exits
  which restore X before publishing $03BE. Review the saved-X stack
  precondition with analogous display routines, distinguishing $B503 from
  $B504. Apparent pointer hits in operands crossing into opcode $B5
  cannot establish a caller. At present return fragments versus incidental
  bytes remain ambiguous. No execution requirement imposed.

[Toolkit report](toolkit-issues.md) records NES-01. No changes to toolkit.

## Redirect 1 · pass-001

[Complement and review](redirect/r1-tails/review.md) records proposals
R1-01 and R1-02 and the separate rejection review for R1-03 and R1-04.
[Reference and sibling comparisons](redirect/r1-tails/results.txt) are reusable.
The second state-5 stack dispatcher at $AE80 uses the same offsets as
$9DAD. No new targets. Broad progression already includes the final victory,
Olympics standings and return. No residual-specific gameplay test emerged.

## Pass-002 — independent disassembly review

[Check](r2/check.py) · [results](r2/results.txt) · [historical annotation script](r2/annotate.py) · [original comparison](redirect/r1-tails/review.md).
Fixed CNROM [0,1,2,3]. CPU minus $7FF0 gives physical offsets. No new
fetches claimed. Prior [scenarios](scenarios.json) include the final
championship and standings, movement in each event and return. Ordinary
mat contact remains unavailable. No missing later milestone or new state
contract for the residuals emerged. Forcing the PC would assume the very
entry being tested.

* R1-01 verified Static code $327D–327F ($B26D–B26F). Transform lane two
  into lane one, swapping absolute $0391 and $0392 operands on known
  instruction boundaries. Insert the separate zero store and RTS after
  LDA #0 and increase the branch displacement by four. All 53 bytes then
  match, including STA $0391 before the common CLC/RTS. The special exit
  preserves CMP carry on wrap, as required by JSR/BCC at $B9C4. The
  proposed store has the precise lane operand and joins the counterpart
  exit given ID in A and an ordinary return address. $B265 skips it.
* R1-02 verified Static code $3514–3516 ($B504–B506). Both TXA/PHA
  entries at $B485 and $B557 leave X above the return. $B55C branches
  directly to the next routine $B507 with that stack shape. Omitting
  the five-byte publication from $B4E8, $B4FB and $B5D9 predicts exactly
  PLA/TAX/RTS here. All five other PRG copies of this triplet are three
  known instruction starts. Only the complete triplet restores X and
  balances the stack. No evidence that either new path runs.
* R1-03 and R1-04 remain blocked at $14B9 and $3513. The [prior comparison](redirect/r1-tails/results.txt)
  and local source still support a return one byte earlier in each case.
  Neither single byte has the independent lane or stack evidence of the
  other tails. The $B503 RTS cannot unwind saved X. Separate return,
  incidental byte or spacer remains uncertain.
* D2-01 blocked $324C ($B23C). Corrected the scope of pass-001 region
  77. Indexed loads at $B1E4/$B1F5 have bases exactly $20 apart. For
  indices $00–1F the second set adds $1E except for identical $3C at
  $17 and identical $39 $59 $5A at $1D–1F. The latter three share $74
  descriptor flags. This supports all 64 bytes independently of the
  selectors seen. The 65th byte would require index $20 or $40 outside
  that comparison. $60 is indeed a real pose, with a different two-part
  descriptor. $A4B7 uses it as an immediate launch overlay, independent
  of the tournament frame lists. This makes a literal possible but gives
  no evidence of an extra entry here. Neither $B23B nor $B23C occurs as
  a PRG word. No other direct or indexed reference in discovery spans it.
  The preceding data and independent $B23D entry also leave room for
  an isolated RTS. No consistent format or instruction contract decides
  this byte. Keep it unknown unless a separate data or control relation
  emerges. [Original map](../maps/pass-001.json) preserves the earlier claim.

[Validation and byte-identical verification](pass-002-verification.json).
Header 16/0 classified/unknown. PRG 0–3 8191/1, 8190/2, 8192/0,
8192/0. CHR 0–3 each 8192/0. Total 65549/3. [Progress](progress.md)
contains code splits. [Toolkit report](toolkit-issues.md) unchanged.

## Round 3 — pass-003 retained conclusions

Restored pass-002. Its entire physical complement was [[5305,1],[12876,1],[13587,1]]
in decimal file offset and length. The user explicitly authorized this batch
exception to structural proof for these three bytes alone. Manual generic Data
of unknown meaning, confidence 0, records that choice. Each $60 remains ambiguous
in the fixed PRG context [0,1,2,3].

* R1-03 at $14B9 ($94A9) could be a separate return or data after the shared exit.
* D2-01 at $324C ($B23C) could be a literal beyond the matched lists or an RTS.
* R1-04 at $3513 ($B503) cannot unwind saved X. Independent return versus data remains open.

[Prior findings](redirect/r2-boundaries/review.md) and lead statuses stand.
No additional tests or execution. Static support remains 65,549 bytes.
Classified/unknown counts are header 16/0, PRG 0–3 and CHR 0–3 each 8192/0,
total 65552/0 including the three Manual bytes. [Progress](progress.md)
records the splits. Both maps validated and [pass-003](pass-003-verification.json)
rebuilt byte-identically. [Toolkit report](toolkit-issues.md) unchanged.
