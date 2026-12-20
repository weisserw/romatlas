# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1, pass-001b

Current-source readability covered the header and all eight AxROM windows. Reviewed 1,225 scaffold entries including 1,079 code regions, 119 data regions, 13 padding regions and 14 unknowns. The 2,069 code/data units split at scaffold boundaries. Labels cover routine entries, branches, indexed data bases and overlapping operands. Comments explain the service contract, NMI stack replacement, contact and area dispatch, sprite projection, slope tests, password packing, spawn motion, view and pattern updates, audio commands and effects. See uncertainties.md for mechanical naming limits and redirect questions. No classified ranges deferred. Editorial audit remains pending.

The source edit passes used analysis/editor1.py, gloss1.txt, polish1.py and render1.py for a bank-aware operand and control-flow inventory, targeted prose and review alignment. These are round-specific working materials. Do not replay over later edits or reuse without checking dependencies. The source and review are authoritative. All 25,347 listing instructions checked against region lengths. The 34 alternate entries use explicit aliases. Standalone ca65/ld65 comparisons and both workspace verification runs matched input. Latest [verification](verification.json) identifies game.asm SHA-256 a3fd811e20de65bfd78cf34e8ab98c11b7992b321edae907f04758b3df97e564. Refreshed reading-after.asm. Checked all review ranges and locations. No change to the map, evidence or input.

### Round 1 branch and routine correction

The first review incorrectly inferred conditions from preceding operands and one incoming edge. For example, STY preserves Z in the HUD writer. The type-21 movement tail also accepts six different failures. The current source retires that naming rule across all banks. The correction uses the actual destination operations, local scope and explicit shared-tail contracts. The control-flow inventory has 710 targets with multiple direct inputs. The source no longer contains the generated When conditions. See analysis/branches1.py for the correction layer and explicit behavior notes. Prior working source, inventory, verification and handoff are preserved under analysis/scratch/round1-review/.

Rechecked handlers, indexed data bases and common tails. Added concrete notes for encounter damage, scene dispatch, palette triples, sprites, audio control, slope and line arithmetic, type-specific motion and timer exits. The corrected 1,533 code/data unit records group branch continuations with the owning routines, retaining the original 1,225-entry regional scaffold and review credit. All unit spans, reviewed locations, summary presence and source branches were checked. No missed alternate entries or address-derived suffixes identified. Mechanical naming and uncertain semantic limits still apply. Final editorial audit pending.

Standalone ca65/ld65 comparison and [fresh workspace verification](verification.json) matched the input. Current source SHA-256 is 5386266656e423761362c370d2f24c28c504219b681fa0db156a09721a83de2d. Refreshed reading-after.asm and rechecked both frozen map/state files against their originals.
