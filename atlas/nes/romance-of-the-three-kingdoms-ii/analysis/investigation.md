# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

Round 1 opening. NES input uses buttons array. In r1-log.json through buttonsActive marker every step used empty effective controls (tested $6E=0 versus 8 for corrected Start). Trace startup 120 frames exceeded 10s, discarded exploratory run. Replayed shorter window. VM entry $E4D1 consumes saved PC and parent, saves frame and advances past signed 16-bit size, X <- ($06),0 dispatch at $E515 via $ECE6/$EDE6 -> ($00). Stop native traversal after wrapper. $E37A instead consumes three bytes and enters native at +6. $E419 consumes inline target and count. Do not assume ordinary JSR continuation. $06 VM PC patch tested $80B8 scripted true exit, $05D3 wait counts and $05D9 portrait index confirmed story transition. No claims of early control input or natural skips from those edits.

## Round 1 disassembly handoff, pass-001 • incomplete

ROM classification: 100.00% (524284 / 524304 bytes classified; 20 bytes unknown).

26377 code bytes, 497907 non-code (Data 240715, Text 11432, Image 245760). Evidence on all 4183 annotations. Observed instruction spans 5193 bytes including operands. Trace windows covered 2,486 distinct physical ROM opcode starts naturally plus 61 additional starts under edits. Zero aggregate drops. Capacity zero deliberately discarded all detail. See [scenarios](scenarios.json) and [execution log](r1-log.json) for full controls, snapshots, patches, budgets, measured gains and bank context. No incoming leads. No outstanding playback lead for these gaps.

Internal [state](state.json) validated with map.validate. [Portable export](../maps/current.json) matches [checkpoint](../maps/pass-001.json). [Verification](pass-001-verification.json) confirms identical rebuilt SHA-256 11e312691b516e5e29dade3c8ce5434df3561cc69e1aecad9c948acdfddc517a. Map SHA-256 01b4eec20f26cdf6b8ed95f75608abfe2c55fb3aa42a11d58e9f6407816d6793. Source in generated/pass-001. Editorial review pending. [Toolkit issues](toolkit-issues.md) — no toolkit issues found.

Exact unknown file ranges in inclusive hex, header included: 11A2D–11A2D, 19D4F–19D4F, 29D10–29D12, 3DDCD–3DDCD, 3EC62–3EC66, 3F473–3F473, 3F94D–3F94D, 3FA2D–3FA32, 3FAA0–3FAA0.

### 8 KiB physical bank accounting

Header separately 16 data bytes. CHR00–31 each 0 code, 8192 data, 8192 classified, 0 unknown. PRG indices below decimal.

|PRG|Code|Data incl. text|Classified|Unknown|
|---:|---:|---:|---:|---:|
|0|976|7216|8192|0|
|1|545|7647|8192|0|
|2|177|8015|8192|0|
|3|520|7672|8192|0|
|4|165|8027|8192|0|
|5|96|8096|8192|0|
|6|162|8030|8192|0|
|7|126|8066|8192|0|
|8|1283|6908|8191|1|
|9|180|8012|8192|0|
|10|171|8021|8192|0|
|11|156|8036|8192|0|
|12|778|7413|8191|1|
|13|704|7488|8192|0|
|14|2084|6108|8192|0|
|15|216|7976|8192|0|
|16|2026|6166|8192|0|
|17|1193|6999|8192|0|
|18|63|8129|8192|0|
|19|4011|4181|8192|0|
|20|402|7787|8189|3|
|21|75|8117|8192|0|
|22|0|8192|8192|0|
|23|0|8192|8192|0|
|24|0|8192|8192|0|
|25|0|8192|8192|0|
|26|0|8192|8192|0|
|27|0|8192|8192|0|
|28|1326|6866|8192|0|
|29|0|8192|8192|0|
|30|2316|5875|8191|1|
|31|6626|1552|8178|14|

[Pass-001 structural evidence, gameplay limits and redirect questions](r1-notes.md).

## Round 2 disassembly handoff, pass-002 • incomplete

ROM classification: 100.00% (524298 / 524304 bytes classified; 6 bytes unknown).

