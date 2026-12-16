# Round02 commentary

Current-source readability complete for pass002. Preserved the entire previous commentary at ../analysis/round-02/commentary-before before rebasing. All311 prior routine units and sound source prose were retained; only newly classified spans and concrete changed dependencies were revised. Old evidence remains available there.

Current inventory:6481 scaffold entries,502 meaningful units (311 carried plus164 newly accepted slices and27 semantic objects). Source explains all14504 classified code bytes,79076 data bytes and131072 CHR bytes. All37508 unknown bytes remain unclassified with local boundary/ambiguity notes. Map/state classification remains85.69% (224652/262160), independent of full current-source readability. No classified-source readability gaps remain; original game names and exact visual meanings are still uncertain where stated.

Added actor spawn/motion/command continuations, room/exit and counted-layout formats with12 named layout sets and component arrays, seven screen containers, three bounded scene scripts and opcode ABI, camera-streaming returns and eight reset template contexts. Corrected stale unknown-gap prose and misleading paletteBuffer aliases on CPU-stack accesses. Mapper reset and selected-layout calls explicitly limit entry-context propagation. Specific source operands use existing RAM/routine names and newly established table aliases.

Fresh verification:ok=true,byte_identical=true; source SHA256 703fa301de61c95c581772a6fcb6a0e091728a45ae2ea48ec2b54b487c098743. reading-after.asm refreshed from final source; reading-before.asm now matches frozen pass002 baseline. Physical source walk spans exactly262160 bytes and all current scaffold/source locations were refreshed. Final editorial audit remains pending; no audit/archive/publication was performed. Structural map, toolkit and original ROM are unchanged.

Redirect questions and remaining meanings are in uncertainties.md and ../analysis/handoffs/round02-commentary.md. Source readability is complete; whole-ROM classification and terminal editorial acceptance remain separate.
