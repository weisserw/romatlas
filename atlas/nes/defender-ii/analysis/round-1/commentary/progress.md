# Commentary progress

Prepared verified baseline from checkpoint pass-001 (maps/current.json identical to
maps/pass-001.json, sha256 e5f45237...5705). All semantic review entries started pending.

## Round 1 commentary pass (2026-12-02)

Scope: ALL classified source - PRG $C000-$FFFF (code 11311 bytes, data/text/padding),
header and CHR notes. No unknown regions exist.

Method: source/game.asm was produced once from the frozen before/game.asm by the
local annotation applier in tools/ (apply.py + tools/ann/*.txt: equates, labels,
operand overrides, block/inline comments, data labels, .word tables). Operand
symbol substitution only rewrites operands; every batch was rebuilt with ca65/ld65
and compared byte-for-byte. From now on source/game.asm is the maintained source;
tools/ is a record of how it was made (build.sh paths point at a removed /tmp dir).

Result:
- 414 global routine/table/fragment labels (every jsr/jmp target named) and 425 local
  branch labels (365 named by role; 60 mechanical @loopN/@skipN by branch direction).
- 223 RAM/hardware/constant equates; no raw a:/z: numeric memory operands remain
  (scratch, video shadows, camera, joypads, RNG,
  game control, per-player arrays, timers, object pages, sound RAM); object record
  fields as OBJ_* constants used in ldy #field operands and absolute addresses
  (e.g. PlayerShip+OBJ_Y).
- Block comments for every meaningful routine and table; data region $C68D-$C982 split
  into 40 named tables/templates; PPU streams $EA0A-$EF48 split into 9 named streams;
  handler, stream-pointer and vector tables emitted as .word with symbols.
- review.json: all 215 scaffold entries reviewed with summaries/source lines; 447 units
  (352 labelled units + 95 continuation units for execution-split code fragments).
  editorial_audit left pending (final acceptance only).

Names/interpretations changed vs phase-1 notes: $3E is a divider for sound $13, not
lives (lives = $54,x); $EE/$E9/$EB/$EC/$ED are slow timers ticked every 11th frame;
OBJ_STATUS 0-4 is a world sector index ($F4 = free).

Verification: python3 /root/romatlas/scripts/commentary.py verify -> ok, byte_identical
true (commentary/verification.json). Reading copy refreshed (reading-after.asm).

Deferred: none for readability scope. See uncertainties.md for unresolved meanings.
