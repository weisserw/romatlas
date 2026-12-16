# Disassembly round001 handoff

Status: single disassembly pass finished; ROM incomplete; nonterminal.

ROM classification: 77.46% (304607 / 393232 bytes classified; 88625 bytes unknown).

Scope: initial baseline, normal startup/level1; artificial MISTY/BIRD shortcuts visited levels2/3 and sampled combat, final-level movement/building entry attempt. Boss/ending and inventory not successfully visited. Exact routes/patches, snapshots and outcomes in [scenarios.json](scenarios.json) and [gameplay.md](gameplay.md).

Counts:16,012 code;288,595 data/image/header;1,747 regions all with evidence;20 labels. 463 unknown intervals. Per-bank counts and provenance in [progress.md](progress.md), exact complement in [round-001/unknown-complement.json](round-001/unknown-complement.json). Execution separately:4,683 distinct physical opcode starts; no natural reachability claim for edited scenarios.

Checkpoint: [maps/pass-001.json](../maps/pass-001.json), [generated/pass-001](../generated/pass-001/), [verification](pass-001-verification.json). Internal state saved; map validation and byte-identical ca65/ld65 verification passed; ROM hash unchanged. Current source requires full commentary/readability review.

Leads: password edits verified;91 direct-call root contexts added1,607 Static code bytes; PCM DAC consumer and five-byte record banks support major data classification. Inspect [leads.json](leads.json) and [investigation.md](investigation.md). Redirect frontier: stage$0526 completion task$e57e, scheduler stack/room transition contract for final boss/ending; residual scripts/record banks and inline scheduler parameters. Do not blanket-linearize JSR$fd9e/$fdae/$f8cc payloads. No terminal rejection review required for this productive handoff.

Toolkit: [toolkit-issues.md](toolkit-issues.md), one confirmed docs/input-validation issue NES-001, no blockers. No toolkit edits, no cleanup, no publication/archive. All evidence remains local. Live server will be closed after handoff; durable snapshots require import in fresh session.
