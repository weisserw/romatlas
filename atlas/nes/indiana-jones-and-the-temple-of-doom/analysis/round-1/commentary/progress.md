# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 complete for pass-001

The [maintained listing](source/game.asm) covers the full current inventory. The [reading copy](reading-after.asm) was refreshed after [byte-identical verification](verification.json). The input ROM is unchanged and both frozen files match the corresponding pass-001 map and state. Editorial audit remains pending.

Reviewed 1,266 physical ranges, including 23 unresolved ranges with boundary notes. The 1,746 unit records include fragments where provenance or inline data divides a routine. There are 531 named routine entries and major blocks and 19,198 instructions in the classified listing. Labels distinguish branch effects and tested cases. Scratch and indexed fields include movement rollback, cart tracks, animation, voice stacks, OAM and transfer queues. Examples include Room15Header at line 892, RunGameFrame at 3004, UploadFrame at 3574, VictoryTally at 7572, DecodeSequenceCommand at 16800, ResolveMovement at 23400 and ActorTables at 25459.

No classified ranges deferred. The [redirect questions](uncertainties.md) cover the alternate trampoline, object continuation and zero destinations. Tile and song subdivisions, exact equipment and hazard identities, and unused slots remain uncertain. Shapes and relationships derive from static access patterns with existing trace context. No new runtime inputs. No toolkit issues found in [the report](../analysis/toolkit-issues.md).

The local editing helpers and handwritten notes, paths, data, gaps and symbols record how this pass interpreted the frozen layout. They are historical evidence tied to pass-001. Do not run the emitter on a later source tree. Preserve the maintained source and review inventory and carry valid work by physical interval and dependencies.
