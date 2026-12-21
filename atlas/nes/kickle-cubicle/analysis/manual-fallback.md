# Kickle Cubicle · pass-002 classification exception

The user explicitly authorized generic Data with Manual provenance for the exact four remaining physical bytes, waiving structural proof for these bytes alone. The decimal [offset,length] list is `[[1614,1],[13689,1],[37320,1],[66145,1]]`. Offsets include the iNES header. The saved state and exported pass-001 map agreed on this complement. Every value is $60. Meaning remains unknown.

|Offset|PRG bank and CPU address|Manual region|Why the role remains uncertain|
|---:|---|---:|---|
|1614|0 at $A63E|1971|The first initializer has already returned and the next starts one byte later. Neither supplies an entry here.|
|13689|1 at $B569|1972|The transfers to $B569 select bank 0. The bank 1 motion paths share the preceding return.|
|37320|4 at $B1B8|1973|The dispatch words are return addresses. RTS increments the stacked address and enters the following handler.|
|66145|8 at $A251|1974|A jump skips this byte. Comparable skipped returns have separate targets, which the selected vectors here do not establish.|

A separate RTS and a separator remain plausible at each boundary. Zero confidence records the lack of a structural determination. These annotations imply no execution, consumer, padding purpose or natural reachability. The [original rejection review](redirect/r01-tails/review.md) describes pass-001. Its state link now points to the live map. The former complement can be recovered by excluding IDs 1971 through 1974.

The 1,970 unchanged regions cover 262,156 evidence-backed bytes, comprising 63,014 code and 199,142 data bytes. The four Manual bytes bring mapped coverage to 262,160 of 262,160 bytes with zero gaps. The [current map](../maps/current.json) has SHA-256 `45a6e271a3b56ab568fae771482afa44c4e2390e23078fed5e74b24a8cc1b849`. The [handoff](progress.md) records verification and review. Rebuilding the original bytes establishes fidelity while the four structural questions remain open.
