# Redirect 004 · closure under the user exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Pass 004](../../pass4/handoff.md) and [commentary](../../../commentary/progress.md) complete. State and maps/pass-004.json match SHA-256 3a1c71e041db5f093f09e795b540be68425b1212d66d753f6a531591d62045be. Sorting all 902 regions by physical offset gives contiguous, disjoint coverage from 0 through 262159. All 899 Static records match pass-003 exactly. The only additions are three single-byte Manual Data records with confidence zero.

[R2-T](../../leads.json) remains structurally unresolved. [Reading copy](../../../commentary/reading-after.asm) lines 14259, 38855 and 38973 preserve the alternatives at physical $081B6 (bank 4, CPU $81A6), $3C250 and $3C30A (fixed bank 30, CPU $C240 and $C2FA). The [round 3 review](../r3/handoff.md) still applies. Countdown, color setup and drift return before these bytes. The checked transfers bypass them and no distinct entry or template distinguishes an independent RTS from a remnant. Only the user exception settles their map treatment. No reachability inference follows.

[Current uncertainties](../../../commentary/uncertainties.md) add no actionable leads. Seven other leads verified, none ready. No new experiments or proposals. Free space 22 GiB and scratch 20 MiB. Ready for coordinator audit.
