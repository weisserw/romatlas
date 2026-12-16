# Commentary round 002 handoff

Full current-source readability completed against **pass-002-final**, map/state **eb3fb20b6571114fea60ebe1d2c1ea7ad48366a3caed1e8e71d050f128d72267**. [Scope and hashes](commentary-round-002/scope.json), [fresh byte-identical verification](commentary-round-002/final-verification.json), maintained source in ../commentary/source/ and refreshed ../commentary/reading-after.asm. Final editorial audit remains pending; no audit invoked.

Reviewed all**856 inventory entries /845 units**:743 Code(35,153 bytes),96 Data(82,619),14 Image(144,384),3 Unknown(4). No current-source readability gaps or deferred ranges.647 unchanged classified blocks carried by exact physical identity;145 new scene/engine code blocks and61 Data blocks reviewed, plus honest Unknown notes. Prior all26-file manifest verified; both prior-commentary-pass-001-final and original-commentary-pass-001-final trees remain preserved in round-002/.

Source explains car object/group/contact/projectile handlers, river scripts/steering/formations, foot spawn/enemy/projectile motion, presentation/menu/timelines, effect/pitch/text handlers and remaining engine routines. Shared and scene-local RAM/field names,757 new control aliases (with field/action refinement),72 new scene fields and65 table aliases connect callers, consumers and data. Physical labels and CPU aliases are distinct. Car timer/link and speed/floor fields were corrected from new uses. Prefixes remain car0/1, river/Statue2/3, foot/museum4/5, presentation6/7.

Specific corrections: paired28-word presentation initialization/update directories; effect stub range0..13; ADA5 has six words endingADB1; ED70 is glyph Data; all34 BIT-skipped immediate views locally documented. B431/B440 unwinds with PLA;PLA;RTS: stored timeline bodies and skipped B434 sprite-zero wait have independent descriptions without returning fallthrough or claimed natural selection.

Unresolved game meanings, full generic data schemas, original quantization/sample provenance and natural handler/credits selection are documented in ../commentary/uncertainties.md. These do not conceal pending readability. Four RTS bytes at42070+1,42761+2,115392+1 remain Unknown; no classification changed. **262156/262160** classified, rounded100.00% remains incomplete. Source readability, structural completion and final editorial/archive acceptance remain separate.

No toolkit/ROM edits, cleanup/deletion, archive or publication. Free disk22GiB; all assets/evidence remain local. Next phase is coordinator-selected; this worker does not mark goal/ROM complete.
