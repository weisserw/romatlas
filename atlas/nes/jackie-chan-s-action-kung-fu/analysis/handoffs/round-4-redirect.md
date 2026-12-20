# Round 4 redirect

[Pass-004](../../maps/pass-004.json) SHA-256 `82bcfe9745de5ff92e009bd5dea960daa69d17dbc3acf447641146ab518001cf`. [Commentary](round-4-commentary.md) complete for current source. Compared all 1,144 pass-003 regions unchanged and checked contiguous coverage of 262,160 bytes. Unknown complement empty. [Disassembly](round-4-disassembly.md) added only two user-authorized Manual Data bytes at confidence 0.0. Independent structural support remains 262,158 bytes.

Reused the [accepted rejection review](../redirect/r3-exits/review.md) after checking [transfer records](../redirect/r3-exits/check.log) and current source.

* R1-F, [0x173E2](../../commentary/source/game.asm#L10914), $B3D2 [?,11,14,15]. Seven transfers enter the next byte. A PLA would consume the return address on known frames. An independent entry with an extra save could support cleanup, but bypass alone cannot establish spare data.
* R1-E, [0x1A922](../../commentary/source/game.asm#L14022), $A912 [8,13,14,15]. The stack permits RTS. All three exits already jump to $A894, so a redundant RTS and a spare byte remain indistinguishable.

[Leads](../leads.json) unchanged, five verified and these two blocked. No IDs added or updated, none ready. No distinguishing new premise or actionable test. No replay or further cycle warranted. Redirect proposed and accepted zero additional bytes. Final editorial and verification gates remain separate. [Toolkit report](../toolkit-issues.md) — no toolkit issues found. Free 23 GiB, scratch 4 KiB.
