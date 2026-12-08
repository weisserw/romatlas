# Final coordinator handoff — round 4 (manual residual fallback + final acceptance)

Game: DuckTales (NA), mapper 2 (UxROM), 128 KiB PRG, CHR-RAM. input/game.nes unchanged (sha256 c7419d5c…3367).

## Classification
ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).
- Evidence-backed (Observed/Static): 131,086 B. Code 29,401 (Observed 12,033; Static 17,368);
  Data 101,685 (Observed 27,648; Static 74,037).
- **Manual user-directed fallback (separate, not evidence-backed): 2 B** — physical 50466 len 2
  (0xC522-0xC523, bank 3 $8512-$8513), generic Data of unknown meaning, region 529, Manual, conf 0.5.
  Record: analysis/manual-fallback.md. Prior ambiguity and rejection review preserved
  (analysis/handoffs/round-02-redirect.md, lead L-R3-04).
- Therefore the ROM is not claimed fully proven: proven classification is 2 bytes short; the whole-ROM
  map is complete only by the user's explicit fallback.

## Checkpoint and verification
- Map checkpoint round-04-fallback: maps/round-04-fallback.json = maps/current.json = analysis/state.json
  (sha256 8673f67a…50df); map.validate ok; analysis/round-04-fallback-verification.json ok, byte_identical.
- Commentary: round 4 complete (analysis/handoffs/round-04-commentary-final.md); round-3 commentary preserved
  at analysis/round-03/commentary/. source/game.asm sha256 d2f91afa…50cb.
- Final review + strict editorial audit: PASSED (commentary/audit.json; commentary/editorial-audit.md);
  529/529 entries, 895/895 units reviewed; fresh byte-identical verification
  (analysis/round-04-commentary-verification.json); coordinator re-ran audit independently: pass.

## Other
- Gameplay coverage unchanged (analysis/scenarios.json): all lands, boss rooms, ending reached (RAM patches for bosses/ending).
- Open semantic uncertainties: commentary/uncertainties.md (non-blocking).
- Toolkit: TK-001, TK-002 unchanged (analysis/toolkit-issues.md); no new issues.
- archive-options.json updated. No archive, cleanup, deletion, publishing or toolkit edits performed.
