# Round 4 redirect handoff (attempt r4-a1)

Input checkpoint **pass-004** (maps/pass-004.json, sha256 2df7962b...6281, 582 regions). Map/state/source/ROM unchanged.
Classification 65550/65552 (100.00% rounded, **incomplete**). Sole residual: PRG0 $9bf3-$9bf4 (phys 7171-7172,
fixed CNROM PRG, ctx prg_banks [0,1,2,3]); neighbours QueueHexByte (Code/Static, ends with rts at $9bf2) and
HexDigitTiles (Data, $9bf5). Research dir analysis/redirect/r4-a1/ (precedent_check.py/.txt, leads.before.json).
r3-a1 scans not replayed; its artifacts (ptr_recheck, layout_scan, span_scan) reused as decisive evidence.

## Question examined
Does the pass-004 rejection's own reasoning ("bytes resemble unreferenced orphan data like $90ab/$ffb5") support a
generic-data classification under evidence-policy (non-code may be generic data after bounded inspection), or is
code vs data materially ambiguous?

## Method / result (precedent_check.txt, descriptors only)
The generic-data rule requires positive non-code evidence (repeated patterns, uniform runs, visibly non-instruction
content) plus no conflicting code evidence. Each cited precedent had such content:
- $90ab: repeats the preceding phrase-stream terminator value, inside the parsed sound-data block (data neighbour).
- $ffb5: ASCII build-timestamp text followed by a zero run - visibly non-instruction.
- GenUnused_b139 (code-sandwiched, unreferenced, accepted Data): constant-step value sequence (table-like).
$9bf3-$9bf4 have none: both bytes equal the RTS opcode that ends QueueHexByte immediately before them; the value is
a valid instruction, not a fill value (ROM fills are $00; r3-a1 layout_scan), and two equal bytes matching the
adjacent code epilogue is not "visibly non-instruction" content (their printable-ASCII status is incidental, same
as the opcode). So the precedents show orphan data *exists* in this ROM but do not transfer positive non-code
evidence to these bytes. The analogy supports the competitor's possibility, not a classification.

## Rejection review (compact)
- Candidate claims: (a) Code/Static duplicate RTS x2 (L-001, rejected pass-004); (b) generic Data/Static (tested here).
- Premises: (a) data roles falsified => code; (b) orphan-boundary analogy => data.
- Decisive primary artifacts: analysis/redirect/r3-a1/ptr_recheck.txt (no word/lo-hi/split-table/rts-trick reference),
  r3-a1/layout_scan.txt (no fill/alignment practice; code-sandwiched data precede routine entries), r3-a1/span_scan.txt
  (no branch spans these bytes - unlike L-016), HexDigitTiles anchor (entry 0 = QueueTwoDigits digit base, forward-only
  consumers), r4-a1/precedent_check.txt.
- What they rule out: table head, fill, alignment padding, pointer/stub target, in-routine span. They do not
  discriminate duplicate-epilogue code from unreferenced leftover non-code.
- Counterexample scope: rts;rts unprecedented in accepted code (weakens (a)); orphan precedents all carry content
  evidence (weakens (b)). Neither is a counterexample to the other reading; both are absence-of-support.
- Why no corrected inference/test remains: both bytes, 2 bytes total, fixed bank, no reference, no consumer, no
  control-flow constraint; runtime cannot help (unreferenced; execution would not prove data and artificial jumps
  prove nothing). Every independent constraint available has been combined; splitting (1+1 byte) gives no new
  constraint. Classification either way would be speculative. Per policy, unknown is retained where code vs data
  is materially ambiguous - it is here.

## Other avenues (commentary/uncertainties.md) - no structural prospect
- $964f (L-016) and $e7c0 (L-015) reachability: already classified Code/Static; ptr/branch scans found no caller,
  all gameplay milestones incl. ending visited without a fetch; proving reachability would change no bytes and
  proving non-reachability is not possible statically. No credible method.
- SoundInstruments 27-28, SoundDataTail_90AB, note values 14/15, DataTail_FFB5, BarTiles tail, descriptor 3,
  tentative names: all bytes classified; only semantics open, no consumer exists to trace.
- 2-player: unavailable (no player-count select, no $4017 read). No toolkit issues.

## Leads
None ready. L-001 attempt appended (round-4 redirect r4-a1), status stays rejected; pass entry recorded in
analysis/leads.json.

## Recommendation
**terminal incomplete**: 65550/65552 classified; residual PRG0 $9bf3-$9bf4 unknown (code vs leftover non-code
materially ambiguous). Final editorial audit/verification still apply if the coordinator closes out.
