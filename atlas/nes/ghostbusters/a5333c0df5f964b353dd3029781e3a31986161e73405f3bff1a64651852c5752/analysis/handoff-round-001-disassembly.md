# Round001 disassembly handoff — incomplete

Input checkpoint:none. Ran exactly one productive disassembly pass; baseline once.
Output:[pass-001-reviewed verification](pass-001-reviewed-verification.json),
[map](../maps/pass-001-reviewed.json), [source](../generated/pass-001-reviewed/game.asm).
Internal state saved at state.json, supported export maps/current.json. Both validated;
fresh generated assembly rebuild byte-identical. Map hash:
`d54a7104f9c4d0f788b0b69215bc703ec0b32a8e573524a856b67d0c3147bae8`.
ROM hash unchanged; no toolkit edits, publication, archive or deletion.

ROM classification: 99.99% (65546 / 65552 bytes classified; 6 bytes unknown).

19,605 code +13,173 data +32,768 image;53 evidence-annotated regions.
Per-bank counts in [progress](progress.md) and
[final counts](round-001/classification-final-counts.json). PRG1 unknown4,
PRG3 unknown2; all other PRG/CHR/header bytes classified.
Static structure and observed reachability kept separate; whole blocks stay Static.

Verified leads:D001 vector closure(9214 instructions),D002 header/CHR/referenced
and pattern-supported data,D003 audio vectors/handlers,D004 decimal/video/audio
helper contracts,D005 broad progression,D006 independently bounded cartridge-write
loop (corrected provisional11-byte uncertainty). Exact evidence in map and
[investigation](investigation.md). Generic data schemas remain unresolved where
specific extent/format was not proved; non-code role accepted independently.

Gameplay:title/legal and natural city; source-guided artificial road/shop purchase,
ghost capture,Zuul stairs,rooftop Gozer,win animation and ending text. Full recipes,
patches,budgets,failures and durable snapshots in [scenarios](scenarios.json) and
[gameplay](gameplay.md). Representative mechanics exercised, not just screens.
Runtime samples:rooftop1039/capture665 opcode starts,union1514,aggregate_dropped0;
not whole-game execution coverage or natural-win evidence. Broad repeat play no
longer useful for remaining structural question.

Ready D007:physical[9472,9473),[10616,10619),[29459,29460),[29534,29535):
three isolated RTS bytes and JMP-to-return trampoline. Simple opcode/target evidence
has not yet discriminated code/data role. Audit adjacent static contracts/alternate
entries without demanding natural callers. This is ordinary phase handoff, not a
terminal exhaustion claim. Full current-source commentary remains pending.

[Toolkit issues](toolkit-issues.md):one confirmed documentation/API bug NES-001;
NES input silently ignores shared button/pressed fields. Use full buttons arrays.
No blockers. Disk22GiB free;scratch8KiB;cited evidence61MiB retained.
