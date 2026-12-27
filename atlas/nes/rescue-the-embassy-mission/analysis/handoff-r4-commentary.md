# Handoff: round 4, commentary and final audit (pass-004)

Status: finished. The final editorial audit passed. Scope was one changed byte plus a check of the whole file. The source was not reread in full, and no gameplay or redirect research was done.

## Checkpoint

- **Map:** maps/pass-004.json = maps/current.json = analysis/state.json, SHA-256 46b00dd458d477900cb70f7768408eb593d7ec2e0c42daaf6cc14292db77bf55.
- **ROM:** unchanged, SHA-256 e98ea1d48330bdc6f57c6f5ff15fd34d38f25c125397eb3eab28fed34742ae5d.
- **Previous commentary:** analysis/round-3/commentary/ (26 files) and analysis/round-3/tools-commentary/ (20 files), copied and checked by hash before the new baseline was prepared.

| File in commentary/ | SHA-256 |
| --- | --- |
| source/game.asm | eb7ab567ba33ec137a38de3cc29b80f89dd9583b749cfe7c5d774f21cdb51f34 |
| reading-after.asm | 618e69c88a28539b8351e2599824e3ed83d07f5cf3c1ba38ca00b9c8195ff7e7 |
| review.json | 5898a15af2655b69d2d395e82163a7357cae2ec8a0b3f08245929bba220b0094 |

## Changed

- **Source:** 5 lines removed and 7 added against round 3, all at the byte below. Its kind line and header are new, and it is written as `.byte $60` instead of an `.incbin`. The name `UnresolvedByteAfterUnpack` stays: it gives the position and claims no role.
- **Review records:** the record of this byte is new. The other 2100 regions and all 640 code units kept their range, name and summary; only line numbers moved.
- **Tools:** tools/commentary/build.py accepts a region without a label, and review.py finds this byte although its kind is no longer Unknown.
- **Notes:** commentary/uncertainties.md and commentary/progress.md.

## Fallback record (not a proven classification)

- **Range:** file offset 115429, length 1 (0x1C2E5, bank 7 CPU $C2D5, value $60).
- **Basis:** generic Data by the user's explicit authorization for this byte only.
- **Meaning:** unknown. It could be a leftover RTS or a stray data byte; nothing was found that refers to it.
- **Counts:** 262159 of 262160 bytes are evidence-backed, 1 byte is classified by fallback, 0 bytes are unknown.
- **Reviews:** analysis/redirect/r1-a1/unknown-byte-review.md and analysis/redirect/r3-a1/unknown-byte-review-r3.md.

## Results

- `audit`: ok, byte identical, 2101 regions, 640 units, editorial_audit true (commentary/audit.json).
- `verify`: ok, byte identical (commentary/verification.json).
- **Mechanical checks:** no address-like, duplicate or undefined names, no raw address operands, no placeholder text and no missing headers. All 2741 review records match their source line and header. Apart from line numbers and the kind of this byte, the results equal those for round 3.
- **Archive recipe, in memory only:** it accepts the source and gives it back exactly, and the result rebuilds byte identical. `archive()` was not run.

## Limits

- The reading credit for the rest of the source comes from the round 3 audit (analysis/handoff-final-audit.md).
- Open meanings are in commentary/uncertainties.md. No claim is made about full hardware or game compatibility.

## For the coordinator

archive-options.json still needs analysis/handoff-r4-disassembly.md and this file as documents, and the five Markdown files in analysis/round-3/commentary/ as omitted documents.
