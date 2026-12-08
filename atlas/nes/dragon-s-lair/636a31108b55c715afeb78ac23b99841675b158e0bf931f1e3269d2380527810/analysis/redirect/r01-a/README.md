# Redirect attempt r01-a (round 1)

Input checkpoint: commentary-002 (map sha256 0b578226..., same map as pass-001);
4,414 unknown bytes in 83 ranges (unknown-complement-start.txt, produced by unknowns.py).
Method: static consumer-model walks of the data structures that the classified code reads,
each walk implemented as a small script over input/game.nes (read-only). No map writes.

| Script | Consumer model | Result |
|---|---|---|
| rle_walk.py / .out | VramBlockTable $FF62 + UploadVramBlock RLE (run count at +1/+2) | 16 CHR streams tile end-to-start; L-012 |
| music_walk.py / .out | songs (9x5), patterns (46), instruments (23), envelopes, sfx (33) | all bank-3 music windows covered, data ends $9D26 next to CHR block 7; L-020 |
| level_walk.py | LoadLevel descriptors, 9-byte checkpoints, column lists/strips, attributes | bank 2 strips end at $B979 (CHR block 1 at $B97A); attributes end $B092 (CHR block 5 at $B093); L-019 |
| bg_walk.py | BG-object animation lists, frame tables (4 x 163), frame/hitbox records | L-011 |
| piece_walk.py | actor frame tables (bank 6) -> sprite pieces -> bank-5 bitmaps/tiles, attribute tables $BA27+id*$100, LoadSpriteTiles bank mapping | L-018, L-022 |
| state_walk.py | actor state graph (bank 6) from spawn/pointer roots | ends $BE92 next to LevelMusicTable; L-023 |
| screen_pieces.out | DrawScreenRect tables (28 pieces) | bank 5 $8000-$87AC; L-021 |
| proposals.py / proposals.tsv | disposition of every unknown byte | 4414/4414 assigned |

Runtime: scripts/boss_warps.py (artificial checkpoint warps, see handoff); frames in frames/.
Static walks prove structure, not natural reachability.
