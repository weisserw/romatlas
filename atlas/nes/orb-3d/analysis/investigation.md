# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly · pass-001 · incomplete
ROM classification: 100.00% (196623 / 196624 bytes classified; 1 bytes unknown).

27,872 code and 168,751 data bytes. All 143 regions have structural evidence, Static. Editorial review pending. Physical 8 KiB PRG counts in code/data/unknown order

|Bank|Code|Data|Unknown|
|---|---:|---:|---:|
|0|5237|2955|0|
|1|4160|4032|0|
|2|4725|3466|1|
|3|1069|7123|0|
|4|2239|5953|0|
|5|0|8192|0|
|6|6543|1649|0|
|7|3899|4293|0|
|CHR 0–15 each|0|8192|0|
|Header|0|16|0|

No incoming leads. [Scenarios](scenarios.json) and [research](gameplay.md) cover title, first level, refuel attempt, edited levels 16 and 30, Krohn and congratulations. 1,206 natural unique physical instruction starts, 2,205 union with edited scenarios. Only traced windows count. See traces/*.json and analysis/d1.py. No aggregate loss. [NES-001](toolkit-issues.md) suspected input documentation mismatch resolved locally with buttons array.

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) both verified byte identical. map.validate ok. analysis/state.json exported as maps/current.json and frozen maps/pass-001.json, source generated/pass-001. Scripts d1cfg.py and d1map.py record the initial classification method, not incremental editors. Static vector discovery with [0,1,6,7] and budget 3000 checked against direct traversal. $C658 serial MMC1 selects lower pair. Fixed bank views use reset context as canonical alias. $C8CE and $CBD9 select 30 eight-byte records at physical $D07B with low window [0,1] or [2,3]. Each word resolved via analysis.pointers and inspected against JMP arrays, X-command handlers and $CEBB dispatch. $C188, $CACC, $CEB2 and $CEAA establish title, special and finale contracts. All captured starts fit, no overlapping decodes. Checked 46 gaps against direct and indexed references, terminal instructions, repeated arrays, screen transfers, music-like patterns, and fill. Uncertain internal data organization retained generic. Paired PPU bit helpers and $0300 enable classified structurally with caller unknown.

D1-RTS open for redirect. Sole residual physical [$4DDE,$4DDF), CPU $8DCE [2,3,6,7]. X=$1E command at $8D74 enters $8DC1, loops via $8DCB JMP $8DC1, BEQ returns through $8DD2. $8DCF starts a different success path. $60 could be redundant return or incidental filler. No incoming direct edge. Compare analogous JMP/RTS endings at physical $4D62, $C869, $E4DC and $E731 for independent local block and stack evidence before deciding. Repeating normal play has little discriminatory value. Next commentary then redirect.

### Round 1 redirect
[Ledger and scoped rejection review](redirect/r1/review.md) for pass-001. No changes. D1-RTS remains the sole unknown. [All capture windows and exact residual](redirect/r1/final.log).

## Round 2 disassembly · pass-002 · complete under the one-byte exception

ROM classification: 100.00% (196624 / 196624 bytes classified; 0 bytes unknown).

This map count includes one user-authorized Manual fallback. Structural evidence covers 196,623 bytes across the original 143 unchanged Static regions, with 27,872 code and 168,751 non-code bytes. Mapped non-code totals 168,752 including the exception. All 144 annotations have evidence notes.

Before editing, independent physical coverage checks of the loaded state file, current map and [pass-001](../maps/pass-001.json) each yielded exactly `[[19934,1]]` in decimal offset and length, within the ten-byte ceiling. The user waived structural proof only for [19934,19935), physical $4DDE, PRG 2, CPU $8DCE with [2,3,6,7]. Applied map.annotate once as unlabeled generic Data, Manual id 144, confidence zero, meaning unknown. [D1-RTS](leads.json) remains blocked as a structural hypothesis. The [review](redirect/r1/review.md) found that the ClearWord jump skips this byte and the empty case returns elsewhere. Eight comparison exits have independent branches. Neither a redundant RTS nor a non-code remnant can be ruled out. No execution or intended use inferred. Reopen only with independent evidence. Reused [scenarios](scenarios.json) and [3,162 distinct starts including edited runs](redirect/r1/final.log) without further gameplay.

|Physical bank|Static code|Static non-code|Manual Data|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|0|0|
|PRG 0|5237|2955|0|0|
|PRG 1|4160|4032|0|0|
|PRG 2|4725|3466|1|0|
|PRG 3|1069|7123|0|0|
|PRG 4|2239|5953|0|0|
|PRG 5|0|8192|0|0|
|PRG 6|6543|1649|0|0|
|PRG 7|3899|4293|0|0|
|CHR 0–15 each|0|8192|0|0|

map.validate passed before and after annotation. Saved analysis/state.json, exported maps/current.json and confirmed both match [pass-002](../maps/pass-002.json). [Fresh checkpoint verification](pass-002-verification.json) passed byte-identically with unchanged ROM SHA-256. [NES-001](toolkit-issues.md) remains a suspected documentation issue with a working buttons array. No new issues or blockers. Next review the current commentary against pass-002 and preserve the ambiguity at region 144.
