# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Pass-002 commentary handoff

Preserved the complete [first pass](../analysis/round-1/commentary/progress.md) before preparing the changed baseline. Both current map and state match the new frozen inputs. Rechecked prior classified physical boundaries, views and evidence. Adapted the local first-pass annotations to the current instruction graph and reviewed changed data against [consumer offsets](../analysis/redirect/r1/residual.txt), register use and dispatch contracts. Of 3,559 earlier segments, 3,432 retained names and 3,424 retained summaries at identical starts. Changes include split entry points, references and derived names. The local edit scripts are historical working material and must not be run over maintained source.

[Source](source/game.asm) and [reading copy](reading-after.asm) cover all 23,333 instructions (51,724 bytes), 79,293 data bytes, 53 padding bytes, 16 text bytes and 131,072 CHR bytes. Both unclassified bytes have boundary notes. The [inventory check](../analysis/checkreview2.py) found contiguous coverage, summaries and in-range links for 2,232 scaffold entries and 4,178 unit segments across 37,031 source lines. No classified ranges deferred. Final editorial audit pending.

Added symbolic split destinations, [track command words](source/game.asm#L26977), the [IRQ directory and lists](source/game.asm#L33083) and the [biased actor-kind lookup](source/game.asm#L34691). Explained [phase reflection](source/game.asm#L5382), [voice multiplication](source/game.asm#L26786) and [page flags](source/game.asm#L36186). Replaced carry templates around signed arithmetic, separated raster intervals from bank selections and resolved switched calls with established pairs. An intermediate edit assigned unrelated data aliases through large offsets. Rebound references by containing physical interval and checked the deliberate biases separately. Repaired stale wrapper references after renaming and rebuilt. Short cases still use mechanically derived effect and condition descriptions, with ordinals on repeated paths. Internal field boundaries, game identities and the two residual bytes remain qualified in [uncertainties](uncertainties.md).

Fresh commentary.py verify passed byte-identically. ROM SHA-256 17ff0f30e6e6023995cae1f8a2c67d22fe680f65d37f2724dbb55116d8516bca. Source SHA-256 6fc4551dd0cc3769a2d0990fcdafb0f190a08a63ba45ee5ee1437fd7d81d0e6c. commentary.py read refreshed the reading copy. Disk free 22 GiB, scratch 196 KiB. No toolkit or map changes.

## Final editorial handoff

[Editorial findings](editorial-audit.md) and [audit result](audit.json). Targeted checks and corrections complete across the pass-002 inventory. The edited source has 37,091 lines. Final commentary.py audit passed for 2,232 regions and 4,178 unit segments, rebuilt byte-identically and refreshed the reading copy. Source SHA-256 8c7a3487ab4066d25cfc9a8ca633046d2ab05512aa53c5536c96ac41a40f1098. ROM SHA-256 remains 17ff0f30e6e6023995cae1f8a2c67d22fe680f65d37f2724dbb55116d8516bca. Structural classification remains incomplete at two isolated bytes. No deferred classified source.
