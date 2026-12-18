# Final handoff: whole-ROM complete

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

- Checkpoint: pass-002-final (maps/pass-002-final.json, map sha256 dae5f35f..., 1740 regions). Rebuild is byte-identical;
  see analysis/pass-002-final-verification.json and commentary/verification.json.
- Commentary: 1740/1740 regions, 505/505 code regions, 1675 units reviewed; final audit passed
  (commentary/editorial-audit.md). Source: commentary/source/game.asm; reading copy: commentary/reading-after.asm.
- Rounds: round 1 (disassembly, commentary, redirect) and round 2 (disassembly, commentary with final audit).
  See the round handoffs in this directory.
- Execution coverage is a separate metric: 17386 of 18763 instruction starts fetched, 16203 of them without RAM
  patches; 25 of 505 code regions were never seen executing and are Code on static evidence.
- Generic data: 11610 bytes of bank-end noise, with no known purpose.

## Terminal decision

The coordinator did not start a third redirect. No byte is unknown, no lead is ready, and the round 1 redirect
reviewed the weakest claims against primary evidence (round-1-redirect.md, section 3). Round 2 changed one fill region
and wording only, so those premises still hold.

## Open, optional

- R1-L6: no on-foot stage was cleared by play, and no whole game was played without the title code.
- UpdateAnvil stores the player's X high byte in the wrong slot: static evidence only, not tested in play.
- SfxStart's noise test rests on static reading. Creature names and a few design reasons are inferences.
  See commentary/uncertainties.md.

Toolkit issues: no toolkit issues found (analysis/toolkit-issues.md).
