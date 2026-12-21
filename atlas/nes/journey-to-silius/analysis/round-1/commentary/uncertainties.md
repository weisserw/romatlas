# Questions for redirect

Physical file intervals include the header. The upper PRG pair is 14/15. The following bytes remain unclassified.

* [10ABA–10ABB](source/game.asm#L5556), banks 8/9 at $8AAA. The cancellation path jumps to shared cinema cleanup. Check for another saved continuation immediately before the private fade helper.
* [1866A–1866B](source/game.asm#L8950), banks 12/13 at $865A. The preceding shot allocator has a common return for both outcomes. Check alternate callers of the mirrored-speed helper or a skipped fallback.
* [1A68C–1A68D](source/game.asm#L13922), banks 12/13 at $A67C. The six stage words point past this possible return or to other routines. Check for a separate disabled-stage return convention. The inline dispatcher consumes the return pointer.
* [1A9C8–1A9CA](source/game.asm#L14452), banks 12/13 at $A9B8. The first of two possible step increments is bypassed. The four dispatch words select $AA11, $AA73, $AAAD and $AAB3. Landing jumps to $A9BA with a pose on the stack. An alternative path through $A9B8 needs to account for the [later pull](source/game.asm#L14507) and the two-step change. Inspect alternate entries and consistent state contracts rather than relying on adjacency alone.
* [1AEC7–1AEC8](source/game.asm#L15260), banks 12/13 at $AEB7. The four rolling-boss words start outside this gap. Check for an independent return convention shared by the adjacent timed pattern tables.

Other limits include the exact meaning of the RAM extension call in the sprite track, unused audio command pairs, individual tracks and CHR tile assignments, and the original names of object types. Object and encounter names describe movement and interactions. Stage, layout and sound data were checked against direct indexed reads, the counted and terminated formats, phase-one duplication evidence and neighboring dispatch boundaries. No additional structural coverage follows from a convenient role name. The bank switch arguments are 16 KiB selections. No observation of all possible combinations is implied.
