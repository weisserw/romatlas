# Round 1 redirect handoff

Status: complete. Checkpoint `pass-001`, 262160/262160 bytes classified, unknown complement empty. No byte or boundary change is proposed, so **no further disassembly round is justified**. A short commentary follow-up is needed.

- Work: [plan](../redirect/r1-behavior/plan.md), [results](../redirect/r1-behavior/results.md), [comment corrections](../redirect/r1-behavior/comment-corrections.md)
- Records: [leads](../leads.json), [scenarios](../scenarios.json), [gameplay](../gameplay.md)

## Results
"Edited" means seen in the emulator after RAM or register edits. No result comes from unedited play.

| Question | Result | Basis |
|---|---|---|
| L8 warship | Part 1 ignores hits; destroyed parts count again. One part is enough to win | Edited; also with the player's own missiles |
| L8 consequence | With the intended index the warship could not be beaten | Static |
| L3 final encounters | All five defeated, each reaches the next level | Edited |
| Sabotage | Rooms 1 and 5 of 5 cleared by defusing; the ending dialogue starts | Edited; rooms 2-4 skipped |
| Level select | Menu works and starts all seven levels; its branch is never taken | Edited (program counter) |
| L6 eviction | Lowest unflagged slot is replaced, even a live boss part | Edited |
| L7 radar | Changes or loses some player hits | Edited; 1 of 9 lost with the radar counter untouched |
| L2/L5 cheat bits | Quick stop and double score confirmed | Edited, compared runs |
| `enemy_man_state_5`, `dock_gate_state_0`, `build_metasprite` edge | Source claims confirmed | Edited |
| L4 | E:935B-936F are the sprite frames of `no_object` | Static pointer and seen reads |
| L1 | No live reference to the unreferenced routines | Static |

## Commentary follow-up
Seven corrections, all in comment-corrections.md. The main ones: the warship bug and what its counter means, the `no_object` sprite frames (now described as unknown bytes), and the radar writing for free slots too. Existing names `unref_list_ptrs`, `unref_byte_list_a` and `_b` should change.

## Leads
None ready. L2-L3 and L5-L8 are verified, L4 partly, L1 closed as static.

## Rejection review (questions left open)
| Claim | Evidence, and what it rules out | Strongest other reading | Why it stays open |
|---|---|---|---|
| The `_unref` routines are dead | No address word, operand, immediate pair, branch or push-return jump leads to them. This rules out the dispatch methods this game uses | Reached through a pointer built in a way not searched | Absence of a reference does not prove dead code. Their role as code does not depend on it |
| F:E8D2 (5 bytes), 2:DBBF (6), 9:B5A0 (12) are leftovers | No direct reader | Read by an index running past a neighboring table | Classified as data already. No consumer gives them a meaning, and the bytes fit no known record |
| The keep-flag test in `spawn_object` is inverted | The run shows what it does, not what was meant | Bubbles and explosions were kept on purpose | Intent cannot be read from the ROM |
| `irq_surface_split` has no visible effect | Not tested here | Timing aid | No experiment was found that separates the readings |

## Deferred
- Sabotage rooms 2-4: same scripts and bomb types as the two rooms played.
- Natural playthrough: long, and it would not change a statement in the source.
- Effect of the lost hits on the fortresses: the mechanism is shown; it would only give a rate.

## Integrity
ROM, maps, state, commentary and earlier evidence files are unchanged (checksums compared). New logs are only under `redirect/r1-behavior/evidence/`. No toolkit issue was found.
