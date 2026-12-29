# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly, pass-001, incomplete

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

Counts from [internal state](state.json). Eight KiB physical banks, data includes header, image and text. Fetch bytes are the subset of classified code backed by sampled execution.

|Bank|Code|Data|Classified|Unknown|Fetch bytes|
|---|---:|---:|---:|---:|---:|
|Header|0|16|16|0|0|
|PRG00|3858|4334|8192|0|438|
|PRG01|1887|6305|8192|0|0|
|PRG02|0|8192|8192|0|0|
|PRG03|0|8192|8192|0|0|
|PRG04|0|8192|8192|0|0|
|PRG05|2546|5646|8192|0|112|
|PRG06|7158|1032|8190|2|2377|
|PRG07|6611|1581|8192|0|495|
|PRG08|952|7240|8192|0|823|
|PRG09|0|8192|8192|0|0|
|PRG10|2775|5417|8192|0|997|
|PRG11|0|8192|8192|0|0|
|PRG12|3203|4989|8192|0|2678|
|PRG13|303|7889|8192|0|114|
|PRG14|6143|2048|8191|1|3341|
|PRG15|5863|2328|8191|1|2992|
|CHR00|0|8192|8192|0|0|
|CHR01|0|8192|8192|0|0|
|CHR02|0|8192|8192|0|0|
|CHR03|0|8192|8192|0|0|
|CHR04|0|8192|8192|0|0|
|CHR05|0|8192|8192|0|0|
|CHR06|0|8192|8192|0|0|
|CHR07|0|8192|8192|0|0|
|CHR08|0|8192|8192|0|0|
|CHR09|0|8192|8192|0|0|
|CHR10|0|8192|8192|0|0|
|CHR11|0|8192|8192|0|0|
|CHR12|0|8192|8192|0|0|
|CHR13|0|8192|8192|0|0|
|CHR14|0|8192|8192|0|0|
|CHR15|0|8192|8192|0|0|
|Total|41299|220857|262156|4|14367|

[Pass record](pass1/record.md) covers evidence, anchors, lead outcomes and open bytes. [Routes](scenarios.json) and [trace aggregates](pass1/complete.json) distinguish normal and edited states. Internal validation and [portable map](../maps/pass-001.json) validation succeeded. [Generated assembly](../generated/pass-001/game.asm) verified byte-identically in the [checkpoint report](pass-001-verification.json). No incoming leads. [Toolkit report](toolkit-issues.md) — no toolkit issues found.


## Round 1 redirect handoff, r01

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

Incomplete. Input [pass-001](pass-001-verification.json) and [commentary 07c49eac](../commentary/verification.json). No edits to classification, map, ROM or source. No proposed or accepted bytes. [Rejection review and exact ledger](redirect/r01/review.md) and [graph audit](redirect/r01/audit.txt) examine alternatives to direct entry, including the known return peers, mode and stack contracts, independently bounded stage and graphic groups, and PRG aliases. [Leads](leads.json) added R01-0CDEA, R01-0D0D6, R01-1C174 and R01-1F891 for the corresponding singleton offsets, all blocked, none ready. [Scenarios](scenarios.json) include the final actor reveal and terminal Start gate on artificial branches. These are research samples, separate from the saved map execution counts. No remaining actionable method identified. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 disassembly handoff — pass-002

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Complete under the user's four-byte batch exception. 262156 bytes retain structural evidence. The other 4 are user-authorized generic Data with unknown meaning, Manual provenance and confidence 0.0 because their structural role is unresolved. The [pass-001 map](../maps/pass-001.json) complement including header matched exactly before map.annotate. Each range below has length one. All four $60 values could be isolated RTS instructions or standalone data. The [redirect review](redirect/r01/review.md) found no decisive contract.

|File offset|Decimal|Bank and CPU view|Prior ambiguity|Lead|
|---|---:|---|---|---|
|$0CDEA|52714|PRG06 $8DDA|Exit words end before this byte and team graphics start after it.|R01-0CDEA|
|$0D0D6|53462|PRG06 $90C6|The tail jump bypasses it and the stage array begins one byte later.|R01-0D0D6|
|$1C174|115060|PRG14 $C164|ClearDescending already returned before this gap.|R01-1C174|
|$1F891|129169|PRG15 $F881|The life mode already returned and stage clear dispatch begins next.|R01-1F891|

The [four historical leads](leads.json) remain blocked on proof. No new leads, experiments or execution claims. [Scenario evidence](scenarios.json) unchanged with 14367 sampled fetch bytes. All 1252 prior regions are unchanged. IDs 1253–1256 carry only the authorized fallback.

|Physical bank|Code|Data including fallback|Fallback|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|0|0|
|PRG00|3858|4334|0|0|
|PRG01|1887|6305|0|0|
|PRG02|0|8192|0|0|
|PRG03|0|8192|0|0|
|PRG04|0|8192|0|0|
|PRG05|2546|5646|0|0|
|PRG06|7158|1034|2|0|
|PRG07|6611|1581|0|0|
|PRG08|952|7240|0|0|
|PRG09|0|8192|0|0|
|PRG10|2775|5417|0|0|
|PRG11|0|8192|0|0|
|PRG12|3203|4989|0|0|
|PRG13|303|7889|0|0|
|PRG14|6143|2049|1|0|
|PRG15|5863|2329|1|0|
|CHR00–15 each|0|8192|0|0|
|Total|41299|220861|4|0|

[Store](state.json) and [portable checkpoint](../maps/pass-002.json) validation passed. Store, checkpoint and [current export](../maps/current.json) share SHA-256 c9f89fa2fe9b4ee9814471ebd1cde28085d3fbe78449fd87bdda8581d4cc348a. The [generated assembly](../generated/pass-002/game.asm) [rebuilt byte-identically](pass-002-verification.json). Input hash unchanged. [Toolkit report](toolkit-issues.md) — no toolkit issues found. 21 GiB free, no scratch directory. Commentary and editorial checks for pass-002 remain separate.
