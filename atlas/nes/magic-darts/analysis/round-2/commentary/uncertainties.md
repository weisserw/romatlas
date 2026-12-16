# Commentary uncertainties · pass-002

The [source](source/game.asm) keeps four gaps as binary spans. Offsets are physical hex, ends excluded.

- [03E20,03E22) and [03E48,03E4A) follow digit conversion and sprite insertion (lines 8055, 8083). Each contains two extra $60 bytes.
- [0CAFD,0CAFE) and [1CAFD,1CAFE) follow voice reset (lines 14080, 18974). Each contains one extra $60. These are copies of the same layout.

The [previous rejection review](../analysis/redirect/r1-structure/review.md) checked local edges, dispatch constructors and possible alignment. A bare return could also be a separator. An independent layout constraint or calculated entry that distinguishes particular bytes would warrant revisiting this. No new such evidence surfaced in the mask test. Reuse the earlier checks unless the premise changes.

R1-01 resolved the two former nine-byte gaps as incomplete static mask tests at lines 14560 and 19454. The preceding preset returns. Both test outcomes enter DMC parameters consumed by PlaySample. No working exit or selection is established. The apparent debug number and text interfaces also conflict with CPU planning and player setup in this build. The reason this code remains is unknown.

Exact original names, the significance of some animation effects, finer boundaries within packed pictures and audio, and selection of copied services remain uncertain. The eight-byte instrument stride follows the shifts and consecutive fields in LoadInstrument. Separate pointers select volume and pitch envelopes.
