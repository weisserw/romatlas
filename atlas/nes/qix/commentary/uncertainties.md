# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Pass 002

[Round 1 observations](../analysis/redirect/r1/review.md) and [independent checks](../analysis/pass2.py) resolve the effect mask and perimeter boundary. Three one-byte BRKs have static control-flow support. No actual trap execution or reliable return is established. DispatchInterrupt jumps to $070D, overlapping the tenth byte of RankNames. The two zeros before $FF fill have unknown purpose. The packed audio prefix, repeated field before reset, Spritz behavior and alternate mapper routines retain the earlier interpretation limits. Demo and sprite-directory storage overlap. Split and ranking tests used artificial state.

All [11 residual ranges](../analysis/disassembly-02.md) have local boundary notes. Walker failure already returns. A successful test skips $44E4. The BRK at $7DE2 does not establish use of $7DE3. The matching return bytes after packet handlers L and M could be stale code or data, and the 13-entry dispatch covers neither return. No new evidence-backed redirect proposal. Revisit only with a distinct discriminator such as an independent entry, indexed read or repeated layout that establishes the exact bounds.

## Final review

[Redirect r2](../analysis/redirect/r2/review.md) found no independent entry or supported indexed read for the remaining gaps. Even slot indices end at $18, wall probes have bounded headings and the modeled songs never select the disputed high byte. These checks leave dormant instructions and unused data difficult to distinguish. The eleven ranges remain unknown.
