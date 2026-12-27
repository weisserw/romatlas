# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly active

Initialized workspace, no input checkpoint or leads. Baseline pending.

## Round 1 · disassembly handoff, incomplete

Verified [baseline](baseline-verification.json), then [pass-001](pass-001-verification.json) with [47 unknown](pass1/counts.md). Complement review added PRG8 FF prefix and two alternate display transitions. [pass-001b](pass-001b-verification.json) is current. map.validate, map.save and map.export succeeded. Checkpoint validated the [map](../maps/pass-001b.json), generated [assembly](../generated/pass-001b/game.asm) and verified byte_identical true, input SHA-256 8cb487ae9be993975491be5f495e3770ad79b47956ad2d174683799ed1c6d367, map SHA-256 d85eae449a2bdee88d5538169fc668c391c84861ce7080e0fdd9b19141cbb563.

ROM classification: 99.99% (262125 / 262160 bytes classified; 35 bytes unknown).

31420 code, 230705 non-code, 846 evidenced regions, 37 labels. 10014 observed mapped bytes.

|Storage|Code|Data|Unknown|
|---|---:|---:|---:|
| Header |0|16|0|
| PRG 0 |0|8192|0|
| PRG 1 |0|8192|0|
| PRG 2 |917|7275|0|
| PRG 3 |1531|6661|0|
| PRG 4 |0|8192|0|
| PRG 5 |0|8192|0|
| PRG 6 |0|8192|0|
| PRG 7 |0|8192|0|
| PRG 8 |4522|3670|0|
| PRG 9 |533|7659|0|
| PRG 10 |5166|3026|0|
| PRG 11 |634|7558|0|
| PRG 12 |503|7689|0|
| PRG 13 |6935|1244|13|
| PRG 14 |4770|3420|2|
| PRG 15 |5909|2263|20|
| CHR total |0|131072|0|

Unclassified physical intervals [start,end) in hex, including header offsets

`1A010–1A012`, `1A188–1A189`, `1A370–1A373`, `1A6FA–1A6FD`, `1AB9E–1AB9F`, `1AE0A–1AE0B`, `1AE95–1AE96`, `1B144–1B145`, `1CA97–1CA98`, `1E00F–1E010`, `1E348–1E34B`, `1E4B6–1E4BA`, `1E752–1E753`, `1EAAF–1EABB`

 4810 sampled instruction offsets, 10017 instruction bytes including split operand.

[Scenarios](scenarios.json) contain route branches and per-sample gains. Of 10,017 sampled bytes, 9,738 were naturally executed and 279 unique to artificial scenarios. One sampled instruction spanning discontiguous banks is not representable ([NES-1](toolkit-issues.md), three unknown bytes). Tracing sampled frame windows, not full timelines. Zero aggregate drops, intentional zero detail capacity. Menu, ship battle, repair, options, two players and artificial later maps and victory visited. See [gameplay](gameplay.md), [investigation and next work](investigation.md), [empty incoming leads](leads.json). Structural evidence complete on entered ranges, descriptive commentary and source review pending. Next phase should use pass-001b. Final scratch 196 KiB, 21 GiB available.

## Round 1 · commentary active

Input pass-001b, 35 unknown, no lead IDs consumed or produced by disassembly.

## Round 1 · commentary handoff

[Current-source review](../commentary/progress.md) complete across pass-001b, 860 entries including all 14 explained unknown spans, 1,134 unit records. [Verification](../commentary/verification.json) byte_identical true, [reading copy](../commentary/reading-after.asm) refreshed. Source SHA-256 344c11e789dbf0bf2dfbe42e31d6ae8c2862dd0a646acbb2dfe09cd774259aa5. No classification, state or input changes. The pass-001b counts and complement above still apply. Static source review used the prior routes and evidence without new runtime scenarios.

[Redirect questions](leads.json) C1-joins, C1-returns and C1-interrupt open, C1-split blocked by [NES-1](toolkit-issues.md). No new toolkit findings. [Unresolved meanings](../commentary/uncertainties.md) include individual display and sound stream boundaries, exceptional pause controls and some grid states. Final editorial audit pending. Scratch 196 KiB, 21 GiB available.

