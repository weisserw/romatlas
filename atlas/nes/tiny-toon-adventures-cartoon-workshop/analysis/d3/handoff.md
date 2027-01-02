# D3 · pass-003 · complete under the user exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Rechecked the [pass-002](../../maps/pass-002.json) physical complement including the iNES header against state and current map. Exactly [[90207,1],[104395,1],[126127,1]] in decimal, three bytes within the ten-byte cap. The user waived structural proof only for these bytes. [Application](apply.py) and [results](applied.txt) preserve the prior 2293 regions and add IDs 2294–2296 as unlabeled generic Data of unknown meaning via map.annotate, Manual provenance, confidence zero, no execution views.

[R2 review](../redirect/r2-joins/handoff.md) still applies to the [blocked structural hypotheses](../leads.json). Each $60 could be an RTS or a separator. No known entry or general alignment rule distinguishes them. Prior effective slots [14,b,10,15] give the following physical and CPU locations.

* R1-film $1605F / $A04F, b=11. The sixteen-entry nibble table closes after an earlier routine exit.
* R1-sound $197CB / $B7BB, b=12. Both lookup paths return before this byte and the next hook has its own frame.
* R1-copy $1ECAF / $EC9F, fixed bank 15 with b unresolved. Restore and return precede this byte and the stepped bank table starts one byte later.

No further investigation, gameplay or change to execution evidence. Store and portable map validated. [Checkpoint](../pass-003-verification.json) confirms byte-identical [source rebuild](../../generated/pass-003/game.asm). State, current and [frozen map](../../maps/pass-003.json) SHA256 28fe05c72b0280560fb0d0936d802bb28e610b7bcfefc6946a4072b356a65dce. 56196 code, 205964 non-code including three exceptions. Editorial review of pass-003 pending. [Toolkit report](../toolkit-issues.md) retains NES-001 with workaround, no suspected bugs, missing features or blockers. No new findings. 19 GiB free, scratch 4 KiB.
