# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 — pass-001 current-source review complete

Started from the newly prepared, verified frozen baseline. No previous commentary or incoming lead IDs. [Source](source/game.asm), [reading copy](reading-after.asm), [inventory](review.json), [uncertainties and redirect questions](uncertainties.md). The source and its image stay local. The map and store are unchanged with SHA-256 bf54282c2dc28a1111f870528fa6a802ab4f68e209159f54eda73f65dd312894.

Reviewed the full [00000,40010) file. The 1,118 scaffold entries now include 2,070 physical review units, splitting routines at region boundaries. Reviewed 48,444 code bytes across PRG 0, 1, 2, 4, 6, 7, 8, 12, 14, 15 and 213,679 non-code bytes including header, PRG resources and all 16 CHR pages. All 16 unknown spans (37 bytes total) have specific source notes. No classified ranges deferred. Final editorial audit remains pending.

Read the control and data flow bank by bank, reusing pass-001 evidence for generic resources. Added 1,552 named routine, block and data starts plus 1,657 branch destinations. Examples include NMI producer gating, the two stacked-address dispatchers, six-byte animation records, effect and music arbitration, tile and collision decoding, controller stabilization, sixteenth-pixel motion, actor and player slot aliases, the stage event grid and the ending script. Inline words now name their handlers. Preserved the instruction crossing the actor bank seam. Source comments distinguish unresolved bytes and possible meanings from classification. Shared scratch names remain mechanical where uses vary by call. Some local game roles, exact resource subdivisions and reachability of variants remain uncertain.

A first build exposed an OAM alias range error and then an actor base offset mismatch. Corrected both field bases and checked operand values, branch destinations, call mappings and region coverage. Successful coherent rebuilds followed. The final [fresh verify](verification.json) reports byte_identical true, input SHA-256 d80454e0507c805124bda73c9650db5beba38a1646d57d1b1aad46727cb1a0a4 and game.asm SHA-256 a6d38d28133f63d68cbbe180000e2201ecff31e3b0ad577ae2dc8cb56d3d5110. Refreshed reading-after.asm with commentary.py read. Local analysis/c1 notes and scripts describe the initial conversion only. Preserve the edited source and avoid replaying that conversion over future work.

Redirect IDs C1-stub, C1-effect, C1-index, C1-stack, C1-push, C1-axis, C1-exits, C1-final and C1-credits. The most direct new question is the bank-selecting wrapper at PRG 14 $80C8 calling PRG 12 $ABFD. See uncertainties.md for the bounded checks. No new toolkit findings. [NES-01](../analysis/toolkit-issues.md) remains a nonblocking controller syntax mismatch.
