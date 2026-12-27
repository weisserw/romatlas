# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1

- Compared indexed consumers, scene and action vectors, stage field destinations, audio commands and the neighboring gameplay copy with the records in analysis/investigation.md. Names describe observed mechanics or static use. Specific character identities, original item names, animation artwork, every layout byte and which blank CHR slots were intentional remain uncertain. RAM names follow the principal use, with scratch, sprite, scene and map storage reused by mode.
- The old actor code around file $1702E, $17114 and $17296 resembles later gameplay code. Its old call addresses can land inside sound data. The names describe likely counterparts only. No execution or remapping is inferred. [R1-fade](../analysis/redirect/001/review.md) resolves the first of the 52 trailing $FF bytes. The fade at CPU $BAFF requires the terminator at file $1BBA7. The matching older copy has the corresponding byte at file $17B6D. Only the next 51 bytes of each broad region remain possible fill. There is no evidence for a stage selecting the older copy.
- The canonical LDX operands at file $F2E2 and $1221A contain alternate LDA opcodes at $F2E3 and $1221B. Both first-port branches retain the physical bytes and separate CPU entry aliases. See analysis/d1/bigfe9d.json and boot.json. IRQ points into a fill run. These observations supply no additional unsupported code ranges.
- Static handler names do not imply that every script or actor occurs in ordinary play. No new contradictory byte classification surfaced during commentary.
