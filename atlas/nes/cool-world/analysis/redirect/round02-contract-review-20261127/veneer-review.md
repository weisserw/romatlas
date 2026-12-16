# Corrected local transfer-cluster inference

Candidate: physical $1EBCB..$1EBCE and $1EBD1..$1EBD4, 3 bytes each; CPU $EBBB/$EBC1, effective [unknown,unknown,14,15]. Static code, six proposed bytes; actual entry and natural use unresolved.

The prior residual review groups these with isolated opcodes and says no common called-neighbor interface identifies either island. Current primary bytes and commented-source neighborhoods show a narrower alternative: the twelve bytes $1EBCB..$1EBD7 form four consecutive absolute JMP veneers, interrupted only by existing classification metadata, not ROM bytes:

| Physical | CPU | Bytes | Target role | Current evidence |
| --- | --- | --- | --- | --- |
| 1EBCB | EBBB | 4C BA F1 | shared player animation selection | candidate |
| 1EBCE | EBBE | 4C 82 EE | down/action stage shared exit | Observed map177 |
| 1EBD1 | EBC1 | 4C BC EC | downward exit-record continuation | candidate |
| 1EBD4 | EBC4 | 4C 68 EC | downward tile-interaction continuation | Static map745, incoming branches |

The preceding established record-loop backedge at CPU EBB8 ends at EBBB; the independently observed EBC7 controller-down test bounds the other end. Four three-byte stride entries preserve the same fixed-bank player update calling context and tail-transfer without stack or mapper effects. Two known interleaved local branch destinations anchor this as a transfer cluster; independently known target bodies provide typed continuation contracts. This is stronger than legal decoding plus one target and parallels the accepted seven-entry audio veneer interface (several entries already called, remaining entries independently coherent).

The claim is local code fragments/transfer veneers, not an indexed dispatch table, public API, original source object layout or natural reachability. There is no encoded entry count asserted. The first boundary follows the known loop endpoint and the last is the known EBC7 entry; a longer homogeneous run includes the preceding loop JMP, which remains established code and changes neither candidate role nor exact instruction lengths. Thus ambiguity over a historical interface's starting label does not change these two instruction boundaries.

Strongest competitor: two three-byte literal/data islands fortuitously inserted between typed local JMP entries with destinations in the same player-stage chain. That interpretation explains neither the intact interleaved three-byte transfer stride nor common fixed-bank continuation domain as economically as code. The combination supports a Static proposal for independent disassembly review. No runtime PC injection or invented caller is needed. Prior direct-edge audit with incoming=[] remains correct and only rules out that proof route.

Do not propagate this proposal to every JMP: 1E5F3 is only JMP-to-next after respawn data; 1E859 contains a two-entry pair whose common called-neighbor interface is not independently anchored; 1EA26 has a single neighboring transfer but lacks an interleaved anchored cluster. Those retain materially weaker evidence. Standalone RTS bytes have no downstream typed instruction body. Object-clear acceptance additionally mutates known object-kind state, so its evidence is not interchangeable with an empty return.

Decisive artifacts: immutable input/game.nes; current maps/current.json regions177/178/745/746; commentary/source/game.asm around ContinueDownwardTileInteraction and HandleDownAndActionInput; prior final-fixed-cfg.json; prior direct-residual-edge-audit.json. Exact bytes/source/incoming constraints saved in veneer-primary.json. No map/classification edit in redirect.
