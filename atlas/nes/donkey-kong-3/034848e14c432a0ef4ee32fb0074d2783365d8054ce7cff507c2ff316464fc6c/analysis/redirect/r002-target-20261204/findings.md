# Round 002 target-selection follow-up

Input pass-002; current commentary handoff complete (69 regions/258 units). Unique attempt r002-target-20261204. No map/source/ROM mutation. Checkpoint hashes and extracted primary source: checkpoint.json and source-evidence.txt in this directory. Disk free29GiB; no bulk captures or cleanup.

Accepted corrections retain independent consumer, exact boundary and control/stack proofs in analysis/disassembly-round-002.md. Current source matches both complete Data scopes [3659,3719) and [8731,8736). Reuse earlier complete source/boundary/dispatcher audit and its sound negative results; no new contrary premise warrants rerunning it.

## Zero-player-X behavior

Question: can ordinary play supply X=0 to the no-plants ChooseEnemyTarget route? Missing fact: a complete reachable player position/motion invariant, not table extent or an interrupt entry contract. Retrieved all three direct PlayerObject_X writers: initialization80; grounded horizontal candidate commit after bounds; vertical arc signed-one commit without immediate horizontal check. The latter is gated by failure of CheckPlayerPlatform and direction bits; upward state instead jumps to the motion-cursor path. Targeting selects player only for enemy kinds2..4 with PlantsRemaining=0; ordinary caller E309 uses JSR. At E1FD player X is stored without altering flags before BNE E1F4. Therefore X=0 really permits fallthrough; the current comment is accurate about this conditional mechanism and uncertainty.

Grounded bounds alone cannot prove global nonzero X. Conversely an artificially patched zero-X/PC test merely instantiates the known conditional path and cannot establish natural reachability. No existing natural trace supplies the required condition or a contrary accepted entry. A global player-motion model would answer a reachability question, with no present classification or readability deficit; arbitrary patching or more early gameplay has diminished useful prospects. Preserve uncertainty; do not reinterpret byte40 as an intentional RTI. No new runtime claim or ready structural lead.

## Editorial counterexample R002-L006

ChooseEnemyTarget introductory prose says 'Plant search wraps through five flags'. Primary instructions E1D9 onward search downward from random Y0..4; if a present flag is found, branch E1E5. When decrement underflows, LDY04 sets Z clear; BEQ E1D9 is untaken, so selection falls through with Y4 **without retesting flag4**. This may select absent column4 if the only present plant lies above the starting index but below4. The corrected table note already states LDY04/BEQ mechanics accurately; the summary must match it. Example flags[0,0,1,0,0], initial Y1: checks1 and0, then selects4. This is static reasoning, not an observed natural scenario or a claim that such a game state occurs.

Concrete final-editorial recipe: replace the inaccurate 'wraps through five flags' summary with 'searches downward and falls back to column4 after underflow without retesting its flag'; retain the actual instructions and uncertainty. Verify byte-identical source afterward. No structural map change/disassembly cycle required. Physical search [8681,8693), CPU[E1D9,E1E5), PRG banks[0,1,0,1].

## Remaining avenue disposition

No missing callee/dispatch/bank/pointer or unknown physical interval remains identified. Earlier full current-source audit, known-flag barriers and specific generic-data role inspection remain sound and credited. Actor identities/audio details/sprite names lack an independent discriminating source; current mechanical prose and explicit limitations satisfy readability pending final editorial acceptance. Gameplay checklist retains three arenas, late round and game-over plus supported ending-loop limitation; the zero-X question adds no supported progression shortcut. No whole-source reread or unchanged experiment is warranted. Ready editorial correction goes directly to final acceptance; zero unknown means no terminal-incomplete structural rejection review is needed. Do not claim completed final acceptance from this redirect.
