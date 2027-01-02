# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly · pass-001 · incomplete

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

Physical bytes from internal state, disjoint union verified. 60941 code, 201218 non-code including header, text, padding and CHR. 7159 distinct traced starts (15491 instruction bytes, including artificial runs). Structural annotations Static, confidence .98, reachability kept separately. Rounded percentage masks one unknown.

|Storage|Classified|Unknown|
|---|---:|---:|
|Header|16|0|
|PRG 0|8192|0|
|PRG 1|8192|0|
|PRG 2|8192|0|
|PRG 3|8192|0|
|PRG 4|8192|0|
|PRG 5|8191|1|
|PRG 6|8192|0|
|PRG 7|8192|0|
|PRG 8|8192|0|
|PRG 9|8192|0|
|PRG 10|8192|0|
|PRG 11|8192|0|
|PRG 12|8192|0|
|PRG 13|8192|0|
|PRG 14|8192|0|
|PRG 15|8192|0|
|CHR 0|8192|0|
|CHR 1|8192|0|
|CHR 2|8192|0|
|CHR 3|8192|0|
|CHR 4|8192|0|
|CHR 5|8192|0|
|CHR 6|8192|0|
|CHR 7|8192|0|
|CHR 8|8192|0|
|CHR 9|8192|0|
|CHR 10|8192|0|
|CHR 11|8192|0|
|CHR 12|8192|0|
|CHR 13|8192|0|
|CHR 14|8192|0|
|CHR 15|8192|0|

Verified [baseline](baseline-verification.json) once, then map.validate, map.save state.json and map.export ../maps/current.json. [pass-001](pass-001-verification.json) validates and rebuilds byte-identically. Map 3fc83ca43a8a141dbc71654116fe81217ef0a0781f3b2b8a055a8c4b8dc0cbd7. SHA-256 of input unchanged. No input leads. [Scenarios](scenarios.json) include stage select, later stages, bosses and credits. [Evidence](p1/evidence.md) covers switches, consumers, execution contexts, artificial routes and the remaining physical $0B847 question. Hand off for commentary and redirect. No editorial or natural-completion claim. [Toolkit](toolkit-issues.md) — no toolkit issues found.

## Redirect 1 · pass-001

[Boundary review](redirect/r1-b837/review.md) and [lead history](leads.json). R1-entry, R1-fields and R1-layout rejected as insufficient for a structural annotation. One byte in [0B847,0B848), PRG 5 CPU B837 under [4,5,14,15]. The adjacent indexed pair and all supported transfer contracts stop short or target elsewhere. The singleton could be a return or non-code residue. No independent suffix rule applies. Zero proposals, zero accepted. No toolkit issues found.

## Round 2 · Disassembly handoff · pass-002

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Before editing, the internal store matched [pass-001](../maps/pass-001.json) and current.json. Its full physical complement was exactly `[[47175,1]]` (decimal offset and length), PRG 5 [$0B847,$0B848), CPU $B837 under [4,5,14,15]. The user waived further research and structural proof for this byte alone and authorized generic Data with unknown meaning. The [prior review](redirect/r1-b837/review.md) left a possible return and non-code residue unresolved. [Leads](leads.json) R1-entry, R1-fields and R1-layout remain rejected. No new experiments, lead attempts or execution claims. Prior documented minimum remains 7,178 starts and 15,536 instruction bytes, including artificial scenarios.

Loaded pass-001 via map.load and validated before and after map.annotate. Only region 741 was added, unlabeled Manual Data with confidence 0.5 to reflect ambiguity. All 740 earlier regions retained unchanged. All 741 regions have evidence notes. Classification is complete under this explicit exception, with 60,941 code and 201,219 non-code bytes.

|Storage|Code|Non-code|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 0|7133|1059|0|
|PRG 1|4093|4099|0|
|PRG 2|0|8192|0|
|PRG 3|0|8192|0|
|PRG 4|291|7901|0|
|PRG 5|6276|1916|0|
|PRG 6|731|7461|0|
|PRG 7|2191|6001|0|
|PRG 8|7255|937|0|
|PRG 9|7331|861|0|
|PRG 10|6596|1596|0|
|PRG 11|6012|2180|0|
|PRG 12|3289|4903|0|
|PRG 13|0|8192|0|
|PRG 14|3637|4555|0|
|PRG 15|6106|2086|0|
|CHR 0–15 each|0|8192|0|

map.save and map.export produced identical [state](state.json), [current map](../maps/current.json) and [checkpoint map](../maps/pass-002.json) with SHA-256 `4e8ec230d8cec543507e9263d64d93b804b573777b8a80917ca03788e8dd51b2`. [Pass-002 verification](pass-002-verification.json) validated the map and rebuilt byte-identically. Input SHA-256 unchanged. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Handoff to coordinator for current-source commentary and editorial checks. Pass-001 reviews remain historical.

## Round 2 · Redirect closure · pass-002

The internal state, current map and pass-002 matched byte for byte. Sorted by physical offset, all 741 positive-length regions abut from 0 through exclusive end 262160. Unknown complement `[]`. Region 741 covers only [47175,47176), PRG 5, CPU $B837 under [4,5,14,15]. Disassembly applied the user’s Manual Data exception. The [earlier review](redirect/r1-b837/review.md) still leaves a return or non-code residue plausible. No renewed research or reachability claim. [Redirect-002](leads.json) proposed and accepted zero additional bytes. All three leads remain rejected.