26,386 code, 497,912 non-code (240,720 Data, 11,432 Text, 245,760 Image). [Independent review](r2-notes.md) and [lead history](leads.json) verify tail-shift, tail-retry, page-header, zero-text, vm-default, vm-ff, vm-resume, zero-tail, service-anchor and bank-anchor. All 14 added bytes Static. Only hook-tail at physical 3FA2D–3FA32 inclusive remains unresolved, PRG31 $FA1D–22. No change to earlier observations. [Replay](scenarios.json) and [log](r2-log.json) cover province 18 invading 28 and personal combat. [Deploy](r2-deploy.json) includes 1,265 distinct physical opcode starts, 220 additional relative to all prior windows, all within classified code. Zero aggregate drops, 164,319 discarded details by design. No RAM edits this round.

[State](state.json) map.validate ok. [Export](../maps/current.json) identical to [checkpoint](../maps/pass-002.json), map SHA-256 4fa5a17f7652362c87032a9a46a6153f55335bfa3f9c301353397864777c23f1. [Verification](pass-002-verification.json) rebuilt generated/pass-002 byte-identical to 11e312691b516e5e29dade3c8ce5434df3561cc69e1aecad9c948acdfddc517a. Refresh commentary with 10 new regions, then reconsider six ambiguous bytes in redirect. [Toolkit issues](toolkit-issues.md) — no toolkit issues found.

Header 16 data, CHR banks 0–31 each 8192 data, 0 code and 0 unknown. PRG indices decimal.

|PRG|Code|Data incl. text|Classified|Unknown|
|---:|---:|---:|---:|---:|
|0|976|7216|8192|0|
|1|545|7647|8192|0|
|2|177|8015|8192|0|
|3|520|7672|8192|0|
|4|165|8027|8192|0|
|5|96|8096|8192|0|
|6|162|8030|8192|0|
|7|126|8066|8192|0|
|8|1284|6908|8192|0|
|9|180|8012|8192|0|
|10|171|8021|8192|0|
|11|156|8036|8192|0|
|12|779|7413|8192|0|
|13|704|7488|8192|0|
|14|2084|6108|8192|0|
|15|216|7976|8192|0|
|16|2026|6166|8192|0|
|17|1193|6999|8192|0|
|18|63|8129|8192|0|
|19|4011|4181|8192|0|
|20|402|7790|8192|0|
|21|75|8117|8192|0|
|22|0|8192|8192|0|
|23|0|8192|8192|0|
|24|0|8192|8192|0|
|25|0|8192|8192|0|
|26|0|8192|8192|0|
|27|0|8192|8192|0|
|28|1326|6866|8192|0|
|29|0|8192|8192|0|
|30|2316|5876|8192|0|
|31|6633|1553|8186|6|

## Round 2 · redirect a02 handoff • incomplete

[Pass-002](../maps/pass-002.json) unchanged. [Rejection review](redirect/a02/handoff.md) and [exact complement](redirect/a02/test.txt) reassess hook-tail with calculated dispatch, alias, patch space and accepted instruction-padding comparisons. Six bytes physical [3FA2D,3FA33), PRG31 $FA1D..22 remain ambiguous between return stubs and reserve. [Leads](leads.json) updated hook-tail, none ready. 0 proposed, 0 accepted. Prior per-bank counts, execution coverage and [source verification](../commentary/verification.json) unchanged. No new gameplay or edits to map or source. Editorial audit pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 3 · disassembly handoff · pass-003

ROM classification: 100.00% (524304 / 524304 bytes classified; 0 bytes unknown).

Evidence supports 524,298 bytes. The remaining six count only under the user's batch exception. The [saved pass-002 state](state-pass-002.json) matched [pass-002](../maps/pass-002.json) exactly. Its full physical complement was `[[260653,6]]`, below the ten-byte limit. Only this interval, physical 3FA2D–3FA32 inclusive in PRG31 at $FA1D–$FA22, changed. Region 4194 records unlabeled generic Data via map.annotate with Manual provenance and zero confidence. Meaning unknown. [A02](redirect/a02/handoff.md) could not distinguish RTS stubs from reserve. The [hook-tail hypothesis](leads.json) remains unresolved. No new reachability claims, leads or experiments. Prior [gameplay](scenarios.json) and execution coverage stand.

26,386 code and 497,918 non-code including the fallback. Header 16/16 classified, each PRG and CHR bank 0–31 classified 8192/8192 with zero unknown. PRG31 now has 6,633 code and 1,559 data. All other per-bank splits match the round 2 table above.

[State](state.json) validated before and after annotation and on reload. [Export](../maps/current.json) matches [pass-003](../maps/pass-003.json). [Verification](pass-003-verification.json) confirms byte-identical rebuild. Refresh commentary for region 4194. [Toolkit issues](toolkit-issues.md) — no toolkit issues found.
