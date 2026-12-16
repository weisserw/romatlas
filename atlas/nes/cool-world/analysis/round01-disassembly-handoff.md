# Round01 disassembly handoff

ROM classification: 60.75% (159272 / 262160 bytes classified; 102888 bytes unknown).

Incomplete. One disassembly pass, initialized baseline plus substantial bank-aware runtime/static classification. Counts:11476 code,16724 data,131072 image. All492 regions have evidence. Exact complement/counts: [unknown-final.json](round01/unknown-final.json), [counts-final.json](round01/counts-final.json).

| PRG8K bank | Code | Data | Unknown |
|---:|---:|---:|---:|
|0|680|0|7512|
|1|214|6|7972|
|2|310|0|7882|
|3|241|6|7945|
|4|164|119|7909|
|5|2530|6|5656|
|6|480|0|7712|
|7|0|617|7575|
|8|415|464|7313|
|9|36|6|8150|
|10|708|222|7262|
|11|0|6|8186|
|12|152|8040|0|
|13|0|7190|1002|
|14|3506|20|4666|
|15|2040|6|6146|

Header16 data; CHR4K0–31 each4096 image/0 unknown.

Checkpoint: [state.json](state.json), [portable map](../maps/round01-disassembly.json), [current map](../maps/current.json), [assembly](../generated/round01-disassembly/game.asm), [verification](round01-disassembly-verification.json). Internal map validates; current source rebuilds byte-identically. Map SHA256bc031564f0c7f72a9ab1c919adc02b5535fd4e04125b3b44bb5bf469e9caf569. ROM SHA256 unchanged. Current-source commentary has not run; no editorial completion claim.

Evidence:4666 unique observed physical ROM instruction starts in [contexts-final-union.json](round01/contexts-final-union.json), mixing separately flagged natural/artificial scenarios; RAM fetches do not prove ROM upload origin. Static bootstrap clones, mode pointers, scene arrays/uniform blocks and ending renderer/stream have independent contracts/pattern evidence. [investigation.md](investigation.md) retains exact scope and leads.

Progression: natural title/menu/street; artificial town,countryside,road,hotel confirmed with snapshots and distinct ready/action frames. Menu cursor0770=0..4; map0766=0F unlocks hotel. Cursor animation must settle (forced0->4 can take244frames). Hotel initialized scene18, jumped/moved. Room23 shortcut initialized cavern, rejecting the hotel-roof guess; bosses/ending unvisited. [scenarios.json](scenarios.json) records routes/patches/budgets; [gameplay.md](gameplay.md) distinguishes sourced NES hypotheses from observations.

Next phase: full current-source commentary on all currently classified code/data. Preserve map/static-versus-observed provenance and unknowns. Then redirect: R01-L06 room/object/ending caller selection; R01-L07 renderer calling contract already structurally supported (no need to demand natural use before classification); R01-L08 mixed-bank unknowns/direct callees and data consumers. Mode dispatcher/pending-room decode files and hotel/room23 snapshots give reproducible inputs. No unchanged replay of failed room23-as-roof inference.

Toolkit:0 confirmed bugs,0 suspected bugs,1 missing feature NES-001; no blocker, no toolkit edits. [toolkit-issues.md](toolkit-issues.md). Disk checked,~3.0GiB free. Easy-gain handoff is nonterminal; redirect must investigate concrete avenues rather than accept exhaustion.
