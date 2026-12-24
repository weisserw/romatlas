# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

Round 1 in progress. Baseline pass-001-reviewed prepared and byte-identical. The explicit routine notes and field dictionaries are in ../analysis/names1.txt and ../analysis/ram1.txt. The local graph helper ../analysis/editor1.py recovers selectors and call sites. The entire source still needs the integrated editing pass and verification. Redirect questions are in uncertainties.md.

## Round 1 current-source handoff

[Source](source/game.asm) and [reading copy](reading-after.asm) cover the complete pass-001-reviewed inventory. All 1,241 scaffold entries have review summaries and locations, including eight unknown spans. The 958 code entries cover 16,995 instructions and 676 named units split at provenance or storage boundaries. There are 216 named data units plus explicit zero-run and uncertainty notes. The 1,173 definitions include CPU addresses, local aliases, masks and selectors. All direct branch and non-immediate address operands are symbolic. No current-source range is deferred. Final editorial acceptance remains pending.

Review used the stored instruction graph, indexed consumers and selector directories. [Routine notes](../analysis/names1.txt), [branch names](../analysis/branches1.txt), [table findings](../analysis/tables1.txt), [field dictionary](../analysis/ram1.txt) and the local editing scripts preserve this work. The edited source and inventory are authoritative. Name and comment placement was assisted by the graph. Some short blocks use their precise state change or selector as their name. The actor roles are mechanical where the character or object is uncertain. Broad sound and graphics data groups still have internal boundaries to recover. No new gameplay or reachability claim.

Notable examples include the bank 10 interrupt audio call, the separate rectangular grid and component-list sprite paths, the four-unit motion scale per pixel, the bank 13 rail and platform branches, and the tile-change delay list at file $1BDDF. The last advances only on a successful queue operation. The two packed drift paths at $A125 use signed nibbles and $88 stops. [Redirect questions](uncertainties.md) keep all nine ambiguous bytes separate from these semantic findings.

Fresh [verification](verification.json) passed with ROM SHA256 1b82b268b713672fcd022cbb41fd64154cdf17ac5e38bb6951ccbeb9d0755d94 and game.asm SHA256 cc22d87441e67dbf094c0dfd044fcd02ad7e914e7579cfe2d0bd82f216c51d20. The reading copy was refreshed immediately afterward, SHA256 2c818c41b9ea81dc4d2212bdaedc4fa41d1ea1607911fed0804ee07b394a09a7. Both phase inputs still match the frozen map and state, SHA256 c0c833117fd8fc0b0baaa25f380caec209ed4ca2802e73cc35864cfd1f677e83. No audit run. No toolkit issues found.

## Final acceptance

[Editorial review](editorial-audit.md) incorporates the redirect encounter evidence and camera field corrections. [Audit](audit.json) passed for 1,241 regions and 1,660 unit records. Final game.asm SHA256 f836127121d2729c40107392f22350a8660489345ce4e78d937c396a4868c261 and reading-after.asm SHA256 c3f3942f30a0817f5081fba01c4fcb43f7843b989f706a595dfe779f9b019ccd supersede the round 1 handoff hashes. No phase-1 map changes.

## Round 1 final editorial recheck · pass-001-reviewed

[Full naming review](editorial-audit.md) replaced 1,902 address-derived names and refreshed references and affected unit records. Five additional aliases distinguish uses of shared RAM. All inventory names resolve to source labels. [Final audit](audit.json) passed for 1,241 regions and 1,660 unit records, with a fresh [byte-identical rebuild](verification.json) and refreshed [reading copy](reading-after.asm). No current-source work is deferred. No structural change or new redirect lead. The existing eight ambiguous spans (nine bytes) and broader audio and graphics interpretation limits remain.

Current SHA256 values supersede the earlier acceptance hashes. Source game.asm is `097d56c0efc321e0d214b0a68519c18d7e34cd3ca70d90f55b0c4bb9f433ba1f`, reading-after.asm is `6310731ea63c2268c099b959cc8dd475cc5cf39e8348023763dd83b97ff496c3`, and the rebuilt ROM matches `1b82b268b713672fcd022cbb41fd64154cdf17ac5e38bb6951ccbeb9d0755d94`.
