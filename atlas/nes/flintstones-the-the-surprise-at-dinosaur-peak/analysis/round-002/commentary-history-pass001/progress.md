# Round 001 commentary — current-source readability complete

Prepared from maps/pass-001-final.json and analysis/state.json using the configured
release toolkit. Frozen before/, baseline.json, phase1-state.json and reading-before
are preserved. Map/state/frozen hashes all remain
d5acf08b137f45cd2b099005e2fec94a66a550d030ced82326c4f7481fcafd65.
No structural map or ROM change, toolkit edit, gameplay run, archive or publication.

Reviewed the entire initial 11194-line listing, then applied and checked a coherent
naming/comment pass across all 707 code fragments (15810 bytes),14 data records,
CHR and210 unknown spans. All 932 physical scaffold entries now have review status,
summary and source locations;265 compact semantic entry units record physical
prefix ranges and effective contexts. Units stop at opaque boundaries or the next
named entry; associated continuation explanations remain in source. No unread
classified ranges remain. Editorial audit is intentionally pending for final
acceptance; this does not establish whole-ROM classification.

Source has 1224 scoped routine/branch labels and 265 substantive entry/block
explanations. Physical-bank-prefixed names preserve aliases; references across
bank 8/9 boundaries were checked by physical instruction starts. symbols.inc names
NES registers, MMC3 write roles, controller masks, actor arrays, four-bit fractions,
map/camera/transfer/text/sound state and sound fields. Unknown state roles retain
numeric operands. Source retains forced addressing widths. StoredBitMask symbols
are addresses containing a mask, not immediate values. Sound record fields and
shared scratch have distinct aliases; OAM/decompression and scroll/unlock buffer
reuse is documented. Runtime bank-register values are never presented as effective
physical bank indices.

Examples: sound priority and envelopes; player jump/friction/gravity/fixed-point
integration; stage dead-zone camera and HUD queues; mutable map cells and collision
sampling; actor allocation/dispatch; packed metasprites, palette fades, literal and
compressed PPU transfers; NMI/IRQ bank/scroll sequencing and the RAM IRQ trampoline.
Data notes reuse sound prior full-bank inspection. Every opaque span has an honest
boundary note; meaningful consumer references are identified without fabricated
classification. See uncertainties.md for unresolved game purposes and schemas.

Fresh verification passed after the final source edit: commentary/verification.json,
byte_identical:true, original SHA256 707f6affd38d066519b3b81de27277980fba053e100d17e6485ab092f9da7189.
Reading copy refreshed with commentary.py read: commentary/reading-after.asm.
No audit command run. Source is 13699 lines plus symbols.inc; do not regenerate over
it. Local edit recipe and explicit semantic-name dataset:
analysis/round-001/commentary/{edit_source.py,names.json,apply_names.py,edit-summary.json}.
The apply script reconstructs this pass from frozen before/ and is historical
provenance, not a safe carry-forward workflow for a changed baseline.

Produced R001-COM-SOUND-TABLES and R001-COM-COMPRESSED-DISPLAY in analysis/leads.json;
existing dispatch/asset/progression questions gain named consumer context. No leads
were consumed as completed structural discoveries. NES-001 reviewed; no new toolkit
finding or blocker. Disk 27 GiB available; no task scratch directory or cleanup.
