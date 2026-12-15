# Major League Baseball · round 1 handoff

The workflow reached an incomplete stop after redirect review. The map still lacks 900 bytes. Continue from pass-001 if NES upload views become available or evidence changes the boundaries. Keep the four placements separate when resuming.

ROM classification: 98.63% (64652 / 65552 bytes classified; 900 bytes unknown).

## Disassembly and play

The 65,552-byte image has fixed PRG banks 0–3. [Progress](progress.md) breaks down the 25,943 Code and 38,709 non-code bytes by physical bank. [Investigation](investigation.md) explains state dispatch, the audio return table, copied jump stubs and data consumers. Both raw baseline and classified checkpoint rebuilt identically. The internal store and portable NES map validate with the configured release binary. The pass-001 map SHA-256 is 80de1d0237fbaa5042c45025862c0cc407d40380c1a0cdb8a7621e35e04231b5.

[Scenarios](scenarios.json) distinguish ordinary menu inputs from accelerated World Series play and synthetic late-inning states. The ninth-inning shortcut demonstrated GAME SET and reset with incomplete team setup. [Gameplay](gameplay.md) includes the four-choice shortcut. Trace samples cover 656 ordinary ROM starts and 61 RAM starts, plus 2,622 artificial ROM starts counted separately. These samples can overlap.

## Commentary and redirect

The [source review](../commentary/progress.md) covers the full inventory, including storage notes for the overlays. [Uncertainties](../commentary/uncertainties.md) distinguish mechanical evidence from tentative player statistics and motion meanings. Use the shared helpers at RAM $0340 and $0356. The earlier entry list's $0355 points to the preceding return.

I reviewed the [rejection ledger](redirect/r1-overlay/review.md), the loader and copies, the six-site traversal and the adapter checks. The copy lengths include neighboring data, so they cannot define instruction boundaries by themselves. The independent walk agrees with the instruction index on all 428 starts and lengths and covers the exact complement. The heading and palette are already mapped separately. The final instruction jumps to the accept stub before three mapped zeros. No smaller data interval survives this check.

The only lead, CHR1-UPLOAD, is blocked by missing feature NES-01. Code requires a view. The installed adapter rejects uploaded views and requires every byte of an ordinary view to resolve to the same physical PRG offset. CHR 1 has no such alias. This rule applies even to a single instruction. The PRG jump stubs have a valid storage alias and therefore do not supply a counterexample. Further play can establish more executed paths but cannot change this constraint. No other ready lead remains.

For a future supported adapter, match file ranges [BC10,BD33), [BD77,BDCC), [BE01,BE8B) and [BE8B,C00D) to RAM starts $0340, $0370, $03FA and $0370 respectively. These hexadecimal offsets include the header. Verify the later replacement at $BE8B independently. Revalidate and rebuild, carry forward unaffected review, then revisit the changed source and dependent references. The local lead history and toolkit report retain reproduction details.

## Final verification

The [editorial audit](../commentary/editorial-audit.md) incorporated the redirect results and split review units around recovered menu and text boundaries. The [final check](../commentary/audit.json) accepted 158 regions and 441 units, refreshed the reading copy and rebuilt all 65,552 bytes identically. This includes storage references for all three map gaps. No confirmed or suspected toolkit bugs were found. NES-01 is the sole missing feature identified.
