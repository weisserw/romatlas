# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

### C1 redirect questions

- CPU $AEBA..$AEFF, file $2ECA..$2F0F. The fallback advances its list index in RAM but compares A after masking a legal bit. The nominal no-move exit appears ineffective. Check whether ProcessTurn guarantees at least one listed move and whether edited boards with empty centers can violate that assumption. Limit a controlled no-match trace to one list traversal.
- CPU $BBD9..$BC02, file $3BE9..$3C12. Equality branches to a pop before the local push. Check callers and expected stack layout before interpreting this isolated history replay. Likewise $A277 queues an unusual address byte order. No normal entry established.
- Search tables include length-prefixed opening choices and six-square edge weights. Individual opening lines, intended evaluation strengths and the full meaning of audio flags remain uncertain. D1 checked surrounding consumers and command patterns. No structural change proposed.

### Final disposition after [R1-001](../analysis/redirect/R1-001/handoff.md)

- The ordinary occupied centers suffice for fallback coverage if occupancy and side persist. The board editor can break that condition. A direct artificial entry with only a center legal reached the end of the list and branched back. The probe stopped before reading code as data. Natural reachability and subsequent behavior remain open.
- Replay equality consumes an outer byte even with an initial zero. The isolated attribute test would address CHR ROM at PPU $1123. No ordinary callers or intended corrections established.
- Link walks, candidate counts and the pitch domain check out. Individual book lines and track flag semantics remain unresolved. The first zero at CPU $E3E7 terminates track 14. Four skipped bytes beside loops resemble endings without evidence of execution.
