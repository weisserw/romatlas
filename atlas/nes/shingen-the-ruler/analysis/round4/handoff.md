## Round 4 disassembly · pass-004 · complete under the user exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The authorized map includes two Manual Data bytes. Under the original evidence-only criterion, structural classification remains incomplete.

ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).

Before edits, pass-003, current export and state matched SHA-256 3f52755a292caa3068a1aa93aa47069d2ef813cb5d298f46a7c18b3aa0c1f054. Independent physical coverage including the header gave exactly [[217766,1],[247070,1]] in offset,length pairs. The user explicitly authorized these two singletons alone as generic Data with unknown meaning. Applied map.annotate with Manual provenance, confidence 0.5 for ambiguity, no labels or execution views. All 525 original records remain unchanged.

* ID 526 R1-MOVE [0x352A6,0x352A7), PRG 26 $9296 [26,27,30,31]. The jump skips a possible RTS before a separately called setup. A constant remains possible.
* ID 527 R1-BOX [0x3C51E,0x3C51F), PRG 30 $C50E [*,*,30,31]. The preceding RTS and calls to $C50F leave both a NOP and a spacer plausible.

[Prior review](../redirect/r3/handoff.md) and [lead outcomes](../leads.json) stand. R1-MOVE and R1-BOX remain unresolved structurally, R1-SUPPORT remains blocked. No ready leads, new research, gameplay, execution or reachability claims. Prior 2,854 traced instruction starts unchanged. Evidence covers 59,682 Code (59,584 Static and 98 Observed), 202,460 Static Data including header and 16 Static Text. The Manual entries add no evidence. [Bank counts](../round4/counts.md) show PRG 26 and 30 each gained one mapped byte. All other banks unchanged.

Internal and export validation passed. [Checkpoint](../../maps/pass-004.json), [state](../state.json) and [export](../../maps/current.json) match SHA-256 12083637ceb870dc8c981a56a52015ff5cd5864b6292a7a0a6be2ba45880731b. [Byte-identical rebuild](../pass-004-verification.json) matches unchanged input SHA-256 372f1efe7a27b511ea71c178dbed8dea1eb760d3c1c140342999aa297f7f7a5f. [Toolkit report](../toolkit-issues.md) retains NES-001, no new issues or blockers. Commentary and editorial verification for pass-004 remain separate.
