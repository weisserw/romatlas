# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 • C1 complete on pass-001

The [assembly](source/game.asm) and [reading copy](reading-after.asm) cover all 40,976 bytes. The [review inventory](review.json) retains all 210 scaffold entries. It records 304 code units, 144 data units and one CHR unit. All 6,884 instructions were reviewed against the CPU listing with fixed PRG slots [0, 1, 2, 3]. No classified ranges remain pending. The 1,039 labels include every direct branch and all phase entries. Immediate arithmetic and small local thresholds retain numbers where they express the operation directly.

Reset and NMI, camera projection, scene streaming, OAM and background composition, controls, title, alternating player saves, collision responses, score carry, warp, component assembly, boss play, the slot interpreters and the audio sequencer now have named control flow and storage. Dispatch words use routine symbols. Short trajectory streams explain signed rewinds separately from formation profile endings. Scenery and event tables name both layer directories, paired list ranges and loop points. Larger packed bodies stay local as binary includes with access rules in source.

The final [verification](verification.json) rebuilt the ROM byte-identically and the reading copy was refreshed. An intermediate check caught a missing high-byte alias for the spawn position list. Adding that definition restored the clean build. Final source SHA-256 is 53d5d53f78cc477c2937c4b668bf76e291ec68241bc2e2460003834c1b47b14b. The frozen baseline is unchanged. [Two behavioral questions](uncertainties.md) are open for redirect, without a structural gap. No earlier review credit existed. Editorial acceptance is pending the coordinator's final audit.

## Final acceptance after R1

[Editorial review](editorial-audit.md) integrated C1-DROP, C1-JOIN, R1-ATTRACT and the audio boundary checks. [Audit](audit.json) and [verification](verification.json) passed on source SHA-256 33289f67531db6c5e480fee498fa02eab6ed7fbc6e469b221441f6b352c507a8. All 449 unit anchors resolve to their exact labels and their ranges cover 40,976 bytes. The [reading copy](reading-after.asm) contains the final assembly. No pending review.
