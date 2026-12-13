# Disassembly03 → current-source commentary

ROM classification: 100.00% (262152 / 262160 bytes classified; 8 bytes unknown).

**Incomplete ROM** despite rounded100.00%;8unknown bytes/five ranges remain. Checkpoint **pass-003** ([byte-identical verification](pass-003-verification.json)); map/state/checkpointSHA256 `669c7b217752a5c43b7ef61cc050ccde83f801bf5064f1a9a3e47e4135662d17`. Configured release binary and input ROM unchanged. Saved [state](state.json), [portable map](../maps/current.json), [generated source](../generated/pass-003/game.asm). Preserve current commentary/source and full history; coordinator owns commentary/redirect, no terminal claim here.

Accepted66000new bytes:8587StaticCode+57409StaticData+4StaticPadding. Redirect02's65994 proposal independently reviewed plus6historicalJSR0000 bytes at440F..4412/5751..5754; [review](disassembly-03/review.md) gives independent current weapon/NMI homologues, exact call-slot boundary and altered-target caveats. No reconstruction of original target or runnable historical program. All591old regions/IDs preserved;760total,29642code/232510noncode;7155Observed/22487Static code. All262152classified bytes annotated. Saved gameplay milestones reused, no new runtime or Observed promotion.

| PRG 8KiB bank | Code | Data | Unknown |
|---|---:|---:|---:|
| 0 | 583 | 7609 | 0 |
| 1 | 7 | 8185 | 0 |
| 2 | 3225 | 4959 | 8 |
| 3 | 1934 | 6258 | 0 |
| 4 | 0 | 8192 | 0 |
| 5 | 1934 | 6258 | 0 |
| 6 | 0 | 8192 | 0 |
| 7 | 1934 | 6258 | 0 |
| 8 | 751 | 7441 | 0 |
| 9 | 7 | 8185 | 0 |
| 10 | 1024 | 7168 | 0 |
| 11 | 0 | 8192 | 0 |
| 12 | 5648 | 2544 | 0 |
| 13 | 3987 | 4205 | 0 |
| 14 | 5409 | 2783 | 0 |
| 15 | 3199 | 4993 | 0 |

Header16Data; CHR0–15 each8192Image/0unknown. [Exact counts](disassembly-03/summary.json), [per-bank](disassembly-03/per-bank-counts.json), [lead outcomes](disassembly-03/lead-counts.json), [additions](disassembly-03/accepted-additions.json). Fresh4128contextual instructions/431runs checked;945full noncode windows regenerated and reviewed. Primary local consumer/control/stack/field/boundary contracts, not decode legality/rebuild/absence of fetch, support acceptance.

Key editorial facts: fixed main/weapon/pause/player switching/waits/story/highscore closure; highscore87mod27 and glyph/Y/X arrays, B1scratch template. Bank8 fiveJMPinterface and initialization/NMI transfers; audio inverse bit20/APU stop/resume. Scene equivalent palette/queue/metatile/animation services across2/3,4/5,6/7. Historical code islands separated from overlays and stale original callees. Copied bootstrap JMP suffixes are stored code, no post-INCFFF2 runtime fetch claim. Data5779..7410 is mixed patterned noncode; do not call whole block graphics. Scene tail blocks share format and differ in exact bytes; do not claim identical full suffixes. Generic noncode retained where schema unknown; specific consumer-bound arrays documented and labeled.

[Residual complement](disassembly-03/unknown-final.json), all half-open physical bank2:
- 45E0..45E2: C616 operand-like16C6 after4E tile run; opcode lost before independent C5D2.
- 4E0E..4E10:20 55 incompleteJSR before05..1B/01..04 tile overlay; next byte may overwrite high operand.
- 4E30..4E31:orphanC3 immediately before historicalJSR8000; possible former operand versus overlay byte.
- 500E..5010:AD12 incompleteLDA before independent tile matrix; highoperand may be overwritten.
- 5324..5325:03 before historicalendingJMP; branch operand versus overlay tail unresolved.

Do not infer these from complement or require original patch contract universally. Next redirect may combine homologous branch displacement/overlay alignment and exact current format constraints to discriminate a narrower role; these are live boundary questions with no terminal rejection review asserted. Whole5010..7410 draft remains rejected by historical islands. All historical observations/rejections retained.

Toolkit: no new toolkit issues found; existingNES-PERIPHERAL-01 missing Zapper input only; no confirmed/suspected bug or blocker ([report](toolkit-issues.md)). No toolkit edits, cleanup/archive/publication/delegation. Scratch224KiB/free25GiB. Existing commentary source SHA1eaf47b62c2d1c47f192cf7676d423e6df6595436f1cf8c429ff05ffa8987dfd preserved; full current-source readability and final editorial gate pending.
