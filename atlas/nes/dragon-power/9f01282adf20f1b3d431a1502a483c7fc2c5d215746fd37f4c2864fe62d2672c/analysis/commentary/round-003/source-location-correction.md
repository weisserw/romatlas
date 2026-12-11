# Source-location metadata correction

Both commentary.py audit and archive.py editorial_status resolve each source location with local(commentary/source, filename). Locations must therefore be relative to the source root: game.asm:line, not source/game.asm:line. The former metadata incorrectly duplicated the source directory.

Normalized all2102 region/unit references, preserved source content and meaningful line targets, and refreshed data/image unit references to their current region headers. checkpoint.py now emits source-root relative references so future refreshes retain the correct contract. Every referenced file/line was checked against the same root/containment/file/line rules; all2102 pass. No final audit/archive action was run.

Fresh configured byte-identical verification passed and the reading copy was refreshed. Assembly source SHA256 remains81882bd610a4957489c1b839f5006a185c9723994021c64475cd9c79eb504902. This was a commentary metadata error, not a toolkit defect. Scope/review counts and classification are unchanged.
