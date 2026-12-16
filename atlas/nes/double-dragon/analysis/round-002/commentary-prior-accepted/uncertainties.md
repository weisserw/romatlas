# Commentary uncertainties

## R1-COM-ACAC — static action-table / instruction overlap

Physical $01ACBC..$01ACBE in PRG bank 13 (CPU $ACAC under effective [12,13,14,15]), saved map region 8231, is Static `ora ($04,x)`. Source names it UnresolvedActionRowInstruction. $ACA7 reads $ACAC,Y as action outcomes, with an apparent selector 0..2. The branch at $ACAA falls through when the selected action is zero, into these statically decoded bytes. No actual fetch is established here. Preserve classification pending review of feasible selector/flag paths and possible dual use. Primary accepted evidence: maps/round-001-disassembly-final.json region 8231; static-analysis artifacts and direct.jsonl under analysis/round-001/. Bounded redirect check: trace the selector contract and row values; distinguish structural Code support from data consumption and from natural reachability.

## R1-COM-9B14 — static opponent parameter self-read

Physical $019B24..$019B27, PRG bank 12, CPU $9B14, context [12,13,14,15], saved map region 7949 (Static), is `lda $9B14,y` in alternate enemy-group initialization. Its kind-derived Y indexes bytes beginning at that same classified instruction. Intended dual use versus a static entry-contract mistake remains unresolved. Primary accepted evidence: frozen map region 7949 and its static-analysis batch under analysis/round-001/. Redirect should inspect the predecessor/selector contract and original Mode B initialization inputs. This is not a proposed reclassification and no observed execution is claimed for this instruction.

Provenance correction: the first working note/message called ACAC fetched/Observed; inspection of the exact saved map disproved that wording. Both overlaps are Static. Source and current handoff use the corrected claim; original batch patch and progress history remain preserved.

## Semantic boundaries retained in source

Scene actor identities, geometric axis naming, complete indirect data extents, isolated partial-handler contracts, final boss/ending prerequisites and natural cold-to-warm menu reachability remain unresolved. Established arithmetic, state changes, record field consumption, bank switches and hardware writes are explained without requiring those meanings. Unknown raw gaps remain unclassified. Stage/encounter pointer consumer groundwork is in source; existing R1-STAGE-DATA/R1-FINAL-TRIGGER leads remain the connected redirect priorities.
