# Pass-003 manual classification record

ROM classification: 100.00% (196624 / 196624 bytes classified; 0 bytes unknown).

The user explicitly authorized generic Data of unknown meaning for the four residual bytes only. Before editing, the internal state, current map and [pass-002](../maps/pass-002.json) matched SHA-256 81f51ab8baecac259c962043260268c8e0226ce4630cb558fe8e2a6cbf08cecc. Subtracting all classified intervals from physical file offsets 0 through 196623 left exactly 9254, 49706, 49707 and 49708. The iNES header counts toward these offsets.

|Manual region|Physical start|Length|PRG bank|CPU alias in slots [0,1,6,7]|Prior ambiguity|
|---|---|---:|---:|---|---|
|285 · R1-GUARD|9254 ($2426)|1|1|$A416|The guard tail transfers control away and the branch bypasses this byte. An old return and a spare literal remain possible.|
|286 · R1-HOOK|49706 ($C22A through $C22C inclusive)|3|6|$C21A through $C21C|The installed callback starts at $C21D. A possible external jump to $5000 and literal bytes remain indistinguishable.|

The [prior review](redirect/r2-neighbors/review.md) found no decisive entry or reader. Both structural questions remain blocked in the [historical ledger](leads.json). The two unlabeled map.annotate records use Manual provenance. The exception supplies no static proof, execution evidence, reachability, format or intended use. No further research or gameplay ran.

All 277 Static regions covering 196620 bytes survived unchanged. The 279 annotated regions now cover 23614 Code and 173010 non-code bytes, including four Manual bytes. Internal and portable validation passed. [Pass-003](../maps/pass-003.json), state and current map share SHA-256 8dff4a557cf8d641a800f91960f514341a92d40777f894f7da2a10ce252e451a. [Rebuild verification](pass-003-verification.json) confirmed byte identity against unchanged input. The [pass-003 commentary](../commentary/progress.md) and [strict audit](../commentary/audit.json) passed with a fresh byte-identical rebuild. The four bytes remain classified solely by explicit user authorization.
