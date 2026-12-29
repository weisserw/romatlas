# Pass 003 — user-authorized manual fallback

The user authorized a one-batch exception to structural proof for the exact remaining ten bytes. I checked the physical complement independently in the saved state, current export and [pass-002](../maps/pass-002.json). All three had SHA-256 65c4f37d2ca076eb8c7400e4ba6fc4dacb029113a09b801b0ac69d1a282a40ba and exactly the gaps below. Offsets include the iNES header. CPU aliases use the 8 KiB PRG banks in the [round 2 handoff](handoff.md).

|Offset decimal|Length|File hex inclusive|PRG|CPU hex|Prior ambiguity|
|---:|---:|---|---:|---|---|
|1201|1|004B1|0|A4A1|Return or literal before eight link frames|
|7815|2|01E87–01E88|0|BE77–BE78|Two possible returns or skipped bytes before the segment track|
|34204|1|0859C|4|A58C|Extra return after the row increment and exit|
|36064|1|08CE0|4|ACD0|Possible return between effect handlers|
|37727|1|0935F|4|B34F|Possible return between drawing and the down-right probe path|
|39713|1|09B21|4|BB11|Possible return after the shared weapon exit|
|70358|1|112D6|8|B2C6|Possible separate event return|
|100050|1|186D2|12|A6C2|NOP prefix or padding before template reset|
|120387|1|1D643|14|9633|Possible return between pose and supply handling|

The [prior review](redirect/r2/review.md) left nine possible return bytes and one possible NOP unresolved. Tested producers and adjacent layout could not distinguish instructions from literal content or separators. C2-exits remains unresolved. No new research, gameplay or lead tests were performed.

I used map.annotate for IDs 1110–1118 only, with generic Data, Manual provenance, confidence 0.0, unknown meaning and no labels or execution views. All 1,109 earlier regions compare equal. The exception establishes no structural role or reachability.

**Map coverage under the user exception**

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

**Evidence-backed classification alone**

ROM classification: 100.00% (262150 / 262160 bytes classified; 10 bytes unknown).

The second percentage rounds up. Code remains 48,469 bytes (14,226 Observed and 34,243 Static). Non-code totals 213,691 bytes including ten Manual bytes. Every 8 KiB PRG and CHR bank now has 8,192 mapped and zero unmapped bytes. The 16-byte header remains fully mapped. Relative to pass 002, PRG 00 gained three Manual bytes, 04 gained four, and 08, 12 and 14 gained one each.

The live validator and checkpoint map validator passed. [State](state.json), [current map](../maps/current.json) and [pass-003](../maps/pass-003.json) share SHA-256 0ec2b6012ebfcf53ae670c41fef5999a37523b3684dc59598bb50c94093788ba. The [fresh assembly](../generated/pass-003/game.asm) [rebuilt byte-identically](pass-003-verification.json) to input SHA-256 d80454e0507c805124bda73c9650db5beba38a1646d57d1b1aad46727cb1a0a4. [NES-01](toolkit-issues.md) remains a nonblocking controller syntax mismatch. No new toolkit findings. Disk free 20G and scratch 473M at both checks.
