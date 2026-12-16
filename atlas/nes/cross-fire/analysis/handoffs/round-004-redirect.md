# Round 4 redirect handoff (attempt r4-a)

Input: checkpoint **pass-004** (maps/pass-004.json == maps/current.json, byte-identical) and the round-4 commentary
(commentary/verification.json). This phase did not change the map, ROM, source, state, scenarios or binary.
input/game.nes is unchanged. No emulator runs.

Classification: 262159 / 262160 bytes. The 1 unknown byte is bank 2 $8E6E (physical 20094).
Proposed classification bytes this redirect: **1** (L-RD4-001, needs independent review).
Research dir: `analysis/redirect/r4-a/`.

**Recommendation: next: disassembly round 5**, to review L-RD4-001.
- If the reviewer accepts it, the ROM is fully classified and the final editorial audit and acceptance path
  applies.
- If the reviewer rejects it, report **terminal incomplete** with the 1-byte residual. No further redirect method
  remains (see below).

## Scope
- A reasoning review of the $8E6E rejection, per evidence-policy.md ("Revisit reasoning"). This was a check of the
  premises behind it, not a repeat of the r2-a reference scan.
- Two new static checks:
  - the ROM's fill convention;
  - a scan for computed vectors with a constant high byte.
- A status review of L-R2-002, L-C2-001 and L-R1-008, and of the gameplay milestones.

## Findings
1. **Corrected premise for $8E6E.** The r2-a review (round-002-redirect.md) called a dead return and a filler byte
   "equally consistent". The ROM's own layout contradicts the filler side:
   - **Fill convention is $FF.** Every unused bank tail is a long $FF run: banks 1, 3, 5, 7, 9, 11 and 13 to the
     bank end (269–2280 B), and bank 15 up to the vectors. No unused area is filled with $60.
   - **No inter-routine padding.** None of the Data islands sandwiched between Code regions is a single byte or a
     uniform fill. All of them are consumer tables or patterned data. The only uniform island is a 10-byte $01
     table in bank 15.
   - **No patch residue.** Classified code contains 0 NOP instructions. Nothing else suggests in-place binary
     patching, which would be the only way an orphan operand byte could be left behind.
   - **The byte matches a known idiom.** $60 equals the RTS directly before it. Four other RTS-RTS pairs in this
     ROM are all code (r2-a ledger).
   - **Its bounds are exact.** The observed RTS at 20093 is on one side and the observed JMP-target
     SpawnSetChrBank at 20095 is on the other.
   - Evidence: `padcheck.py` / `padcheck.out`.
2. **Computed-vector check (new method).**
   - Method: scan every classified Code region for an immediate #$8E (LDA/LDX/LDY/ADC/ORA/EOR/SBC), to find a
     vector built from a constant high byte plus a table low byte. The r2-a immediate-pair scan would miss that
     form.
   - Result: 12 hits. Six are object pointer writes to $043F/$045C (lo $CC/$69/$83/$C3/$FC). Four are other
     pointer or parameter setups: bank 6 ($8E62/$8E75 into $04/$05), bank 10 $03CB and bank 11 $00. One is bank 12's own table base (already dismissed by r2-a). One is an
     MMC3 register write in bank 14.
   - None can form $8E6D or $8E6E as a code address in bank 2's window.
   - Evidence: `hiconst.py` / `hiconst-8e.out`.
3. **The case is symmetric.** Having no reference rules out data roles exactly as strongly as it rules out
   reachable code. The question is therefore what the author wrote, not which consumer exists. The two remaining
   competitors are:
   - a source `rts`;
   - an unexplained non-fill, non-table data byte, or an orphan residue.

   The second has no analogue anywhere in this ROM.

## Ready leads
| Lead | Evidence | Recipe | Impact |
|---|---|---|---|
| L-RD4-001 | r4-a/padcheck.out, r4-a/hiconst-8e.out, r2-a/refscan-8e6e.out, r2-a/unknown-ledger.json, observed/roots.json | Review independently. If accepted: map.annotate physical 20094 len 1 as Code, Static, CPU view $8E6E with prg_banks [2,3,14,15]. Comment: "duplicate RTS after SpawnForNewColumns_Done; no reference or fetch known". Not Observed, and do not claim it is dead. Then map.validate, pass-005, verify, and one commentary line. If rejected: record the reason and stop terminal incomplete. | 1 B; completes whole-ROM classification |

