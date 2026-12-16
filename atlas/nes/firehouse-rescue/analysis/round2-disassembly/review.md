# Round 2 independent disassembly review

Accepted all 47 proposals, 771 unique bytes (347 Code,424 Data), Static only in
fixed PRG context [0,1,2,3]. No new observed or natural-reachability assertion.
Decisive primary evidence: redirect/r1-static-contracts-20261210/unknown-decodes.txt,
targeted-decodes.txt, individual entry decodes, accepted-instructions.json,
references-to-unknown.json, audio-graph.json and current accepted commentary source.
Fresh code decodes and map annotation responses retained here.

R1-L001:503 bytes accepted. Indexed pointer reads plus coherent shared entry
contracts justify the seven-word modulation slice, not a complete selector domain.
Duty index AND7 and timer masks7/15 independently bound waveform extents; PHP/PLP
and carry-dependent branches match all entries. DCA5 saturates the low nibble and
tail-calls the established timer contract; absence of a caller does not falsify it.
Effect wrappers provide three IDs and 8-byte descriptor stride; E121 uses channel
X and APU register offset Y and returns. Parser/graph review confirms four track
lists, finite sequences and every pattern terminator and FF command. Envelope
limits5/9 bound both arrays. Pointers alone were not the acceptance criterion.
E256 is stored once as pattern terminator and tempo0; noise descriptor aliases
remain overlapping consumer views, not a fabricated disjoint array.

DC26 linear view includes BIT atDC28; DC29 independently starts LDY2. Map preserves
canonical complete code region and documents both views in evidence/comment.
Checkpoint source emits byte2C then named LDY2, retaining both entries exactly;
post-edit verification byte_identical=true. No unsupported overlapping-map API.

R1-L002:111 bytes accepted. Primary bytes confirm both helpers write all four OAM
fields with stride4 and capacity comparisons; ascending helper stores0425 exactly.
Visibility bit7 clear agrees with accepted object ordering. Controller latch0483,
selector31 and EngineFlags27 are independently consumed by scene engine. Complete
register/scratch/return contracts support code despite unresolved callers.

R1-L003:157 bytes accepted. Stubs target established reset/NMI routines; clear
helper terminates at pointer high08; render-flag helpers agree with NMI mirror;
page-mask branch paths preserve A and rejoin accepted renderer. Indexed-add helper
has coherent carry/return contract. StageVariant&3 proves four low/high map offsets;
bus-conflict bytes have direct read/write consumer. Raster five-byte prefix ends
at known code; index5 may overlap opcode and no complete five-index domain claimed.
Generic95BD..95CD and DB4B..DB61 have repeated runs/identity sequence, inspected
neighbors and references, no coherent competing code contract. C105..C109 has
paired00/high20,24 data between returns/reset entry; apparent BRK/JSR2400 targets
PPU space. Accept generic data only; no invented nametable semantics.

Residual physical3331..3334 (CPU8CF3 LSR04A0),17014..17015(C266 RTS),17135..17136
(C2DF RTS) remain unknown. Legal instructions alone lack independent RAM/entry
contracts; do not infer data from missing execution. This is an easy-gain handoff,
not terminal exhaustion. Redirect should reassess these precise claims and competing
interpretations under evidence-policy.md using newly accepted context.

Gameplay evidence reused: prior representative levels1..4, rescue and rank/timeout,
including documented artificial transitions; no changed route or new discriminating
experiment justified unchanged repetition. Frozen commentary/source retained.
No new toolkit issues; TK-001 remains documented in ../toolkit-issues.md.

An initial annotation call omitted required id then used a nonzero new id; both
rejected without persisted mutation. Correct new-region id0 and code-only execution
views used. An unchanged checkpoint round2-disassembly-handoff was inadvertently
created before successful annotation; preserved as superseded baseline. Authoritative
checkpoint: round2-disassembly-reviewed-handoff.
