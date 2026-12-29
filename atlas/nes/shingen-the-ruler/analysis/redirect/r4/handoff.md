# Redirect r4 · pass-004 · terminal under the user exception

[Checkpoint](../../../maps/pass-004.json) and [state](../../state.json) SHA-256 12083637ceb870dc8c981a56a52015ff5cd5864b6292a7a0a6be2ba45880731b. Sorting 527 regions by physical offset confirms continuous coverage of [0,262160) including the header, with no overlap. The [bank ledger](../../round4/counts.md) has zero unmapped bytes in every bank.

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Disassembly](../../round4/handoff.md) retained all 525 prior records and added two user-authorized Manual Data bytes. Evidence alone covers 262,158 bytes. The [accepted rejection review](../r3/handoff.md#exact-residuals-and-rejection-review) still applies to both unresolved roles.

* R1-MOVE [0x352A6,0x352A7), PRG 26 $9296 [26,27,30,31]. A jump skips this byte before a separate entry. A residual RTS and a constant remain plausible.
* R1-BOX [0x3C51E,0x3C51F), PRG 30 $C50E [*,*,30,31]. The preceding return and calls to $C50F leave an optional NOP and a spacer plausible.

No new evidence, experiments, execution or reachability claims. Redirect proposed and accepted zero bytes. [Leads](../../leads.json) added, updated and ready are all empty. R1-SUPPORT still lacks a selector or handler contract. [Prior progression](../../scenarios.json) stands. No further cycle requested.

[Commentary](../../round4/commentary.md) complete. [Editorial audit](../../../commentary/audit.json) passed for 527 regions and 1,383 units. [Verification](../../../commentary/verification.json) passed byte-identically. No new [toolkit issues](../../toolkit-issues.md). Disk available 20G, scratch 208K.
