# Investigation ledger

The initial workspace had no reviewed regions. Follow workflow.md's completion and investigation contract.

## Round 1 — pass-001, incomplete

No incoming IDs in [leads](leads.json). No prior rejection reused. Portable map
[pass-001](../maps/pass-001.json) and [verification](pass-001-verification.json)
agree with the internal save. See [progress](progress.md) for bank totals. Bytes
are physical file offsets in hex, including the header, intervals half open.

### Control-flow evidence

- Hardware vectors at 2000A point to F9AB/F9C1/F9B3 in bank 15. Register-save
  trampolines JMP ($09) and JMP ($0B), reset disables display and IRQs, selects
  banks 0 and 1 via $F8C1 then jumps to $8000. Initial slots [0,1,14,15].
  [Vector discovery](r1/vectors.json) uses those three entries with
  use_observed=false, max_instructions=3000 and limit=100. Its 17 candidates
  and mapper barrier seed the bounded local extension.
- [graph.py](r1/graph.py), [more.py](r1/more.py) and [read.py](r1/read.py)
  reconstruct the reviewed graph from retained contextual starts, vectors and
  explicit entry contracts. [proof.json](r1/proof.json) maps physical start
  to length, predecessor (decimal file offset or root type/hex table cell),
  capture stem when fetched, and effective slots. Null preserves irrelevant
  unknown slots. Follow branch legs, direct calls, matched local continuations
  and jumps until return or indirect transfer. Repeated work terminates by
  physical instruction. No unofficial or BRK escapes remain. Static review
  supports structure only. Do not treat all branches as feasible.
- PRG mode stays fixed in mapped paths. $F8C1 writes selector X and value A
  while $F8F7 saves $06/$07, maps X/Y, calls ($25), then restores both.
  $E194 supplies [2,3,14,15] at $8058, $E1A1 maps bank 4 at $8000,
  $DB92 installs [6,7,14,15] for sound and $F12D temporarily installs
  bank 4 for demo control. Within bank 3 the $AA06 and $B233 mapper calls
  change $8000 to bank 0 before 06A29/30/34/37 and 0724B. Preliminary
  pairing with bank 2 produced overlapping instructions and invalid paths.
  Corrected from selector and byte flow, not retried unchanged. Bank 5
  supplies data during drawing. Fixed slots stay [14,15] even across the
  C000/E000 window boundary. No RAM execution mapped back to ROM.
- Primary frame dispatch at 1DCAD indexes 1C7CD/1C7D7 with $42, then
  calls JMP ($11). Handlers use matching state transitions, flags, room and
  menu fields. Bank 0 action planes 017F0/01817 and 01868/01892 pair with
  01594 and 01225. Item effects test status, consume inventory and rejoin
  common exits, including $9591 transferring to $90FE. Ending dispatch
  018BC uses seven pairs at 018D9/018E0, updating $06D6 until indirect reset.
- Bank 2 actor selector 040E4 builds $13/$14 from 04010/0403C. 44 distinct
  descriptor starts. The first word points to animation data through $B0,
  not a handler. Treating it as code caused numerous incoherent decodes and
  was rejected. State times two selects subsequent 16-bit handlers via
  0418A–041A2. [more.py](r1/more.py) records reviewed word counts by
  descriptor including the first word. Adjacent animation markers or coherent
  handler entries delimit these slices, without asserting a maximum live
  state. Per-slot indexed field updates and shared returns corroborate the
  contracts. $AF is a small actor slot. LDX $AF forces BPL at 052D5 and
  05F38, keeping following descriptors out of code. Likewise 1F392 retains
  carry after CMP #$FE and BCC/BEQ, and 1F443 retains carry across INC.
- Bank 3 collision dispatch reads 069B5/069CA, interaction dispatch
  06E89/06EA3. Restored shadow bank precedes the jumps. Interior handler
  at 071BE installs NMI at 077A5, with paired dispatch at 07AFE/07B03.
  Bank 4 uses 08040/08056 and 094B7/094D0, bank 6 uses 0C01D/0C022,
  bank 7 uses 0EBA9/0EBBB. Handler actions, RAM field consistency, normalized
  stack returns, and coherent shared exits support each set beyond the
  pointers themselves. Additional contract roots in more.py include paired
  save routines, viewport initialization, actor motion, renderer queue
  writers, menu pages, arithmetic and resources. Examples include 04214
  choosing signed movement via CLC/BIT or SEC, 042BE handling command F7,
  1F81C delivering the quotient after eight shift/subtract iterations,
  1F407 staging a two-byte subtraction and 1F416 committing its result.
- The 54 overlapping BIT skip sites each have a legitimate shorter decode
  beginning inside the enclosing instruction. Preserve both via proof.json
  plus region evidence, emitting only the enclosing bytes once. See
  [toolkit report](toolkit-issues.md). Commentary should document alternate
  entries, including physical 06DC5 and 1F0D3. Compare any changed map with
  the proof before reusing this pass's coverage.

### Data and reachability

[build.py](r1/build.py) records the individual data checks and proposed ranges.
Review used adjacent control boundaries, indexed consumers, observed bank
contexts, raw repetition and [a bounded scan](r1/scan.py) for contrary
instruction runs. It identified the demo decoder inside bank 4 and separated
the shop handlers in 7. Large resource banks show repeated tile quartets,
grids, sparse packed fields and records rather than coherent competing code.
Exact tile-to-room boundaries, sound sample lengths and every animation
selector remain open. No complete schema claimed. Header, CHR and PRG are
separate. Bank 1 message pointers from 1FA3D/1FA4D map to starts 02010,
02182, 022DB, 02411, 02527, 02832, 02A0A, 02B7D, 02C41, 02DAF, 02FC9,
02FEE, 03206, 034C5, 03A02, 03B6C. Advancing by one plus each length tiles
all groups exactly through 03F96. The prefix decoder compares at $BF86.
All 256 split square values at 1C010/1C110 equal the square of their index.
The repeated movement magnitude waveform and high-bit text separate at 1C310.

