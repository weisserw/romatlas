# Round 1 disassembly handoff

## Round 1 — disassembly pass-001 (incomplete)

ROM classification: 63.27% (331727 / 524304 bytes classified; 192577 bytes unknown).

Internal map has 52 annotated regions: 1243 Code bytes, 330484 Data/Image bytes, zero observed execution bytes. Classification and execution coverage are separate. Initial state.json was empty, not a classified baseline. Baseline and pass-001 both rebuilt byte-identically. Current checkpoint: [pass-001](../maps/pass-001.json), [source](../generated/pass-001/game.asm), [verification](pass-001-verification.json), [state](state.json). All retained local.

Validated iNES header and final PRG vectors. Static roots: NMI $F60C, RESET $F500, IRQ $FE9C in physical 8 KiB bank 31, context [null,null,null,31]. Reviewed connected fixed-bank instruction graph, not merely legal decoding: initialization loops, PPU/controller accesses, balanced calls, branches, RTI and synthetic callback stack return. Reset writes $5113..$5117 from five-byte table $F592; last value $FF retains bank 31. Helper caller contracts limit X to 1..3. Cross-window $8000/$C000 and indirect callback bodies remain unresolved; returning callbacks must preserve final-bank context. No natural reachability claimed. Exact loop-bound tables and CHR pattern backing classified. Uniform PRG runs >=32 bytes were inspected against adjacent bytes and rooted graph; generic data only, no fill-purpose claim. See [graph](evidence/pass-001/fixed-graph.txt), [structured graph](evidence/pass-001/fixed-graph.json), [runs](evidence/pass-001/uniform-runs.json), [unknown complement](evidence/pass-001/unknown.json).

Runtime unavailable: emulator.start explicitly rejects mapper 5; emulator.capabilities consequently has no initialized emulator. No inputs, patches, snapshots, traces or gameplay milestones executed. This is not gameplay exhaustion. Broad progression including ending is unavailable through configured debugger. Static work continues downstream; no substitute binary/core, ROM modifications or toolkit edits. [Toolkit report](toolkit-issues.md): one missing feature (MMC5 execution), zero confirmed/suspected bugs; runtime blocker only.

Lead outcomes: initial leads list empty. D001 fixed-vector static graph verified; D002 CHR/header storage verified; D003 repeated PRG generic data verified; D004 runtime blocked. Concrete redirect questions: establish MMC5 PRG mode/reset context and bank table selection to resolve reset JMP $C000 and sound callback JSR $8000; inspect additional fixed-bank routines via supported caller/stack contracts; classify nonuniform PRG gaps using consumers, pointer layouts and repeated formats. These need targeted research rather than speculative roots. $F8FA byte zero is excluded from bank selection table because observed static loop reads only +1..+3. $FEB4 NOP remains unknown; restoration starts $FEB5 from pushed $FEB4 return address.

Verification: map.validate ok; generated ca65/ld65 source byte-identical, SHA-256 b8d6a19a7b69ae214698f1944fff8de12f318b22ca6f64d120e737b599cbd811. Annotation evidence populated for all 52 regions; full current-source commentary pending next phase. No whole-ROM completion claim. Disk at handoff: 24 GiB free; reusable scratch 20 KiB, no bulk disposable captures. No historical records deleted.


Full per-bank counts are in [progress](progress.md); machine counts [here](evidence/pass-001/counts.json).

CHR boundary/tile spot-check: [local planar samples](evidence/pass-001/chr-samples.json), seven positions across section, exact 16384-tile extent; leading blank and punctuation-like 8x8 patterns support image role. No original art assets shared.
