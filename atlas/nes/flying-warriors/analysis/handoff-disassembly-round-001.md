# Round 001 disassembly handoff

Outcome: one substantive bounded pass finished; ROM incomplete. Next: full current-source commentary, then redirect. No terminal exhaustion claim.

ROM classification: 46.62% (122229 / 262160 bytes classified; 139931 bytes unknown).

Roles:10246 code,13679 data,98304 image bytes;572 regions, all with structural evidence. Exact per-bank code/data/image/unknown counts: analysis/metrics-round001.json and analysis/progress.md final section. Header16 classified; all16 PRG banks remain partial; CHR pages0–23 graphics complete, mixed pages24–28 unknown, pages29–31 accepted narrative script/generic uniform suffix.

Checkpoint: analysis/state.json; maps/current.json; maps/round-001-disassembly.json; generated/round-001-disassembly; analysis/round-001-disassembly-verification.json. map.validate ok, source rebuild byte-identical. Map SHA25679a51fd9883eac5eced71ead887cbea63e2e9fbeec7c219f4c814cdd5575df2a. Input unchanged. Unknown complement analysis/unknown-round001.json. No code semantic-label/editorial completion claimed.

Evidence scope: inspected reset/NMI/IRQ discovery plus connected direct-JSR callee batches (no assumed return banks); observed startup/menu/keyboard, four patched stages, ending, natural tournament fight. Retained corpus3545 distinct ROM opcode addresses/7300 instruction bytes; natural1468,artificial2978 (overlap);52 RAM roots. Startup summary separately1595 opcodes; durable corpus is a historical lower bound. Observed-provenance code bytes6019; other code statically supported. Zero aggregate trace drops, capacity0 detail intentionally omitted. Scenarios/routes/patches/captures/snapshots indexed in analysis/scenarios.json.

Game: locally identified Flying Warriors USA (1990 title copyright). Broad exploration visited four distinct journey states, city-to-cliffs traversal, kick/jump mechanics and finale dialogue using exact password RAM contract. Natural menu route reached independent tournament ALEX vs BOB and exercised B/right. Boss/command battle and full credits not claimed; actionable transition questions remain.

Correction: historical round-001-interim checkpoint blanket CHR Data annotation was overbroad and superseded. CHR contains RAM programs: unique768-byte source file$39D10–$3A00F matches RAM$0500–$07FF. Accepted keyboard RAM fetches$056A–$0623 and parser contracts saved. Current final map retains only visibly graphic first24 CHR pages plus separately inspected narrative tail; mixed upload bytes remain unknown. Do not reuse the old blanket inference.

Four ready redirect leads (analysis/leads.json):
- R001-UPLOAD-ORIGIN: capture exact loader transfer and distinguish code/table boundaries. Unique match and RAM execution verified; transfer proof still missing.
- R001-BRK-DISPATCH: $F462 IRQ helper reads inline selector/bank and dispatches through CPU$8000 pointer tables. Verify return adjustment/inline extent, bank context and connected handlers. analysis/irq-contract001.json.
- R001-PROGRESSION: proven8xy recipe sets substage$71 and progression$7A etc; test833/842 and source-supported boss transitions. Cave843 long-right route hit platform obstruction.
- R001-MIXED-CHR: inspect pages24–28 pointer/control/program/dictionary structures and classify bounded non-code slices without unnecessary reachability prerequisites.

Toolkit report analysis/toolkit-issues.md: one documented missing feature NES-001, uploaded execution views rejected; zero confirmed/suspected bugs, no pass blocker. Origin-backed RAM code cannot currently be represented in generated NES code views. No toolkit edits authorized or made. No cleanup/archive/publication.