[Scenario checklist](scenarios.json) links evidence and incremental gains.
Natural play visited the introduction, town, interaction and inventory. Later
inventory attempts selected different items without reaching a spell or new
area. Map routine at 1ECE0 increments $51 and shifts the old value four times
to form $62 through $F124. $42=1 selects the transition, $43 the continuation.
Room entry at 1E218 checks $06F0. The bank 3 sequence at 062DB sets it and
requests $10, while 0629F increments $51. Replicating these effects in RAM
gave the victory screen. Physical 01955 loads $91 for the mountain sequence.
Those results are artificial. No natural boss win, spell use, credits roll or
end-to-end playthrough claimed. Untested levels have no current link to the
three unresolved bytes. No register injection used.

### Redirect questions

The exact unknown set is 00746 ($8736 bank 0), 04E58 ($8E48 bank 2), 0567B
($966B bank 2), all $60. Immediate predecessors are unconditional tail jumps
to $D68C, $F212 and $8289. The next instructions independently start routines.
No matching direct control edges or literal little-endian target words found.
RTS is a plausible redundant epilogue, but one-byte data or alignment cannot
be ruled out by adjacency and decoding alone. Check for split address planes,
return-address-minus-one stack dispatch, relative offsets or independently
supported repeated epilogue contracts. A forced PC would assume the conclusion.
Review BIT overlaps and static dispatch assumptions before any final judgment.

## Round 2 — pass-002

Reproduced [the redirect tests](redirect/r1-tail/results.txt) on pass-001 with
no differences. [Independent check](r2/check.py) and [output](r2/check.txt)
compare bank-resolved subroutine targets, local instruction boundaries, indexed
read alternatives and retained captures. Run with PYTHONPATH=analysis/r1.
The original negative result rules out the reviewed entry mechanisms only.
The revised claim is one **Static** return instruction at each of three
exactly bounded exits. Each would consume an outer subroutine return if
entered. No JMP here pushes a return or falls through to the byte.

- **tail-patrol verified**, file 0567B, $966B [2,?,14,15]. Clamp and flip
  paths join at 05678 without a stack save. The JMP goes to 04299, whose timer
  and literal paths both end in RTS. The alternative selected at 0564A begins
  at 0567C and balances PHA/PLA around JSR 05680. The same transfer followed
  by a branch-selected RTS occurs twice, at 0493C and 05ECD. The ending of
  the neighboring path is independently known even if 966C is aligned.
- **tail-defeat verified**, file 04E58, $8E48 [2,?,14,15]. The handler changes
  to state $10 before the X=0 call and X=$FF transfer to 1F222. This BIT
  interior executes LDA #$0F, then a queue request with short returns for
  cancellation or completion. The earlier call resumes to set X. Compare
  04B9B and its selected return after the related queue transfer. State $10
  reads 0487C and starts the next handler at 04E59. Only one absolute indexed
  operand in compatible contexts could reach the byte, 04DC2 with X=$89.
  The speed routine instead steps toward 8 and indexes eight delays at
  04DD0–04DD7 with a biased base. No evidence supports index $89. This
  check does not assert all possible velocity inputs are bounded.
- **tail-vertical verified**, file 00746, $8736 [0,?,14,15]. JSR 00D8A
  provides the outer return. 00704 selects 00747 and two reverse branches
  00767/0076E rejoin the downward leg at JMP 00743. StartPlayerEffect at
  1D69C returns after a state comparison or velocity/timing reset, with
  independent JSRs at 013CB, 065BE and 1F4B9. This has no same-target
  JMP/RTS twin. The bank-local 01141 exit and two other sites strengthen
  the layout inference. No compatible absolute indexed base spans this
  byte or the patrol byte.

All three have independently anchored flanks and a returning callee with
actual JSR sites. The 34 other JMP/RTS cases are controls for placement and
stack contract only. All have selectors, so their evidence cannot establish
selection here. Data genuinely follows some JMPs, even to the animator.
Among 49 classified non-code runs directly following an absolute JMP the
shortest is three bytes, none begins with $60. No other single-byte island
separates code. A padding explanation needs unrelated alignment goals at
two odd successors and one even one. Three isolated constants would need
the same value exactly in the short-exit position without a matching data
layout. The repeated exit convention and local checks discriminate these
alternatives sufficiently for static classification. Original source intent
and use remain unresolved. Reopen upon a conflicting consumer or boundary,
or new selector evidence for reachability. Forcing PC cannot distinguish
these interpretations.

[Scenarios](scenarios.json) cover normal early play, inventory, all named
later areas, Tower Top encounter, victory and mountain epilogue with RAM
edits for progression. The five additional area reports contain no starts
outside the existing graph. Patrol JMP hits of 8, 8 and 16 in areas 2, 3
and 7 did not include 0567B. No new replay or edits in this pass.
[Acceptance](r2/accept.py), [bank counts](r2/counts.txt) and
[verification](pass-002-verification.json) record 8192 classified per PRG
and CHR bank, 16 header bytes, zero unknown throughout. Checked all prior
regions unchanged and three new RTS lines generated. Preserve r1/proof.json
as the historical graph. For these extra instructions use the map evidence
and this section, with no invented incoming edges.
