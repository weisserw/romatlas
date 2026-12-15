# Final editorial audit

Date: 2026-12-15. Checkpoint: round3-disasm (262,160 / 262,160 bytes classified, 0 unknown).

## What was checked
- Inventory: every region and unit in review.json is reviewed, with valid source references.
- Review units: the first audit run found 214 code regions without a unit (bank thunks and blocks that
  continue a routine after an inline far-call word). Each was read and recorded; there are 2277 units now.
- Names: no address-only labels (loc_, sub_, dat_ and similar) and no raw RAM operands in game.asm.
- Form: no source line is longer than 100 characters; RAM is named by symbol in the prose.
- Content: 26 randomly chosen documented places across the PRG banks were read against their code
  by the coordinator, separately from the commentary workers. No wrong statement was found. The
  first sample showed raw addresses, garbled phrases and very long lines; these were cleaned up
  throughout before this audit.
- Leads: none open. The frozen baseline matches maps/current.json and analysis/state.json.

## Limits
- Round 3 re-read all code docs against the code and corrected about 9% of them. That was one
  reading by one worker, so isolated errors may remain.
- The busiest RAM symbols (Obj* fields, PlayerX, Temp00-Temp16 and others) were compared with
  partial access lists, not with every access.
- About 20 runs of more than 40 instructions have only the doc at their head; most are compare chains.
- Sound stream contents and the meaning of individual map blocks are not described.
- Boss, ending and several mode observations come from patched RAM states, not from natural play.
- Open meanings are listed in uncertainties.md.
