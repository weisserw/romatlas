# Round 3 commentary handoff

Current-source readability complete on pass-003. The frozen map and state match both live exports. Preserved the [whole C2 tree](../analysis/round-2/commentary/). The only generated assembly change was annotation of file byte 80322. [Reconciliation](../analysis/c3/carry.py) checked the image, layout, physical partitions and unchanged region metadata. [Review](review.json) covers 719 entries, 1,247 units, all 12,166 instructions and all data. No deferred ranges or new structural questions. Final editorial acceptance passed. See [review](editorial-audit.md) and [strict audit](audit.json) for the fresh byte-identical verification and refreshed reading copy.

[D3](../analysis/d3/handoff.md) classifies all 262,160 bytes, including one user-authorized Manual Data exception. Its meaning remains unresolved. See [interpretation limits](uncertainties.md) for that byte, the placement alias, unconfirmed entries and resource roles.

## Checks in the [reading copy](reading-after.asm)

* Lines 4424–4502 explain the spawn index, borrow across pages, placement width and inset, flag and tail jump. The return frame at 9868–9885 takes StopActor at 10824 back to RestoreActorContext. The byte at line 4493 has no established use. Lines 1669–1706 keep pair zero's steering bytes separate from pair four's coordinates.
* Lines 11140–11175 follow behavior through biased score lookup to AddScore at 2863. Lines 7790–7885 convert background digits using SpriteDigitZero and StatusZero, append two zeros and resume OAM output after distance division.
* Lines 12464–12564 trace argument widths, fault recovery and the next track cursor. Also clarified slot-based effect records at 5120–5157 and mirrored edge subtraction at 11508–11563. Checked long instruction sequences and numeric aliases across the listing.

[Verification](verification.json) rebuilt byte-identically against acaf5fac5e6859b23b424e97b994723e923d314d6a0efb6912e14f5747f1039f and the reading copy was refreshed. Source SHA-256 087c5cc027d2bdf8b5ed535c90064b632b62efcc7bebaae625d5269d2bbdc642.
