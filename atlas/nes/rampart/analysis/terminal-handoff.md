# Rampart · round 2 · pass-002

The investigation ended with incomplete classification. The displayed percentage rounds up.

ROM classification: 100.00% (262150 / 262160 bytes classified; 10 bytes unknown).

The [current map](../maps/current.json) and [internal store](state.json) match pass-002, SHA-256 2901f8d5debfc73dce4fc6410950b768168b4085ee80e89ddabf042780402c17. All 853 classified regions have evidence. [Bank counts](pass2/counts.md) total 31,445 code and 230,705 non-code bytes. The 10,014 bytes mapped as observed reflect sampling. The [routes](scenarios.json) distinguish ordinary play from artificial transitions. They include combat, rebuilding, two-player play, later maps, defeat, continue and the hard ending. See [gameplay](gameplay.md) for source and route limitations.

## Lead disposition

[Round 1](redirect/r1/ledger.md) proposed three leads that passed independent review. C1-joins adds four three-byte jumps whose destinations agree with surrounding control flow. C1-interrupt adds a twelve-byte interrupt shell with a trap and a separate restore sequence. A conventional BRK return would skip the first pull. R1-queue adds a single return whose position corresponds to the exit of the parallel packet loop. These are static roles. Actual execution remains unconfirmed.

[Round 2](redirect/r2/ledger.md) found no ready continuation. File offsets below are hexadecimal and include the header. See the local [lead history](leads.json) and [progress record](progress.md).

* C1-returns covers seven single bytes at 1A188, 1AB9E, 1AE0A, 1AE95, 1B144, 1CA97 and 1E4B9. Each encodes RTS, yet a separator would fit the same boundary. The accepted queue inference depends on a matching loop exit. No comparable exit or data membership distinguishes these seven. Reopen on a supported control or data reference, or a discriminating comparison of their roles.
* C1-split covers 1E00F and 1A010–1A011 inclusive. Under PRG banks [14,13,7,15] the observed instruction at $9FFF stores CastleInsetY,X. Its two operand bytes are in PRG13. The NES decoder requires consecutive physical offsets and rejects this view. NES-1 records the reproduction locally. If linked instruction spans become supported, load the saved store, check the $9FFF and $A002 samples in the aim scenario and validate both fragments as one instruction. Keep the gaps until that representation is available.

These local lead limitations leave no interrupted phase. Preserve the checkpoint, [source review](../commentary/progress.md) and [uncertainties](../commentary/uncertainties.md) for any future change in evidence.

## Final acceptance

[Editorial audit](../commentary/editorial-audit.md) passed on source SHA-256 6a12e6181d1fab8e503d0da4c51a333a89a1f71aed686e3bda768c07d55fd326 with [862 entries and 1,141 units reviewed](../commentary/audit.json). The [commented rebuild](../commentary/verification.json) and pass-002 checkpoint were byte-identical to the input. The current reading copy matches the reviewed source. Both map and store validate. No archive or publication was performed.
