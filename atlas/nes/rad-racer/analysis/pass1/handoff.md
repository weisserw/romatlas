# Pass 001 → commentary

Verified [checkpoint](../pass-001-verification.json), [source](../../generated/pass-001/game.asm), [internal state](../state.json), [routes](../scenarios.json), [open evidence](../investigation.md). No incoming leads. Three isolated unknown bytes remain at $07811, $1C250, $1C30A. INTRO1 and RET1 need independent review after commentary. Do not round to complete.

Fixed banks 14/15 host main engine via C000, race NMI C0B1, sprite compositor D0A9, audio E42F and reset FE89. Course $E5, attract $E3, car $E8, controller $2E, B counter $34, timer $62, finish $65. Menu and ending pair 10/11, title 8/9. Inspect upload data $1F910–1FB0F at RAM $0600–07FF for raster timing, PPU writes and self-modified operands. See toolkit issue NES-01. Keep RAM and ROM execution distinct. Per-window JSON contains aggregate counts and contextual roots only. Natural and patched branches separately recorded. No need to replay for existing coverage.
