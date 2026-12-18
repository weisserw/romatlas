# Commentary uncertainties · pass 003

Physical offsets include the header. The lower window switches in 16 KiB pairs. Fixed routines have no single lower pair across all callers.

[Pass 003](../analysis/pass3/results.txt) supports PatrolSetupReturn and PauseSetupReturn as static code. As with RecoveryPhaseReturn and JumpToAudioToken, there is no known entry. Check the [gap census](../analysis/redirect/r2-tails/review.md) and [prior reference tests](../analysis/redirect/r1-control/review.md) before reusing these as controls.

* File $012D2–3, CPU $92C2, banks [0,1,14,15], source 1870. The known fall branch bypasses D0 00. Unlike the other zero-distance branches, no preceding test reaches this pair. A separate flag path or a record layout would distinguish branch from data.
* File $05D50, CPU $9D40, banks [2,3,14,15], source 9115. Neither ownership outcome returns the mask unchanged. The analogous supply checks omit the extra byte.
* File $1D580, fixed CPU $D570, banks [?, ?,14,15], source 17110. The decimal result is complete. The equipment words select later handlers. The three known double returns have separate uses.

For redirect, test whether a shared structural rule for the two singletons survives excluding all inferred returns from the controls. Separate one-byte gaps after JMP and RTS and account for the way a branch into a return removes it from the census. The OAM layout beginning with $60 at $D140 in the fixed bank is longer than one byte. It only rules out relying on adjacency alone.

## Semantic limits

Actor names describe motion, slot ownership and observed effects. Most types have no independent character identification. Supply numbering is by counter order. Several overlapping zero-page and object fields carry different roles in room, player, audio and menu code. Mode-specific aliases preserve those identities where the role is clear. The names do not establish that every statically supported dispatch choice occurs in natural play.

Pattern lists specify source pair, transfer order and decoded length. Shared streams take their names from the first referring list. Exact pictorial content, map and audio subdivisions, all theme names, and the purpose of the three bytes between room exit paths remain open. Generic data notes use the reference and boundary checks in analysis/pass1/annotate.py and gapcheck.py. No new structural role was assigned by commentary.
