# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 001 reviewed limits

All current classified code has mechanical explanations. These uncertainties remain local to the stated claims; they do not invalidate the structural map or postpone current-source readability.

- Stage events: [dispatcher](source/game.asm:3789) uses section base from banked $8038, eight-byte event stride and record byte2 to select the $D5FB handler pointer table, ending in JMP ($22). The current slice bounds do not prove the full event-record or handler-table extent. Position gates in bank4 describe their exact section/group/position/timer conditions; the allocator at $DA18 and enemy identities remain unknown.
- Behavior dispatch: bank8 $9CC8 reads behavior IDs for active slots1..21 and calls through bank-local $9CED. Follow the finite selector/slot contract and coherent handler continuations in redirect; pointers alone do not classify handlers. Existing lead R1-DISPATCH covers physical $11CFA and $1D608. No speculative annotations were added.
- Sound: five16-byte records at $0680..$06CF and their bank6 consumers establish field mechanics. Six-byte commands, compact commands, duration/period and suppression paths are explained. The priority interpretation of header byte0 is tentative; complete command set, control branches and table/stream extents remain unknown. Field+10 has different uses across parser types. Scratch names are local to consumers.
- Object state: shared arrays have descriptive mechanical symbols; behavior IDs, hit/aux state, direction and action bits are reused. The action at $DDF7 is probably a jump, based on its bounded Y motion/camera/terrain handling. Projectile initialization maps equipped sprite values to behaviors $23..$27; original weapon names are not asserted. Fragment names explicitly avoid claiming complete state machines.
- Camera/map: 240-pixel vertical pages, fractional integration,8-pixel update boundaries, map-directory indexing and 16x16 metatile lookup are explained. Exact level-resource extents and gameplay meanings of special tile IDs remain unresolved; unknown bytes are not promoted to tables.
- Ending: [stage completion](source/game.asm:3646) tests RAM $81 before BF, and reaction behavior $1F sets BF. This provides a concrete prerequisite check for R1-ENDING, not a sufficient transition recipe. Prior BF-only failure remains decisive for that unchanged experiment; ending/credits were not reached.
- Generic data: all72 non-code run explanations reuse the exact change/bank-boundary/neighbor inspection in analysis/round-001/uniform-inspection.json. Header and vectors have explicit format notes. A uniform run's consumer, table layout, padding purpose and original generation are not established. Unknown incbins carry explicit physical intervals and unresolved-role notes.

No runtime experiments were needed for this editorial interpretation pass. Source explanations separate exact mechanics, tentative game meaning, bank context and unknown continuations. Final editorial/archive audit remains pending.
