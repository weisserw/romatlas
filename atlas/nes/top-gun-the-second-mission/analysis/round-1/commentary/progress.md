# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

Round 1 active. Fresh verify after fixed pair edits passed (game.asm ba4fdcb14e70406c455bb293b2a73b4477efc0d660862026705b07158bdbac47). Named shared hardware and work storage, IRQ chains, frame logic, queue formats, score, selection and state handlers. Bank wrappers at CPU EA8D–EDEA await destination names. Remaining physical ranges 0–1C00F, 1EA9D–1EDFA, 20010–4000F plus cross-references, final inspection and verification. See analysis/c1 for local annotation records.

Audio pair complete through physical 0400F, including request priority, six logical voices, modulation, loop and return commands and DMC register records. Verified byte identical after resolving two symbol conflicts (game.asm 14a1d94f80a99ccdce4b940ebd7c8264307b0d6d1c033825363ceda5d5773d6d). Remaining header, 04010–1C00F, wrappers, CHR and cross-checks.

Scene pair physical 04010–0800F addressed. Menu, input, scripted animation, packed messages, loadout and carrier routines now labeled. Fresh verify passed (game.asm 68e71c1c714d3f91982b6628e165c37baf60533ad6153d25b66348ba30f4575f). Redirect lead for cursor data in uncertainties.md. Remaining 00000–0000F, 08010–1C00F, 1EA9D–1EDFA, 20010–4000F plus final context and reading checks. Local annotation records in analysis/c1/{0,2,14,ram}. list.py emits compact CPU listing by even bank and optional hex lower/upper CPU bounds. edit.py save validates the last edited snapshot before applying accumulated edits, names and inventory positions. Continue editing annotation records, with final direct source review after the last apply.

Object pair 08010–0C00F complete through destruction and composite OAM updates. Fresh byte identity (game.asm 63ade675021ece3c32332d5cdc7e9eb10d68d2c6a1b61c8eb1148750d57b3880). Added cursor-columns to analysis/leads.json for redirect. Remaining 00000–0000F, 0C010–1C00F, 1EA9D–1EDFA, 20010–4000F and final consistency checks.

Projection pair 0C010–1000F annotated. Split versus full transforms, table products, direction signs, clipping, pose caching and screen masks covered. Verified byte-identical (game.asm 35b432134179c7643ca04142041b7ca181a65e89bc6d8ebebedc197c78820aa2). Remaining header, 10010–1C00F, fixed bank wrappers, CHR and final checks.

Scroll pair 10010–1400F annotated and byte-identical (game.asm a0c81c71558bd15e53f18bed1d0b72692e07d1f60106c2176a82a2ab3d0e004f), including IRQ geometry, signed controller vectors and the ten-edge code. Remaining header, 14010–1C00F, wrappers, CHR and reading checks.

Player and panel pair 14010–1800F verified byte-identical (game.asm 64fc810b35e593444cceeb397001f322723df0f362815821810678e40de774a6), including controls, collision handling, target selection, instruments, messages and demo paths. Added demo-first-pad lead. Remaining header, 18010–1C00F, wrappers, CHR and final reading checks.

## Round 1 current-source review complete

The preceding work lists are resolved. Reviewed from the header through physical $4000F inclusive, all 16 PRG and 16 CHR banks. The 1,709 review entries include 1,702 classified regions and seven unknown spans. There are 2,048 unit records including fragments split at region boundaries. Checked the code inventory against all 57,778 instruction bytes, including entries immediately following unlabeled data. Reviewed long stretches between notes and followed indexed, biased and cross-bank operands through the refreshed listing. The other 204,371 classified bytes include CHR, tables, text, vectors and the header.

Reading locations in reading-after.asm, with source/game.asm lines in parentheses

- 2126 (1134) ParseEvent, stream control and drum selection through sample setup.
- 6648 (5656) GuideLanding, approach timing and scene progression.
- 13347 (12355) RunEncounterScript, time comparison, hold policy, formation allocation and cursor commitment.
- 16876 (15884) TransformSplitPoint and 17483 (16491) MultiplyProjection, coordinate signs, saturation and the two partial products.
- 21449 (20457) StageSplitView and 21565 (20573) ResolveHorizonCorners, locked staging, signed corner arithmetic and dispatch.
- 27672 (26680) PredictDuelPositions, per-axis candidates, separation and conditional commits.
- 31935 (30943) ExpandSpriteFrame, grouped cells, attributes and OAM. 36220 (35228) TryOverlayCell, descriptor bounds and artwork offset.
- 36554 (35562) ApplyPpuQueue, palette budget, address latch and command stream.

Final verify returned byte_identical true. ROM SHA256 ea3eafe036c12c55e452767adea35ec5c3ea29244e7b05e77aa5adaa529edb6b, game.asm 18070d93673253c8ea37bf781ae85582be90619d43d94644fd936adfa25a2fd6, roles.inc 801d161a774603687babed330da27d449d24862fc126c88968f11757c410c823. Refreshed reading-after.asm. Editorial audit remains pending. See uncertainties.md and ../analysis/leads.json for redirect. Preserve this baseline and its local source when the structural map changes.
