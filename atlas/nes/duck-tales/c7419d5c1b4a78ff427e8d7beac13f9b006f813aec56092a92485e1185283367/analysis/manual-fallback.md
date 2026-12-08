# Manual fallback record — residual bytes classified by explicit user direction

This is NOT evidence-backed classification. Keep it separate from proven results.

- Date: 2026-12-07 (round 4, batch-only exception).
- Authorization: the user explicitly authorized, for this batch only and only when at most 10
  physical ROM bytes remained unclassified, marking those bytes as generic Data with unknown
  meaning via the supported annotation API with Manual provenance. The user stated this is a
  fallback, not an observed or statically proven data role, and overrides workspace rules
  requiring further structural proof for these residual bytes only.
- Verified complement before annotating (map.load analysis/state.json; analysis.unknown):
  exactly one range — physical offset 50466 (0xC522), length 2 = bank 3 CPU $8512-$8513.
  Bytes $A9 $07 (decode as `lda #$07`). ROM bytes not modified.
- Prior ambiguity (preserved): bytes lie between `jmp SilenceChannel` ending SilenceCurrent and
  the referenced entry ResetNoteEffects ($8514), whose `lda (SndChannelPtr),y` overwrites A
  before it is read. No control-flow, LE-word, RTS-1 or immediate lo/hi-pair reference; never
  executed in any traced scenario; no data pattern. Code vs data remained materially ambiguous.
  Sources: analysis/handoffs/round-02-redirect.md (rejection review),
  analysis/redirect/r02-a/unknown-ledger.json, coordinator check in analysis/progress.md,
  lead L-R3-04 in analysis/leads.json.
- Annotation: map region id 529, offset 50466, length 2, kind Data, provenance Manual,
  confidence 0.5; evidence/comment fields state the fallback and unknown meaning.
  Source label `Bank3_Unk8512` (neutral) with explanatory note in commentary/source/game.asm.
- Checkpoint: round-04-fallback (maps/round-04-fallback.json, map sha256
  8673f67a1f65bea078a7132d88452abb9dad4e7ede9ef158cb5784f26ae150df;
  analysis/round-04-fallback-verification.json ok, byte_identical).
- Accounting: 131,088 / 131,088 bytes classified = 131,086 evidence-backed (Observed/Static)
  + 2 Manual fallback. Proven classification remains 2 bytes short of the whole ROM.
- Reopen trigger: any entry/consumer evidence for $8511-$8513 (lead L-R3-04).
- Offset correction: older notes wrote 0x0D522 or 0x0C512; correct physical range is 0xC522-0xC523.
