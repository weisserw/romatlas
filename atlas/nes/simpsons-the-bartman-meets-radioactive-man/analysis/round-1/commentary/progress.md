# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 current-source review

Prepared from verified pass-001 and confirmed frozen map and state match the current pair. Reviewed all 1,815 regions. The 1,729 physical units partition the image including 1,393 code units, 145 data, text and image units and 191 unknown notes. No classified ranges are deferred. Editorial acceptance remains pending. See [uncertainties](uncertainties.md) for role limits and redirect questions.

Named the 26,653 instructions' routine, control and memory references in the local ca65 listing. Added mode-specific aliases including scene and effect countdowns, camera and slot fields, audio queue state and per-encounter velocity arrays. Documented the fixed interrupt and mapping protocol, terrain sweeps, projection and actor dispatch, inline records, screen unpacking, scene, level, combat and audio paths. Data notes reuse pass-001 evidence and direct consumer inspection. Plain immediate numbers still express local counts, masks, literal indices, coordinates and partially understood parameters. Stable shared button, sprite, record and mapper constants have symbolic names.

Review locations refer to source/game.asm. A unit can cross adjacent observed/static annotations. Inventory entries remain separate. Local authoring scratch and scripts in this directory are tied to this original pass and may overwrite current work if rerun. Preserve the source and review inventory directly when carrying work forward.

Several coherent rebuilds succeeded. A transient one-byte overflow while editing the transition directory references came from editing the intervening zero-page store. Corrected the two indexed loads and restored the store. Final [verification](../analysis/commentary-001-verification.json) matches input SHA-256 09916defafbf088a0a8f0e6728f869e42e1035d6eb5bc405af96b705ef048536. [Reading copy](reading-after.asm) refreshed, SHA-256 ec0c473311a166b6661282c6fd95a54a7042573fdcc876b7eaa2f773cebaddc5. No toolkit issues found. No final audit performed.