## Round 1 · redirect active

Input pass-001b and commentary 344c11e7, C1-joins, C1-returns, C1-interrupt and C1-split.

## Round 1 • redirect handoff

Input and output pass-001b, map d85eae44 and current commentary 344c11e7 unchanged, previous rebuild verification stands. ROM classification: 99.99% (262125 / 262160 bytes classified; 35 bytes unknown).

[Leads](leads.json) updated C1-joins, C1-returns, C1-interrupt and C1-split. New R1-queue split from C1-returns. Ready for independent disassembly review are C1-joins (12), C1-interrupt (12), R1-queue (1), 25 proposed Static code bytes and zero accepted this phase. [Ledger and rejection review](redirect/r1/ledger.md) covers all 35, including the other seven isolated returns and three split bytes blocked by [NES-1](toolkit-issues.md). [Scenarios](scenarios.json) added failed aim shortcut and successful RAM-driven loss and continue displays plus hard ending pages by banked call. [Samples](redirect/r1/visits.txt) add no unknown PRG entry. No new toolkit finding. 21 GiB free, scratch 196 KiB. Next phase disassembly.

## Round 2 · disassembly active

Input pass-001b. Review C1-joins, C1-interrupt and R1-queue from redirect/r1/ledger.md.

## Round 2 · disassembly handoff, incomplete

pass-001b → [pass-002](../maps/pass-002.json), SHA-256 2901f8d5debfc73dce4fc6410950b768168b4085ee80e89ddabf042780402c17. [Validate, save, export](pass2/results.txt) succeeded. [Generated source](../generated/pass-002/game.asm) [verified](pass-002-verification.json) byte_identical true against unchanged input SHA-256 8cb487ae9be993975491be5f495e3770ad79b47956ad2d174683799ed1c6d367.

[Leads](leads.json) C1-joins, C1-interrupt and R1-queue verified, +12, +12 and +1 Static bytes. No new leads. [Reasoning](investigation.md) and [scenarios](scenarios.json) reuse normal and artificial routes through ending screens, no new gameplay evidence. Seven C1-returns bytes remain ambiguous. One missing feature [NES-1](toolkit-issues.md) still blocks three observed C1-split bytes. No new issues. Commentary should incorporate seven new regions, preserving the E4A9 gap and separate EAA5 restore. Scratch 196 KiB and 21 GiB free. Percentage rounds up.
ROM classification: 100.00% (262150 / 262160 bytes classified; 10 bytes unknown).

31445 code, 230705 non-code, 853 evidenced regions, 37 labels. 10014 observed mapped bytes.

|Storage|Code|Data|Unknown|
|---|---:|---:|---:|
| Header |0|16|0|
| PRG 0 |0|8192|0|
| PRG 1 |0|8192|0|
| PRG 2 |917|7275|0|
| PRG 3 |1531|6661|0|
| PRG 4 |0|8192|0|
| PRG 5 |0|8192|0|
| PRG 6 |0|8192|0|
| PRG 7 |0|8192|0|
| PRG 8 |4522|3670|0|
| PRG 9 |533|7659|0|
| PRG 10 |5166|3026|0|
| PRG 11 |634|7558|0|
| PRG 12 |503|7689|0|
| PRG 13 |6941|1244|7|
| PRG 14 |4770|3420|2|
| PRG 15 |5928|2263|1|
| CHR total |0|131072|0|

Unclassified physical intervals [start,end) in hex, including header offsets

`1A010–1A012`, `1A188–1A189`, `1AB9E–1AB9F`, `1AE0A–1AE0B`, `1AE95–1AE96`, `1B144–1B145`, `1CA97–1CA98`, `1E00F–1E010`, `1E4B9–1E4BA`

 4810 sampled instruction offsets, 10017 instruction bytes including split operand.

## Round 2 · commentary active

Input pass-002. Carry pass-001b review by physical range, recheck changed dependencies.

## Round 2 · commentary handoff

