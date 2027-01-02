# Round 2 commentary • pass-002-fragments

Current-source review complete. All 717 physical regions and 2,199 unit records reviewed, including all 58,109 code bytes, 105,744 classified non-code bytes and local notes for three unmatched bytes. No classified source deferred. Final editorial acceptance remains pending.

The map and state both changed. Preserved C1 under ../analysis/round-1/commentary before preparing. Compared emitted changes, matched physical range, kind and phase-one evidence including views, rebuilt changed blocks and remapped source locations with ../analysis/c2carry.py. Reviewed the new sound and trailer dependencies against ../analysis/investigation.md. The edited source is authoritative.

Reading-copy checks, with line numbers in source/game.asm

* At 6534 the F3 selector indexes the pairs at 7910, stops DMC, programs the range and restarts playback. At 8190 and 8206 the configured spans explain the leading and trailing zeros. At 7162–7201 the ordinary timer path may suppress a high-byte write while the detached exit skips both writes and still updates the shadow.
* At 24369–24414 the partial operand, frame-counter suffix, repeated stores and interrupt stubs have distinct entry requirements. G2 needs a service return frame where G3 enters startup. The standalone returns at 19365, 20611 and 21288 lack known selectors.
* Rechecked longer paths including 23841 (stage header and board selection), 8302 (moved the sprite half marker), 1943 and 9047 (neighbor tests and block versus running tile lookup). Applied matching edits in every copy.

Fresh verify returned byte_identical true for 163,856 bytes. See ../analysis/c2-verified.json for hashes. Refreshed reading-after.asm. No final audit run.

## Final acceptance • pass-002-fragments

[Editorial review](editorial-audit.md) and [audit](audit.json) complete. All 717 regions and 2,199 unit records reviewed, byte-identical verification passed and reading-after.asm refreshed. Three bytes remain unknown in the classification map.
