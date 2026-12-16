# Round 001 commentary — current-source readability complete

Classification unchanged 85.38% (335747/393232), unknown 57485. Current map/state and
frozen commentary map/state match SHA256 d5acf08b137f45cd2b099005e2fec94a66a550d030ced82326c4f7481fcafd65.
Only prompts/commentary.txt and required commentary/policy/workflow/NES documentation
executed. Toolkit/ROM unchanged. All artifacts remain local.

Prepared fresh commentary baseline; read full 11194-line source. Reviewed all 932
scaffold entries:707 code, 14 data, 1 CHR, 210 unknown. All 15810 currently classified
code bytes have mechanical explanations and consistent known storage/table/field
symbols;1224 scoped routine/branch labels, 265 semantic entry units. Unknown game
meaning is stated tentatively or retained as a numeric role; opaque ranges have
boundary notes. No pending current-source readability gaps. Final editorial audit
remains pending; no audit run and no whole-ROM completion claim.

Build source: commentary/source/game.asm + symbols.inc and local image.nes/layout.
Do not regenerate over maintained source. Frozen before/ and reading-before remain.
Fresh final verification: commentary/verification.json byte_identical:true,
ROM hash 707f6affd38d066519b3b81de27277980fba053e100d17e6485ab092f9da7189;
reading-after.asm refreshed after final source edits. Review summaries/locations,
physical prefix ranges and effective bank contexts are in commentary/review.json.
Historical edit/name recipe: analysis/round-001/commentary/. It rebuilds this pass
from its frozen baseline and must not overwrite future carry-forward edits.

Examples: sound priorities/dirty APU shadows/envelopes; player fixed-point motion,
contacts and animation; stage camera/HUD/map cells; actor dispatch/allocation;
metasprites, palettes, display transfer/decompression; NMI/IRQ and mapper stacking.
Residual meanings: specific actor/stage identities, several state flags, partially
classified death/mounted/special paths, exact audio/graphics/text schemas, table
bounds, preset-update compression bytes and boss/ending progression. Details and
source consumer anchors: commentary/uncertainties.md and progress.md.

Produced 2 redirect leads: R001-COM-SOUND-TABLES (CPU $88B9/$8979/$8A3D consumers in opaque
bank 0) and R001-COM-COMPRESSED-DISPLAY (consumer-defined upload format and missing
preset continuation). Existing dispatch/assets/progression leads retained. RAM $01FD
now has a concrete static explanation: reset writes JMP opcode, NMI writes its
target from prepared IRQ state; no ROM-upload provenance inferred.

No new toolkit findings; NES-001 remains the input caveat. No live bridge mutation,
new capture, cleanup or publication. Disk 27 GiB available. Ready for coordinator
review and next authorized phase; final acceptance is separate.