Input and output pass-002, map and state 2901f8d5 unchanged. [Prior commentary](round-1/commentary/) preserved. [Readability complete](../commentary/progress.md) across 862 entries and 1,141 units including changes for C1-joins, R1-queue and C1-interrupt. [Verification](../commentary/verification.json) byte_identical true, source aff1b6379454fa251addd802dc19cc723e32715bb755511a02537a1f9f9d0461, [reading copy](../commentary/reading-after.asm) refreshed. [Uncertainties](../commentary/uncertainties.md) and [leads](leads.json) retain seven C1-returns bytes and three C1-split bytes blocked by [NES-1](toolkit-issues.md). No new lead, runtime scenario or toolkit finding. No classified readability work deferred. Final audit pending. Scratch 196 KiB, 21 GiB free.

ROM classification: 100.00% (262150 / 262160 bytes classified; 10 bytes unknown).

## Round 2 · redirect active

Input pass-002 with updated commentary, C1-returns and C1-split residuals.

## Round 2 · redirect handoff incomplete

Input and output pass-002, map/state 2901f8d5, commentary aff1b637. [Plan](redirect/r2/plan.md), [checks](redirect/r2/check.txt), [rejection review and exact complement](redirect/r2/ledger.md). Reviewed new instructions and compared neighboring procedures, same-target call forms, embedded address hits and sprite bounds. The seven C1-returns singletons lack a distinguishing exit or non-code role. C1-split has three known instruction bytes blocked by the local NES-1 representation limit. Prior disassembly accepted 25. Redirect proposed and accepted zero, [leads](leads.json) updated with no ready items. No uncompleted promising investigation or distinct progression shortcut identified. Final audit pending. Scratch 196 KiB, 21 GiB free.

ROM classification: 100.00% (262150 / 262160 bytes classified; 10 bytes unknown).

## Round 2 · coordinator rejection review and final acceptance input

Accepted [redirect review](redirect/r2/ledger.md) for pass-002. Checked [transfer and gap results](redirect/r2/check.txt), [return pairs and sprite endpoints](redirect/r1/compared.txt), source at each boundary, [sample](redirect/r1/checks.txt) and toolkit NES mapping.rs decode_region. A178, AB8E and B134 already have complete exits. ADFA, AE85 and E4A9 follow tail transfers with no corresponding extra exit in the related call forms. E742 has a matched queue loop exit lacking in these cases. 8A87 sits outside the final counted sprite, with no terminator test or established standalone return. A repeated separator and redundant RTS both predict these singletons. Neither a live caller nor exact original layout was required. The $9FFF store has paired pulls and actual fetches under [14,13,7,15], but consecutive file offsets would consume a different bank. NES-1 is local to this instruction. No viable revised inference, untried distinct gameplay milestone or interrupted research remains. Retain ten unknown bytes. Final commentary acceptance active on pass-002.

## Round 2 · final commentary acceptance handoff

Pass-002 map/state 2901f8d5 unchanged. Commentary aff1b637 → 6a12e618. [Editorial review](../commentary/editorial-audit.md) aligned actor, scratch and sinking constants and clarified uncertain boundaries. [Audit](../commentary/audit.json) passed for 862 regions and 1,141 units, [fresh verification](../commentary/verification.json) byte_identical true and [reading copy](../commentary/reading-after.asm) refreshed. No classified reading work remains. No new or consumed leads. [C1-returns and C1-split](redirect/r2/ledger.md) remain unresolved, including [NES-1](toolkit-issues.md). Scratch 196 KiB, 21 GiB free.

ROM classification: 100.00% (262150 / 262160 bytes classified; 10 bytes unknown).

## Round 2 · terminal incomplete

[Final handoff](terminal-handoff.md) on pass-002, commentary 6a12e618. No additional leads. Confirmed input identity, baseline and checkpoint hashes, both validators, evidenced region union, exact residual lead coverage, frozen state and map, current reading copy, source verification and code unit coverage. [Archive options](../archive-options.json) account for all extra Markdown files with 10 retained and three duplicate instructions omitted. Game metadata validated. No archive execution or publication. 21 GiB free, scratch 196 KiB.

ROM classification: 100.00% (262150 / 262160 bytes classified; 10 bytes unknown).

