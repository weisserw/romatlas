# Commentary uncertainties · pass-003

The [manual decision](../analysis/manual-fallback.md) assigns generic Data to six bytes by convention. Their meaning remains unknown. The [source](source/game.asm) keeps them as unlabeled binary spans with no execution views. Physical offsets below are hexadecimal with exclusive ends.

- [03E20,03E22) and [03E48,03E4A) follow digit conversion and sprite insertion (lines 8055, 8083). Each contains two extra $60 bytes.
- [0CAFD,0CAFE) and [1CAFD,1CAFE) follow voice reset (lines 14080, 18974). Each contains one extra $60. These are copies of the same layout.

The [earlier review](../analysis/redirect/r1-structure/review.md) checked local edges, dispatch constructors and alignment. The [follow-up](../analysis/redirect/r2-delta/review.md) also checked alternate-bank continuations. Each preceding routine already returns. No separate entry or separator convention is established.

R1-01 resolved the two former nine-byte gaps as incomplete static mask tests at lines 14560 and 19454. The preceding preset returns. Both test outcomes enter DMC parameters consumed by PlaySample. No working exit or selection is established. The apparent debug number and text interfaces also conflict with CPU planning and player setup in this build. The reason this code remains is unknown.

Exact original names, the significance of some animation effects, finer boundaries within packed pictures and audio, and selection of copied services remain uncertain. The eight-byte instrument stride follows the shifts and consecutive fields in LoadInstrument. Separate pointers select volume and pitch envelopes.
