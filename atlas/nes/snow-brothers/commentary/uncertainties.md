# Pass-002 uncertainties

Both one-byte entries below use the user-authorized Manual Data exception. The [prior review](../analysis/redirect/r1-returns/review.md) checked dispatch tables, pointers, indexed access bounds, surrounding layouts and sampled execution. An isolated return and noncode remain plausible for each. The two placement labels mark storage only. Neither byte has an execution view.

- [Physical $1679C](source/game.asm#L9651) appears at $A78C with PRG banks [10,11,14,15]. Neither parallel dispatch selects it. The two 43-byte flag rows start at $A78D and $A7B8.
- [Physical $1E6E8](source/game.asm#L20343) appears at $E6D8 with PRG banks [*,*,14,15]. Either outcome of BCC +0 reaches the return at $E6D7. PushPartnerRight consumes signed spacing from $E6D9 onward.

The [earlier editorial review](../analysis/round-1/commentary/editorial-audit.md) still applies to actor and event identities, unreferenced table tails, natural use of the selector and reset mirrors. Source names describe the established behavior. No new redirect question arose.