## Round 3 · disassembly handoff · pass-003

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Complete under the user's explicit exception. Of 262,150 evidence-backed bytes, 31,445 are code and 230,705 non-code. The other 10 are Manual generic Data of unknown meaning, confidence 0 for data interpretation. All 853 prior regions are unchanged. Observed mapped coverage remains 10,014 bytes.

[Independent complement check](pass3/results.txt) matched exactly these physical decimal [offset,length] ranges including header. C1-split [106512,2], [122895,1] remains an observed STA $05A4,X across PRG14 and PRG13 under [14,13,7,15], unsupported by [NES-1](toolkit-issues.md). C1-returns [106888,1], [109470,1], [110090,1], [110229,1], [110916,1], [117399,1], [124089,1] remain ambiguous RTS or separator bytes. [Bank counts](investigation.md#round-3--pass-003--manual-exception) transfer only PRG13/14/15 gaps of 7/2/1 bytes to Manual Data. No new research, gameplay or lead resolution.

[State](state.json), [export](../maps/current.json) and [checkpoint](../maps/pass-003.json) validated and match SHA-256 1700bb0977ddbbb5b5e7831b352cbdcf8199037179c4988cba78e683bec2fa41. [Fresh rebuild](pass-003-verification.json) byte-identical to unchanged input. The [prior terminal handoff](terminal-handoff.md) and its editorial checks concern pass-002. Scratch 196 KiB, free space 21 GiB.

## Round 3 · commentary handoff

Pass-003 map and state 1700bb09 unchanged. [Pass-002 commentary](round-2/commentary/) preserved. [Readability complete](../commentary/progress.md) across 862 entries and 1,150 units. All nine Manual Data ranges now carry boundary notes and review records. [Uncertainties](../commentary/uncertainties.md) retain the observed split store under NES-1 and seven ambiguous RTS encodings. No new research, leads or pending classified reading work. [Fresh verification](../commentary/verification.json) byte_identical true, source e54a96a8. [Reading copy](../commentary/reading-after.asm) refreshed. Final editorial audit pending. Scratch 200 KiB, free space 21 GiB.

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). Includes 10 user-authorized Manual Data bytes of unknown meaning.

## Round 3 · redirect closure

Pass-003 state and map 1700bb09, commentary e54a96a8. The [accepted round 2 review](redirect/r2/ledger.md) still applies to the [same nine ranges](pass3/results.txt). C1-returns remains blocked because the seven $60 bytes fit both spare returns and separators. C1-split remains blocked by [NES-1](toolkit-issues.md) despite the observed STA $05A4,X across PRG14 $9FFF and PRG13 $A000–$A001 under [14,13,7,15]. No [lead](leads.json) added, updated or ready. No new experiments or bytes proposed or accepted in redirect. Final editorial audit pending.

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). Includes 262,150 evidence-backed bytes and 10 user-authorized Manual Data exceptions.

## Round 3 · final editorial acceptance

Pass-003 map and state 1700bb09, source e54a96a8 unchanged. [Editorial review](../commentary/editorial-audit.md) complete. [Official audit](../commentary/audit.json) passed for 862 regions and 1,150 units with a fresh byte-identical rebuild and refreshed [reading copy](../commentary/reading-after.asm). No pending editorial ranges or lead changes. C1-split remains an observed store limited by NES-1 and C1-returns retains seven ambiguous encodings. Scratch 200 KiB, free space 21 GiB.

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). Includes 262,150 evidence-backed bytes and 10 user-authorized Manual Data exceptions.

## Round 3 · terminal handoff under the authorized exception

[Pass-003 conclusions and exact ranges](pass-003-handoff.md) supersede the historical pass-002 stop. Verified all prior region records unchanged, exact Manual additions, map and store validation, frozen baseline identity, unit coverage, reading copy, strict audit and both rebuilds. [Archive options](../archive-options.json) retain the exception and game metadata, select 14 additional final documents and omit six superseded instruction copies. No archive execution, publication or cleanup. One [missing feature](toolkit-issues.md) remains local to C1-split. No new or ready leads. Scratch 200 KiB, 21 GiB free.

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). Evidence supports 262,150 bytes. The remaining 10 are user-authorized Manual Data of unknown meaning.
