# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 | pass-001 | current-source review complete

Frozen baseline, current map and internal state share SHA-256 9b1ec28111b817780667e8610c3bce736e6165a35222568b9aa2909959889646. The reviewed [source](source/game.asm) and [symbols](source/symbols.inc) cover the header and all eight 16 KiB PRG pages, including 33,680 classified code bytes and 97,403 classified non-code bytes. All 915 inventory rows are reviewed, with 1,400 unit records split at physical scaffold boundaries. Unit intervals were checked for continuity and source locations against the 24,211-line assembly. No current-source ranges are deferred. The five unexplained bytes have boundary notes only. The separate editorial audit remains pending.

The listing names service jumps, direct and synthetic returns, local branches, hardware and RAM operands, indexed fields and key constants. Examples include CheckBossBlasts (line 6278), audio priority dispatch in TickEffects (7583), paired draw and motion tables beginning with DrawActors (9956), ReadPanelPointer (18587) and LoadPatterns (24036). Banked pages keep their mapper context and the fixed window is shared. Word tables use explicit labels and the original target-minus-one convention. The review combines the [initial structural investigation](../analysis/investigation.md) with static consumer, branch and format checks across the listing. The editing scripts and note tables beside this file record this baseline only. Future rounds must carry source changes by physical identity and dependencies, preserving the original review.

The first integrated comparison passed. A later field-alias edit interrupted assembly source generation, leaving an undefined palette-table symbol in an intermediate verification. Correcting the shared script scope and regenerating the matched pair restored the byte-identical result. After final edits the configured toolkit [verification](verification.json) rebuilt and matched all 131,088 bytes, SHA-256 463f9803e82ff60cf4d2a30b8cb59abdf96e13d463f4e36d34353c3befbde5bb. The [reading copy](reading-after.asm) was refreshed. Source hashes match the verification record. Free space at handoff was 21 GiB and existing scratch directories measured 188 KiB and 4 KiB.

Redirect questions and semantic limitations are in [uncertainties](uncertainties.md). Physical $13D9B and $1F691/$1F705/$1F77D/$1F7FD remain unknown. No map, toolkit or input edits.