**Limit the reviewer must weigh.** evidence-policy.md says an unreferenced return opcode "still lacks sufficient
structure **on its own**". This proposal does not rest on the opcode alone. It combines:
- the exact observed bounds;
- the ROM-wide $FF fill convention;
- zero inter-routine padding;
- zero patch residue;
- the in-ROM RTS-RTS idiom.

These constraints eliminate the padding and residue competitors, but they do not prove an executed role. If the
reviewer judges that this exclusion of competitors is not enough positive structure, the rejection is sound, and
no other method remains short of a fetch or a consumer.

## Deferred / rejected avenues
- **"Deleted branch target" model.**
  - The only branch near the byte is BNE at $8E5F (offset $0C), which targets $8E6D, not $8E6E.
  - No branch anywhere in bank 2 decodes to $8E6E. The r2-a hit at $8EC7 is an operand byte.
  - A branch that was retargeted in the original source cannot be tested with any available artifact.
  - Not used as evidence.
- **L-R2-002: natural round-4 train-gap traversal and natural round-3 end.** These are reachability questions only,
  and no byte depends on them.
  - The artificial scenarios S20 and S25 already execute the same code.
  - Natural success would need long input tuning, which is excluded as difficult manual play.
  - Deferred.
- **L-C2-001: 8 static-only routines.** Every static reference form is negative (r2-a refscan), so there is no
  selector to trace backward. The r3-a traces of all round clears fetched none of them. No byte depends on them.
  Deferred.
- **L-R1-008.** This is a quality spot-check for the final audit. No traces have fetched any Data region. It is not a
  redirect avenue.
- **More gameplay traces for a fetch at $8E6E.** Every round, boss and the ending have been traced with no fetch.
  Further play has no credible prospect of a new evidence class. Rejected.

## Rejection review (L-R2-001 / L-RD4-001, bank 2 $8E6E, physical 20094, 1 B)
- **Claim:** Code (a source-level duplicate RTS), Static, with exact 1-byte bounds in context [2,3,14,15].
  Reachability is unknown.
- **Decisive artifacts:**
  - r2-a/refscan-8e6e.out and unknown-ledger.json: no reference of any kind, and the bounds are exact.
  - observed/roots.json: no fetch at 20094.
  - r4-a/padcheck.out: $FF fill convention, no 1-byte or uniform inter-routine islands, 0 NOPs.
  - r4-a/hiconst-8e.out: no computed vector.
- **What is ruled out:**
  - every referenced code, table or pointer role;
  - a pushed return;
  - a constant-high computed vector;
  - assembler or author padding in this ROM's style ($FF);
  - patch residue, as far as the absence of any patch signature allows.
- **What is not ruled out:**
  - that the byte is never executed (it may be truly dead);
  - an arbitrary one-off data byte with no consumer, which has no analogue in this ROM.
- **Strongest competing interpretation:** a non-code leftover byte of unknown origin. Nothing supports it. It
  survives only because no fetch can disprove it.
- **Outcome:** a supported proposal (L-RD4-001) based on newly combined constraints and a corrected r2-a premise. It
  goes to independent disassembly review. If the reviewer rejects it, the byte is the terminal residual with no
  remaining method.

## Gameplay milestone review
S01–S09 and S13–S28 have been visited. That covers:
- every round intro and all six round clears;
- all seven bosses, spawned and defeated;
- game over and continue;
- the ending text, THE END and the return to title.

Many of these were reached through recorded RAM-edit recipes.

The remaining scenarios are closed:
- S11 and S12 are superseded.
- S17 (natural round-4 end) is attempted and deferred under L-R2-002.
- S10 (two-player) is unavailable: pad 2 is never read.

No unvisited later-game or ending milestone remains, and no shortcut is untried. analysis/scenarios.json is
unchanged.

## Artifacts
analysis/redirect/r4-a/:
- scripts: hiconst.py, padcheck.py (run with `python3 -I <script> maps/current.json input/game.nes analysis/tools`);
- outputs: hiconst-8e.out, padcheck.out;
- before-copy: leads.before.json.

Leads: analysis/leads.json:
- added L-RD4-001 (ready);
- L-R2-001 marked reopened, with a new attempt entry;
- attempt notes added to L-R2-002, L-C2-001 and L-R1-008;
- pass record "round-004-redirect" added.

Disk: about 1.9 GB free. r4-a output is under 20 KB. Toolkit: no new issues.
