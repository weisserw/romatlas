# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

Round 1 redirect checks in analysis/investigation.md remain open. In particular the reflected strip path skips physical 1E1D4–6 on both exits. Compare the immediate ramps' calls with the delayed variant before assigning a purpose. The three-way loss list and Select latch also leave adjacent return-shaped bytes with no established entry. Shared RAM names describe common uses, especially the live raster layout. Other modes reuse the same bytes.

Redirect lead for physical 0458D–E. In [2,3,14,15], DrawTrackOption at $8537 loads $857D,Y with Y from $03F7. ToggleTrack flips its low bit and cold initialization clears the setting. The values $60 and $88 feed $069A, the X coordinate of cursor two, parallel to the player control columns at $857F. Test Select in options and compare cursor position and indexed reads. This is a strong two-byte data candidate independent of the accidental RTS/DEY interpretation.

In [10,11,14,15] physical 17D57, CPU $BD47, appears to supply the first idle pad value for PlayDemoInput. The initial duration is at $BD48 and Y advances twice before the first $BD45,Y read. Check the zeroed counters and ensuing alternating input/duration bytes. The adjacent $BD46 still lacks a clear contract.

The recording branch accesses CPU $6100–$61A0. Its visible entry forces playback, so the backing storage and any intended way to enter recording remain unsettled. Labels describe the access pattern. Shared scratch names are local interpretations of overlapping RAM, especially during scene changes and drawing. In play, projection merges $0430 with sprite flags, while damage code uses $0570.

Compared data boundaries with direct and indexed references, adjacent table consumers, dispatch words, repeated runs and known CHR selectors. Short gaps and repeated tails without a demonstrated reader retain boundary notes. Tile counts refer to physical 16-byte cells, with no inference that every cell appears onscreen. The identities of some individual actors, sound cues and image fragments remain uncertain. No structural changes were made.
