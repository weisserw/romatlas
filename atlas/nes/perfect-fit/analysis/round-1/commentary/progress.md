# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 • pass-001 • current source reviewed

Prepared from the verified map and state. Reviewed 4,418 instructions, all data and the two unknown boundaries. All 235 scaffold entries have source locations and 335 reviewed unit records including fragments across provenance boundaries. No deferred readability ranges. Editorial audit remains pending.

[Assembly](source/game.asm) names the fixed PRG paths, hardware, RAM arrays and fields, command and button constants, branch targets and data references. PuzzleNmi explains the sprite-zero bank split, ChooseMissingPieces tracks rejection of duplicates, and InsertScore keeps three parallel arrays in rank order. The action, script, screen, help and interrupt directories now use symbolic pointers. [Limitations and redirect questions](uncertainties.md) include the two isolated return-like bytes and unresolved data details.

[Fresh verification](../analysis/r1/commentary-verify.json) rebuilt all 65,552 bytes identically. Refreshed [reading copy](reading-after.asm). Local [editing inputs](../analysis/r1/build.py) describe this baseline only. Reassess dependencies before carrying edits forward. No toolkit, map or state edits.

## Round 1 • final editorial acceptance

Compared the unchanged frozen map and state to pass-001. Checked the complete 65,552-byte inventory for contiguous unit coverage and verified that every named unit has a source definition. Checked for residual numeric memory operands. Reviewed script stack overlap, descriptor and score boundaries, both isolated bytes and the redirect disposition. [Targeted edits](../analysis/r1/editorial.py) align menu difficulty, font, sound and sprite-hit operands with their constants, clarify cursor fields and explain palette reuse. Source line locations stayed stable.

[Final audit](audit.json) passed with 235 reviewed regions and 335 unit records. The fresh rebuild matched the original SHA-256 and the [reading copy](reading-after.asm) was refreshed. The [two unknowns](uncertainties.md) remain outside classification. This completes editorial acceptance only.
