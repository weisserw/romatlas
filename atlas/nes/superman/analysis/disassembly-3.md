## Round 3 disassembly · pass-003

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Complete under the user's exact two-byte exception. Evidence independently supports 262,158 bytes. Two bytes remain structurally ambiguous. The user authorized generic Data of unknown meaning with Manual provenance only for the physical complement `[[28394,1],[101457,1]]` (decimal file offset and length, including header). Loaded pass-002 via map.load. Both analysis.unknown and the complement of all 860 map.get regions agreed with independent sorted interval checks on the saved store, export and [prior checkpoint](../maps/pass-002.json). Exactly two bytes met the ten-byte limit. map.annotate added only these unlabeled regions with confidence 0 and no execution views. All prior annotations compare equal.

* ID 864, [$6EEA,$6EEB), PRG 3, $AEDA [2,3,14,15] or conditional $EEDA [*,*,2,3]. D1-remnant retains its earlier verified scope. The 76-byte spacing difference and changed register contract leave a displaced return and a clipped operand plausible.
* ID 865, [$18C51,$18C52), PRG 12, $8C41 [12,13,14,15]. D1-return remains unproved. JMP $8E11 bypasses this byte and all nine comparable classified returns have bypass branches into them. Spare return and data both fit.

Reused [rejection review](redirect/r2-adjacency/handoff.md), [lead history](leads.json) and [scenarios](scenarios.json) through artificial final encounter and ending. No ready leads, new play or new reachability claims. Natural victory unverified. Revisit only with independent predecessor, template or entry evidence.

862 regions cover 30,064 Code (22,191 Static and 7,873 Observed including artificial scenarios), 84,535 Data (84,533 Static plus two Manual), 141,699 Image and 5,862 Text. The header is 16 Data and CHR banks 0–15 each have 8,192 Image bytes, all Static. Other classified includes the exceptions in PRG 3 and 12.

|PRG|Code|Other classified|Classified|Unknown|
|---|---:|---:|---:|---:|
|0|907|7285|8192|0|
|1|9|8183|8192|0|
|2|1763|6429|8192|0|
|3|4332|3860|8192|0|
|4|1448|6744|8192|0|
|5|9|8183|8192|0|
|6|0|8192|8192|0|
|7|9|8183|8192|0|
|8|684|7508|8192|0|
|9|9|8183|8192|0|
|10|0|8192|8192|0|
|11|550|7642|8192|0|
|12|5553|2639|8192|0|
|13|4112|4080|8192|0|
|14|5391|2801|8192|0|
|15|5288|2904|8192|0|

Store validation passed before and after annotation. [State](state.json), [export](../maps/current.json) and [validated checkpoint](../maps/pass-003.json) match SHA-256 e364a659edf254736e79fce5a3058c5044c9e6f46bcd6db525e479c90101e228. [Generated assembly](../generated/pass-003/game.asm) [rebuilt byte-identically](pass-003-verification.json) to unchanged input 70a5fd4daea08f463ef772a5d63fe537d5242077120f1c302972c86c73eea2e5. Carry the two uncertainties into commentary. [No toolkit issues found](toolkit-issues.md). Free 19 GiB and scratch 115 MiB.
