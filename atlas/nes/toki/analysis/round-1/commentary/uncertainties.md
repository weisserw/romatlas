# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Questions for redirect, PRG 6

The player and projectile interaction dispatcher $8693..$8734 returns nonzero for a resolved hit. The unmatched $8734..$8737 (physical $C744..$C747) could supply a miss, like $867F or $890A. The preceding path sets the flash byte and returns unconditionally. The following handler at $8737 has a direct jump from $86A1, so adjacency alone cannot establish the $8734 role. Check shared miss contracts and homologous dispatch tails, including unused alternate returns.
At $95AC (physical $D5BC) an isolated return follows the fully terminating retirement path at $95A3. The preceding branch at $9581 targets $95AD, a separate update. Compare the timing loops at $994C, $9A5C and $9EC5 and corresponding partner handlers with the short retirement animation for a structural distinction between a spare exit and anonymous data. See [paths](../analysis/pass1/paths.tsv).

## Mechanical readings and scope

Stage and player names follow the checkpoint handoff and gameplay records. Other names describe motion, storage, selection or visible effects. Exact enemy identities, item names, full song assignments and some reused actor flags remain open. No reachability claim follows from a static handler name. The suffix fragments in PRG 5 and 8 use the same mechanics as their PRG 7 counterparts. An independent call to those copies is unconfirmed.

The sound driver at $81DD has only four explicit voice offsets. Index four appears to read the first instruction byte at $81E1. The reason for the overlap is unclear. Two unusual repeated-coordinate probes remain as encoded, in the pursuit-side test and the stage-four sweep. Similar appearances do not establish the original author's motive.

For data I used the [operand and prefix inspection](../analysis/pass1/data-check.tsv), [instruction paths](../analysis/pass1/paths.tsv), local consumer arithmetic and boundaries. Frame directories, script rows, packed nibbles, score fields, timing profiles and pointers are identified where supported. Some irregular gaps and bank tails have no clear consumer. Exact subranges of layout and sound streams, individual sprite components and the split between graphic and byte-stream use of CHR remain open. No unknown byte was promoted.
