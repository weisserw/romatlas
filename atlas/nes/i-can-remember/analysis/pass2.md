## Round 2 disassembly · pass-002 verified under the user exception

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

Evidence-backed coverage remains 65,551 bytes (8,158 code and 57,393 non-code). One user-authorized Manual Data byte brings mapped non-code to 57,394. Full coverage depends on this exception.

Verified ROM identity and [pass-001](pass-001-verification.json) hashes. Independently computed the physical complement of the restored store, saved state, current export and pass-001 as exactly `[[13839,1]]` (offset, length), within the ten-byte limit. File [13839,13840) = [$360F,$3610), PRG 1 + $15FF, CPU $B5FF, fixed slots [0,1,2,3]. The [prior review](redirect/r1-bank/review.md) supports four selectors ending at $B5FE and a complete restore entry at $B600. The intervening $60 remains ambiguous between a standalone RTS and a literal. The user authorized generic data of unknown meaning solely here. Applied map.annotate with Manual provenance, zero confidence and no label. No new proof of structure or reachability. Lead bank-boundary remains blocked on its original merits, with no ready proposals. Reused [gameplay](scenarios.json) including assisted play, 1,534 observed starts spanning 3,405 bytes. No new experiments.

|Unit|Static code|Static non-code|Manual data|Unknown|
|---|---:|---:|---:|---:|
|iNES|0|16|0|0|
|PRG 0|908|7284|0|0|
|PRG 1|3661|4530|1|0|
|PRG 2|3589|4603|0|0|
|PRG 3|0|8192|0|0|
|CHR 0, 1, 2, 3 each|0|8192|0|0|

All 85 prior regions preserved. Recounted 86 regions with empty complement. map.validate passed before and after. Saved state and current export match [pass-002](../maps/pass-002.json). Stock checkpoint validation and [byte-identical rebuild](pass-002-verification.json) passed. Input hash unchanged. [NES-1](toolkit-issues.md) unchanged. Hand off pass-002 for full current-source commentary and editorial verification.
