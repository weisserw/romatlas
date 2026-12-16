# Round 2 commentary handoff

Current-source readability is complete for `maps/pass-002-final.json`. All 703 Code regions (41,742 bytes), 292 Data regions (89,334 bytes including header) and six Unknown fragments (12 bytes) have reviewed source explanations. All 1001 scaffold entries and 1,650 compact routine/structure units are reviewed; readability gaps: none. This is separate from ROM classification, which remains **99.99% (131076/131088 bytes)**, and terminal editorial acceptance.

Entire pass001 commentary is preserved at `analysis/round-02/commentary-pass001-preserved`. Reused 420 unchanged classified physical regions and valid review credit; completed all 305 new Code/270 new Data regions and corrected affected carried prose/fields. Source examples include mirrored terrain/pose solvers, actor/primary/secondary state machines and signed motion, packed four-channel audio, editor/high-score handling, buffered PPU work, ending text/stage/OAM flow and scoped RAM reuse. Routine/control/data aliases retain physical versus CPU/bank identity.

Concrete refinements: metatile layouts are 4x4 nametable glyph grids, quadrant tables are terrain/action types, and CHR pixel tiles remain separate. Camera effect records stride four/read three fields. The final 64-byte data block is sixteen special-cave sprite records. Source preserves caller capacity, zero-count wraps, inclusive bounds, ending address preincrement and the replay-initializer countdown distinction. Remaining game identities/stream grammars and original quirks are explicit in `commentary/uncertainties.md`; no new structural classification was made.

Fresh byte-identical rebuild: `commentary/verification.json`. Reading copy refreshed: `commentary/reading-after.asm`. Source/review coherence (not terminal audit): `analysis/commentary-round-02/source-coherence.json`, no errors. Final counts/hashes: `analysis/commentary-round-02/final-report.json`. Source SHA256 `887872ba6143c81a92eb40416182dd2a6a39087100a86084c34fc436651d7923`; symbols SHA256 `75aaba6d6a1bb3d51f510c05898587a7a04a1f60dff3f5c0e0db3a5b8d6d74b6`.

Frozen baseline, current map, internal state and checkpoint remain SHA256 `6fda4fa410d81497a9145f6ebf4357067070e25aa60640316393fa41e736354a`; ROM SHA256 remains `14603a1ec59f3ce277194056b7626a755c1c284d9358eb29903a98509331a4ba`.

Residual Unknown ranges are unchanged: [5729,5730), [12737,12740), [13158,13161), [17069,17072), [74366,74367), [114130,114131). Their ambiguity is explained without decoding/classification invention. Use the independent residual evidence linked in `analysis/disassembly/round-02/review.md`; no unchanged gameplay or arbitrary-PC experiment is proposed.

Next: coordinator-owned residual redirect. `editorial_audit` remains pending for terminal acceptance; audit was not run. Toolkit unchanged; all artifacts local. No archive/delete/cleanup/publish action.
