# Ikari Warriors II: Victory Road

## Pass-004 · coverage under the authorized exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The [current map](../maps/current.json) preserves 931 evidence-backed regions covering 262,153 bytes. These contain 41,120 code bytes, 220,773 data bytes including the header and 260 text bytes. The user explicitly authorized generic Data with Manual provenance for the exact remaining seven physical bytes despite the unresolved code-versus-data question. Their meaning is unknown. Each $60 could encode RTS or occupy spare storage. Confidence is zero and the assignments establish no entry or execution.

Verified decimal file offset and length pairs including the header, in the same order as the historical table below.

`[[12460,1],[204613,1],[208278,1],[247579,1],[248323,1],[249844,1],[255000,1]]`

The [checkpoint verification](pass-004-verification.json) records a byte-identical rebuild. The portable map SHA-256 is cd740e38f47016c66167f2440f923778c7ec665319d8babf01463b3cb8dd939c. See the [per-bank inventory](progress.md) and [structural conclusions](investigation.md). The prior rejection of R2-actor remains in force. All previous gameplay limits still apply.

## Final acceptance

[Strict audit](../commentary/audit.json) passed for 938 entries and 1,826 reviewed unit records. The [editorial review](../commentary/editorial-audit.md) explains the preserved work and the seven changes. Both validators passed. The checkpoint and [commented source](../commentary/source/game.asm) rebuilt byte-for-byte. The [reading copy](../commentary/reading-after.asm) matches the audited revision. No ready leads or pending source reviews remain. The [archive options](../archive-options.json) preserve the manual exception and game profile. No archive or publication was performed.

## Historical record

## Pass-003 · terminal incomplete

ROM classification: 100.00% (262153 / 262160 bytes classified; 7 bytes unknown).

The displayed percentage rounds up. The internal map identifies 41,120 bytes of code and 221,033 bytes of other content including text and the header. The seven remaining single bytes all read $60. The 6502 decodes that value as RTS, but the local evidence also permits spare storage.

Physical offset | CPU address | Surrounding feature
---|---|---
$030AC | $B09C | Score restore and uniform fill
$31F45 | $9F35 | Actor phase comparison and release
$32D96 | $AD86 | Initialization tail
$3C71B | $C70B | Title scroll reset and banner
$3CA03 | $C9F3 | Blank row and scene wrapper
$3CFF4 | $CFE4 | Palette choices and scene transfer
$3E418 | $E408 | Message loop and extended glyph lookup

Physical offsets include the header. The first row uses PRG banks 0 and 1 in the lower window, the next two use 24 and 25, and the last four use fixed banks 30 and 31 independently of the lower window. The [rejection review](redirect/r3/review.md) and [coordinator assessment](progress.md) explain why neither a specific code role nor generic data is established. Reopen on evidence that distinguishes the roles, such as a matching alternate exit with the same conditions or a separately established spacing rule.

## Evidence and handoffs

The [first review](redirect/r1/review.md) led to acceptance of R1-screen and R1-scroll as data, and R1-shot and R1-score as code. The [second review](redirect/r2/review.md) led to acceptance of R2-interlude as code. R2-actor remains rejected. These five accepted inferences are static. The [investigation](investigation.md) preserves the per-bank counts, corrections and reasons. Current commentary supersedes preliminary interpretations in earlier rounds.

The [scenario checklist](scenarios.json) and [gameplay notes](gameplay.md) distinguish natural inputs from RAM-assisted later combat, encounter, shop and ending routes. The combined trace record covers 5,968 ROM instruction starts, including 3,912 seen without edits. Ordinary victory, intermediate stage variants and purchase or challenge outcomes remain unverified.

For pass-003 source review see [commentary progress](round-3/commentary/progress.md), [uncertainties](round-3/commentary/uncertainties.md) and [verification](round-3/commentary/verification.json). The local checkpoint is pass-003. Its portable map SHA-256 is 5fd5727e88edf063294cbfad4516f3039700c350f6df84a19fdea16748fa7f18. Historical evidence links may point to local-only artifacts.

[Editorial findings](round-3/commentary/editorial-audit.md) and [audit](round-3/commentary/audit.json) cover all 938 inventory entries and 1,826 review records. Store and portable map validation passed. The final source and reading copy match the audited revision. The rebuilt image is byte-identical.
