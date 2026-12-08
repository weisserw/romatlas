# Round 2 redirect handoff (attempt analysis/redirect/r2-a1)

- Input: checkpoint pass-002 (map sha 1089e01a...5605, unchanged) + round-2 commentary. ROM classification 100.00%
  (262160/262160, 0 unknown). Research only: map, source, ROM and toolkit unchanged.
- Leads: analysis/leads.json pass entry `round 2 redirect r2-a1`; **no new ready leads**; L-007 and L-011 got attempt notes.
- Status: **no structural corrections found; recommend final acceptance** (final editorial audit + verification still required).

## Scope
Soundness review of the weakest classifications: generic Data 0.6 (68,072 B, 477 regions), L-011 static Code 0.55
(128 B, 12 fragments), Data 0.5 (2 B, bank 6 $876F), reset stubs (L-007). Gameplay milestones from scenarios.json.

## Checks and results (scripts + outputs in analysis/redirect/r2-a1/)
1. `refscan.py` (bank-aware, all Code operands): no JSR/JMP abs into non-code or mid-instruction. The 8 fixed-bank
   JSR targets into the switch window ($8010,$9800,$9830,$9860,$9880,$9D70,$AB00,$BC00) are code starts in the bank(s)
   where code exists. Only "C!" refs are MMC1 register writes (INC $C004, STA $DFFF).
2. `codecheck.py`: no Code region ends mid-instruction or holds undefined opcodes; every relative branch lands on a code
   instruction start; every non-terminated code end is a JumpTableDispatch call followed by its inline table (13),
   a reset stub (7), or the always-taken BNE before the $ECF5 strings.
3. Indirect control flow: all 12 `JMP (ind)` sites load pointers from ROM tables (8 checked entry-by-entry; 4 are inline
   JumpTableDispatch/bank-3 tables) - every in-table entry is a code start and tables end where code resumes. Sound
   per-frame effect pointers (+$09/$0A) come only from code immediates $8252/$82CF/$8339/$836F - all code starts.
4. `island.py` (every offset in Data <=0.6, strict chain: official opcodes, sane operands, JSR/JMP to code starts,
   internal branches, RTS/RTI/JMP end): 0 chains of >=5 instructions with a JSR/IO anchor; 4 two-instruction and
   18 unanchored 4-5 instruction hits are visibly junk (PLA x4/RTI, CPY $CCCC x3/RTS, SED SED INX RTI...). Control: the
   same scan finds 370 anchored chains in known Code. `ptrmiss.py` word-run scan was too noisy to discriminate (dense
   code makes random words hit code starts) - discarded as a method.
5. Observed execution: all 7290 round-1 observed fetches and all 4711 r2-a1 session fetches (guild + area $8B) are on
   pass-002 code instruction starts; none land in Data/Text.
6. Padding: all 71 regions are single-value fills. Every 16K bank has identical stub bytes 78 EE 04 80 FE and $C000
   reset vectors (L-007 contract internally consistent; untestable at runtime, retained).

## Gameplay (scenarios.json)
- S14 guild level-up **visited** (artificial: LearnedSpells $46=$FF, Exp=9999, $03=$08): level 0->1, Exp -15, MaxHP 12->17;
  round-2 failure explained (LearnedSpells=0 takes the learn path). analysis/redirect/r2-a1/guild_probe.json.
- S15 final area $8B walk **visited** (artificial $03=$16,$95=$8B,$8A=$E2/$F0): Bank4_BuildSprites $9B00 executed
  (a8b_cov.json). L-011 fragments and $BEC3 not fetched in either scenario (reachability still unresolved).
- Deferred: boss fight (no boss-specific selector found statically; needs area-$8B foe placement contract; no
  classification value now). Natural ending visited only via the in-code trigger (S13, position patched). Long
  traced walks are slow (TK-002); probe stopped at the 10-minute runtime limit after the area-$8B results were collected.

## Compact rejection review (evidence-policy.md)
- Claim: 68 KB generic Data 0.6 is non-code. Evidence: >=12-byte no-plausible-decode heuristic plus checks 1-5. Rules out:
  code reached by any resolved direct/branch/table/indirect flow, and anchored code islands >=5 instructions. Competing
  interpretation: short (<5 instruction) RAM-only code reached only through an unresolved computed pointer. All
  12 indirect sites are resolved, so no carrier for such a pointer is known. Remaining reason: no evidence-backed
  candidate; meanings of many tables stay generic (allowed by policy).
- Claim: 12 L-011 fragments are code (0.55, Static). Decoding is complete, operands use documented RAM/IO, they fall
  into or abut known code, and the LDX #0/BEQ +2/LDX $0D alternate entry repeats in banks 3/4/7. Competing interpretation:
  dead filler bytes. This is unlikely given the instruction-exact joins. Reachability unresolved, not claimed unused.
- Claim: bank 6 $876F-$8770 is non-code (0.5). $1B is a 3-byte unofficial opcode overlapping $8771, so no consistent path. Retained.
- Bank context of bank-5 $BC00 (Command_Equip): the same routine reads bank-5 tables $BF00/$BF30/$BF60. This is consistent,
  but no runtime fetch exists yet. Optional test: equip an item with Inventory patched (does not affect classification).

## Recommendation
Final acceptance path: run the final editorial audit (`commentary.py audit`, naming/comment gaps noted in
round-2-commentary.md) and final verification. A further disassembly round has no concrete input from this redirect.
