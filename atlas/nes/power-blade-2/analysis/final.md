# Power Blade 2 investigation handoff

The current map is [pass-003](#round-3-disassembly-under-the-user-authorized-batch-exception). It covers every byte, including two user-authorized Manual Data exceptions whose structural roles remain unresolved.

## Historical pass-002 result

The coordinator accepted a terminal incomplete classification after two rounds. The input is the English NES version with MMC3 banking. Physical offsets include the 16-byte header. The final pass-002 map has SHA-256 5ff3cc52118c4da314a4b32c312a0524826044fb6b78ab5ef9385e560d2425d2.

ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).

The displayed percentage rounds up. Classified bytes comprise 51,724 code, 79,293 data, 53 padding, 16 text and 131,072 CHR. The [progress record](progress.md) includes bank totals, checkpoint results and the coordinator's independent comparison. The [investigation ledger](investigation.md) preserves the reasoning across both passes.

## Disposition of leads

The [first redirect](redirect/r1/handoff.md) led to independent verification of R1-flow (7,647 code, 444 data), R1-contract (352 code) and R1-data (6,651 data). The [second redirect](redirect/r2/handoff.md) reviewed R1-pending. Each of its two singletons remains unresolved independently.

| Physical offset | CPU view | Evidence and limit |
|---|---|---|
| $16ADE | $AACE in bank 11, pair 10/11 | Both directions converge on a tail jump to the spawn helper. The following distance test has separate exits. |
| $1EFEF | $EFDF in fixed bank 15 | The player update wrapper tail-jumps into pair 8/9. The play-step list addresses the next return at $EFE0. |

Each $60 could encode a spare return or separate adjacent routines as padding. Neither stack contract consumes that byte. The known paired-return examples have independent entries. No supported computed target or data extent resolves either site. Reopen individually if a stack producer, read contract or independent stub convention emerges. Neither forcing execution nor a successful rebuild settles this question.

## Reachability and use

The [scenario record](scenarios.json) distinguishes normal menu and first-stage play from RAM-assisted later stages, boss and ending tests. Sequential ending playback reached the credits and returned to mode zero. The union of samples contains 5,744 physical instruction starts, 3,800 seen in natural play. These observations neither establish an unassisted clear nor prove full emulator compatibility.

Use the [commentary handoff](../commentary/progress.md), [editorial findings](../commentary/editorial-audit.md) and [limits](../commentary/uncertainties.md) with the annotated assembly. Field identities, individual resource meanings and natural use of static paths remain partly uncertain. In the NES debugger, supply the full buttons array and an empty array for release because single-button updates cleared input in this build.

## Round 3 disassembly under the user-authorized batch exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

This total includes two manual exceptions. Structural evidence supports 262158 bytes, comprising 51724 code and 210434 non-code. The user authorized generic Data with Manual provenance only for the verified physical complement of pass-002, subject to a ten-byte ceiling. Subtracting all classified regions from the entire file including the header gave exactly `[[92894,1],[126959,1]]` in decimal offset and length pairs. No new structural or execution evidence was obtained.

* File $16ADE (92894, length 1), PRG 11, CPU $AACE with [10,11,14,15]. The spawn tail jump leaves no required extra return.
* File $1EFEF (126959, length 1), PRG 15, CPU $EFDF with [*,*,14,15]. The dispatch selects $EFE0 independently of this byte.

Both $60 bytes retain unknown meaning. An isolated RTS and non-code remain plausible at each site. The [R2 review](redirect/r2/handoff.md) and the blocked structural status of [R1-pending](leads.json) stand. No other leads changed. Reopen either site only on new supporting evidence. No gameplay or research repeated. Prior [scenario results](scenarios.json) and 11983 observed code bytes are unchanged.

[Pass-003 verification](pass-003-verification.json) confirms a byte-identical rebuild from the [new checkpoint](../generated/pass-003/game.asm). The [map](../maps/pass-003.json) and internal state validated and match SHA-256 `9c379df2e0269afeaf19a5a4aa057a37a790b84ee224afc28f8b179b0ae2b4b2`. All 2230 prior regions match the [pass-002 state backup](state-pass-002.json). Only two map.annotate additions were made, IDs 2231 and 2232, confidence zero. Generated assembly differs only by the two Manual Data headers and spacing. [Toolkit issues](toolkit-issues.md) retains NES-01, resolved operationally with buttons arrays. No new blocker. Commentary review for pass-003 remains separate.

## Round 3 terminal handoff under the two-byte exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Pass-003 covers 262,158 structurally supported bytes plus the two user-authorized Manual Data exceptions at physical offsets 92894 and 126959, length one each. Neither $60 has a proven role. [Redirect closure](redirect/r3/handoff.md) retains the prior rejection review and [lead history](leads.json). No new leads were produced or consumed.

Both the internal store and portable map validate. The [checkpoint](pass-003-verification.json) and [final commentary](../commentary/verification.json) rebuilt byte-identically. The [strict audit](../commentary/audit.json) passed for all 2,232 regions and 4,180 unit segments. Independent checks confirmed contiguous physical coverage, frozen input hashes and a current [reading copy](../commentary/reading-after.asm). See the [editorial review](../commentary/editorial-audit.md) for the changed boundaries. [NES-01](toolkit-issues.md) remains a confirmed button input discrepancy with a working array workaround. No workflow blocker remains.

Checked [archive options](../archive-options.json) against the toolkit document rules and NES profile. All 28 Markdown paths are accounted for, including 12 additional retained records and six superseded instruction copies marked for omission. The [game profile evidence](gameplay.md) supports the existing public description. No archive, cleanup or publication was performed. Disk free 21 GiB, scratch 196 KiB.
