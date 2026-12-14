# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

Round001 full-source edit batch applied: 397 routine/control/data descriptions,
shared hardware/RAM symbols and local data labels. Reviewed original source in
physical order (all 9,554 lines), including video, city, road, capture, shop,
stairs, rooftop, audio, decimal and motion systems. Branch/call operands now
resolve local labels. Source remains independent of frozen before/.
First edited-source verification passed byte-identical (source game.asm hash
53361abc97d25c63159e06613cae8e7f069d03707f313ea29219af424d2a163e).
Current remaining work: validate prose and aliases, improve control-flow label
names, populate review scaffold and uncertainties, fresh verification and reading copy.
No classified range is omitted from the edit batch; all entries remain pending until
these review checks finish. Draft transformation and extra records are retained in
analysis/round-001/commentary-edit.py and commentary-extra-records.txt.

## Round001 current-source readability complete

All 57 physical review entries and 397 routine/control/data units reviewed; no
pending classified-source range. Full original inventory covered: header, all
19,605 code bytes, 13,173 data bytes, 32,768 CHR bytes, and explanatory notes for
six unknown bytes. Final source has 1,206 labels and no raw numeric branch/call
operands. Hardware, shared RAM, OAM fields, decimal and mode-specific aliases live
in source/symbols.inc. Aliases do not create new storage identities.

Source explains video-job dispatch/stack paths, city movement and activity,
road/traffic/ghost interactions, shop buy/sell rules, capture beams/trap/rewards,
delayed stair-party motion and floor events, rooftop shots/hazards/meter/outcomes,
audio bytecode, unpacked decimal arithmetic and fractional ghost motion. Binary
records are split at useful consumer anchors with format/uncertainty notes; mixed
data schemas are not invented. Meaningful source control paths have local names.
Prose review corrected inclusive decimal widths (index 6 means seven digits),
world-counter tens-place additions and the increment-scratch Y clobber. Unknown
spans retain their exact local bytes and ordinary uncertainty prose.

Fresh final supported verification passed byte_identical=true; reading-after.asm
refreshed. Final game.asm SHA256:
692d87fd1740bc415bf99ea5b49475a33066d12e6f92fea139e31d7cdf71e9cc.
Full coverage/hashes: ../analysis/round-001/commentary-coverage.json.
No readability gaps remain. Six structural unknown bytes and unresolved game/data
meanings are in uncertainties.md. Final editorial_audit intentionally pending;
no final audit/archive acceptance or whole-ROM completion claimed. Maps/state and
input ROM unchanged. No new toolkit issue; inherited NES-001 remains nonblocking.

## Final editorial acceptance passed

Reused the valid 57-region/397-unit review and performed targeted editorial checks.
Fixed 143 immediate-constant branch names, corrected ComplementMotionByte's
$FF-A semantics, clarified the audio selector domain, corrected audit-relative
source locations and linked completed D007 uncertainty review. Assessment is in
editorial-audit.md; no readability or known editorial gap remains.

Supported `commentary.py audit .` passed: ok=true, byte_identical=true,
reviewed_regions=57, reviewed_units=397, editorial_audit=true. It performed fresh
verification and refreshed reading-after.asm. Final game.asm SHA256:
17e90f37dad72b8bc93b5757d5dc1d86747db40d496c16fc7ea69ab76788cf55.
Audit, verification and reading artifacts are ready for coordinator inventory.
Actual hashes: ../analysis/final-editorial-checks.json. Maps/state/ROM unchanged.
Classification remains incomplete by six explained unknown bytes. No archive,
cleanup, publication, toolkit edits or new runtime claims. Inherited NES-001 is
nonblocking; no new toolkit issue found.

## Fallback current-source and final editorial acceptance

This section supersedes earlier current-status claims above, retained as history.
Preserved the entire prior commentary at analysis/round-002/commentary, then used
supported prepare for the fallback-20261213 baseline. Carried all 57 reviewed
physical entries and 397 units by exact offset/length, updating only four scaffold
identities/kinds from Unknown to the authorized Data / Manual fallback. Source
mechanics, useful prose, symbols and all units remain valid and unchanged.

Completed full current-source readability using prior valid review, plus targeted
editorial assessment of the four changed spans and adjacent boundaries. Source
notes state unknown meaning and no structural proof. Uncertainties distinguish
100% annotation coverage (65,552 bytes, zero Unknown) from 65,546 evidence-backed
bytes plus six Manual fallback bytes. No fabricated semantics or new runtime proof.
No pending readability ranges or known concrete editorial defects remain.

Fresh supported verify and final strict audit passed ok=true,
byte_identical=true; audit reviewed_regions=57, reviewed_units=397,
editorial_audit=true and refreshed reading-after.asm. Final source game.asm SHA256
102d66eb481b8aa70d974481c09d66cd73d5301987bc19c8b79161c5725008a4.
Current baseline map/state hash
4da79cb3cc053574e5d450ffa267c7c5344989c1ac6e84fca62f0e1c07c1af2d.
See editorial-audit.md, audit.json, verification.json and
../analysis/handoff-fallback-commentary.md. No redirect, toolkit edits, archive,
deletion, publication or new execution claim; inherited NES-001 remains nonblocking.
