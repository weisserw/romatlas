# Manual classification exceptions

## Round 2 · pass-002 · user-authorized fallback

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

The user authorized generic Data of unknown meaning for this batch alone as an exception to structural proof. The exact complement of [pass-001](../maps/pass-001.json) matched all four authorized ranges, five bytes within the ten-byte limit. Physical offsets include the header. The map now counts 131083 evidence-backed bytes plus five Manual bytes with zero structural confidence. Code versus data remains unresolved for those five. No new execution or reachability claims.

|Lead|Decimal offset, length|Inclusive file hex|CPU hex|PRG slots|Prior ambiguity|
|---|---|---|---|---|---|
|R1-01|42690, 2|0A6C2–0A6C3|A6B2–A6B3|4/5/14/15|Possible mask prefix or audio fragment. The setter overwrites the mask and no stream origin was established.|
|R1-02|92180, 1|16814|A804|10/11/14/15|Second RTS could be a stub or leftover byte. No separate dispatch slot.|
|R1-03|118429, 1|1CE9D|CE8D|any/any/14/15|Second RTI could be a spare handler or residue. No second frame or vector.|
|R1-04|123538, 1|1E292|E282|any/any/14/15|Spare RTS or copied residue. Heading lookup begins at E283.|

[Redirect review](redirect/r1/review.md) and [tests](redirect/r1/check.log) remain decisive for the [blocked hypotheses](leads.json). No retries, new research or gameplay. Loaded the saved store and used map.annotate for IDs 878–881 only. All 877 earlier regions match pass-001. Internal validation, save, export and checkpoint validation succeeded. The [pass-002 map](../maps/pass-002.json), current map and saved state agree. The [assembly](../generated/pass-002/game.asm) [rebuilt byte-identically](pass-002-verification.json) across 131088 bytes. Sampled execution remains 7474 bytes. No toolkit issues found in the [report](toolkit-issues.md). Free space 21 GiB and scratch 288 KiB. Hand off for current-source commentary and editorial verification.

|8 KiB bank|Code|Supported non-code|Manual Data|Classified|Unknown|
|---|---:|---:|---:|---:|---:|
|Header|0|16|0|16|0|
|0|0|8192|0|8192|0|
|1|0|8192|0|8192|0|
|2|0|8192|0|8192|0|
|3|0|8192|0|8192|0|
|4|632|7560|0|8192|0|
|5|2918|5272|2|8192|0|
|6|6638|1554|0|8192|0|
|7|281|7911|0|8192|0|
|8|7811|381|0|8192|0|
|9|225|7967|0|8192|0|
|10|4865|3327|0|8192|0|
|11|6235|1956|1|8192|0|
|12|0|8192|0|8192|0|
|13|0|8192|0|8192|0|
|14|4558|3633|1|8192|0|
|15|5562|2629|1|8192|0|
|Total|39725|91358|5|131088|0|
