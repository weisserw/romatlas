# Round 1 commentary

Current-source readability complete against frozen r01-final: 7,479 classified code bytes and 3,705 data/text bytes (11,184 total). All 3,548 full-ROM scaffold entries have boundary/readability records; 3,305 instruction fragments are covered by functional units. Unknown intervals remain unknown and retain exact physical-boundary notes. Final editorial audit remains pending.

200 functional explanations cover bank-2 sound streams/voices, bank-6 object/HUD/player paths, signed 8.8 movement, map collision and camera handshakes, tile/attribute buffers, screen RLE, NMI/input, scene strips and bank-aware metasprites. Descriptive code labels, RAM/table/hardware symbols and OAM/buffer field expressions replace understood numeric operands. Corrected free-slot bounds to 9..4 and documented the two meanings of SpriteCursor. Source is independently maintained; frozen baseline and phase-1 maps are unchanged.

Fresh verification and reading copy refreshed after the final source edits (see verification.json and reading-after.asm). No readability ranges deferred. Remaining uncertainty is documented in uncertainties.md; it does not excuse omitted mechanics. No live tool sessions remain after verification. Final archive/editorial acceptance has not been run.

Toolkit report: existing NES-001 confirmed input-schema mismatch; no new toolkit issues or blockers. No toolkit modifications, input changes, archive, publishing, deletion or cleanup.
