# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Pass 001, round 1 complete for current source

Prepared once against map and state SHA-256 005540cec9e45d54187c0612c508b54c6033706104c2794bc1bc9bee331477a7. Reviewed 818 code entries (22,057 bytes), 156 data, image, text and padding entries (455,848 bytes), and 268 unknown spans (46,399 bytes). No classified intervals deferred. The inventory preserves all 1,242 entries and 1,485 unit records including portions of routines crossing provenance boundaries. Editorial audit remains pending.

The buildable listing includes CPU-window and mapper symbols, mode-specific RAM overlays, local control-flow labels, branch effects, table formats and uncertainty notes. The second reading checked the path from the scene directory to palette staging, row expansion to attribute writes, signed request paths and voice sequence decoding. Corrected the flag explanation after STX in the delta and repeat loops, separated temporary roles, and named the specific switched interface calls in NMI. See [reading copy](reading-after.asm) lines 3120–3175 for save validation, 6329–6520 for effect movement, 12351–12440 for NMI program selection, 14095–14690 for compressed rows and attributes, 16966–17034 for scene dispatch and 19533 onward for voice events.

The initial source batch, reading repairs and handoff rebuilt byte-identically. [Final verification](../analysis/commentary-1-verification.json) reports ROM SHA-256 2f13832fb970600412863df1fa414e85a70c0cedf40986a4e788e9160e39e705. Refreshed reading-after.asm immediately afterward. See [uncertainties](uncertainties.md). No classification changes.

The pass-specific local authoring materials are analysis/gloss1.py, notes1, names1 and render1.py. Notes are indexed by physical PRG bank and CPU address, with the instruction's physical offset resolved against the frozen assembly. Later entries refine earlier notes. These scripts represent this baseline only. For later passes preserve the entire commentary directory, compare physical instruction bytes, boundaries and mapping dependencies, and port the reviewed names and notes where still applicable. Do not use the old renderer unmodified against a changed scaffold.
