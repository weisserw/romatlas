# Archive repair

The archive rejected changed non-assembly asset `mapping.json`. The source-tree copy retained the pre-fallback map, omitting region 824 and retaining next_id 824. Its only difference from the frozen generated baseline was the already accepted one-byte Manual fallback and next_id 825. The frozen generated mapping equals both commentary/baseline.json and maps/current.json as JSON.

Backed up the original metadata at analysis/archive-repair-backups/commentary/source/mapping.json, then aligned commentary/source/mapping.json byte-for-byte with commentary/before/mapping.json. This repairs stale source metadata; it does not change classification, annotated assembly, emitted bytes, labels, comments, review credit, frozen baselines or final conclusions. No annotated source was regenerated. All original evidence and historical records remain local. Added this final document to archive-options.json; existing document selections and omissions remain intact.

Reviewed the complete metadata difference and the affected game.asm:10528–10551 and region-824 review entry, including predecessor and successor explanations. They already describe the accepted Manual fallback and preserve its ambiguity. No review metadata changes were needed.

Fresh strict commentary audit passed: ok=true, byte_identical=true, editorial_audit=true, 824 reviewed regions and 1079 reviewed unit records. It rebuilt the source and refreshed the reading copy. Assembly hashes remain game.asm a2d3b3429a36d80548d0494033f91d44e9b0a242595d3938e41243ffa0a6e48b and symbols.inc d682e4d611db4d388ad6fca5c07fcaf540d8d0111b459bbb9895a159e01418b7. Input ROM identity remains b58e7a798304ada6c01098dd790eb3a784fbb49f95eb114e1114cbc3d0161312.

Residual limitations remain those in the final handoff: one user-directed generic Data byte at physical [0x1B2B0,0x1B2B1), PRG13 / CPU $B2A0 under [12,13,14,15], has no proven structural meaning. This repair adds no semantic, reachability, gameplay or hardware compatibility claim. Existing NES-001 remains documented locally. No toolkit edits, downloads, research or real atlas publication were performed.

The requested disposable archive probe returned exit 0 with ok=true, exact_source=true, byte_identical=true and editorial_complete=true; all 824 regions and 1079 unit records were accepted, with no review-status reasons. Exact argv and output are recorded in analysis/archive-repair-probe.json. Only the requested /tmp probe destination is authorized for publication.
