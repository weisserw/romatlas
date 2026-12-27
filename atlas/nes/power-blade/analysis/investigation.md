# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 · disassembly

- Reproduction via [scenarios](scenarios.json), r1.py and probe.py. Use fresh capture names. Controller uses buttons array. Prior exploratory probes start, skip and begin used a singular button field ignored by NES so were idle. From title frame 210, start trace 6 idle 253 skip trace 7 then idle 90 showed introductory narrative. Another restore title begin trace 10 idle 94 likewise. Their aggregates also count (40 additional distinct starts across extras beyond 3678 in checklist). No RAM edits here. An earlier single 230-frame traced boot hit 60s timeout and was discarded. Zero-capacity detail drops intentional, contextual aggregates used instead. All paths local.
- NMI/Reset/IRQ vectors in last 6 physical bytes enter F35A/F186/F20A. Register preservation, PPU reset/vblank wait, IRQ acknowledgement corroborate contracts. analysis.discover_context reset slots [0,1,14,15] static budget 1200 gave 41 candidates and no diagnostics, including mapper stores. F54D sets MMC3 6/7 to Y masked then successor. Observed stable lower pairs 0/1, 2/3, 6/7, 10/11, 12/13 support bank-relative code. Fixed upper pair 14/15, variable lower slots omitted on fixed code, full transient states retained in traces. Static calls assume resident pair on return, no cross-pair inference from fixed calls. Bank 2 starts with resource words then two JMP veneers at $8018/$801B. $F35A path switches for sound, bank-specific processing and sprite generation.
- [Classification script](build1.py) uses classify.py, expand.py, gaps.py, scan.py on initial empty store only. Walks direct calls, branches, fallthrough and JMP from vectors, fetched starts, consecutive bank-front JMP veneers and contract-supported helpers. Stops at indirect transfers and removes impossible fallthrough after immediate 04 BNE at physical 1C821 and 01 BEQ at 1D601 (branch target explored conservatively for latter). No overlapping instructions or illegal stops. $C03A JMP C4F5 doubles selector, pulls JSR return address, reads low/high after call and jumps via $02. 81 dispatch arrays fit adjacent handler boundaries, shared backward targets and coherent routines with common state contracts. In particular $0400,X dispatch 88 words at physical 14290 ends exactly at $8330 handler, then $058F,X selects object substates. 147B2/BC/C8 share entries and land on object timer/init paths. Other indirect arrays include $8376 interpreter commands ($BA stream), $81A2 arithmetic variants sharing high byte, $D47D/$D483 indexed via $05EE.
- Isolated static helper evidence (physical hex) includes 4D7 conditional veneer, 595 mode initialization, 930 save/restore X through $24 into timer setup, D6A store substate and return, 139F/13B9 paired display updates, 152AD signed object displacement, 17D1D/2D complementary object bit loops, 17E27 sector mask toggle, 17E41 carry propagation, 1C528 subtract counterpart to add, 1E553 scroll writes, 1E5AB player-relative coordinates, 1F056 conditional tail branch to sector lookup, 1F489 PPU shadow update. No reachability inferred.
- checks.py/review.py compare remaining gap patterns, code-like sequences, direct references and adjacent consumers. Level banks use paired resource origins, attribute/tile runs and repeating map records, bank 6 split sprite pointers and irregular lengths, bank 8 encoded PPU rows, audio pair descending periods then repeated note commands and driver stream pointer reads. Header and CHR pattern storage determined by declared format and MMC3 writes, individual use unclaimed. Generic data includes clearly patterned non-code even where origin and exact internal partitions unresolved. 14795 is a four-value rising/saturating sequence after JMP before next dispatch target. Preserve uncertainty on precise layouts and review if counterevidence emerges.
- Map screen $9166 checks $56 against 6, $59 against 3F. Start loads $2A through $9372 identity array. $CC57 and $D321 paths use checkpoint $28 and sector $2A with three origins and seven entries each. $18=4 enters game, $4C=0 initializes room. $0404=50 selects boss-class handler via 8280, $0593=0 initializes. $ABxx sequence writes mode 8 at physical 16D05 after clearing state and resets $19/$55. Simulated result in endingLater.png. No natural boss or ending claim.
- Remaining single-byte gaps 18D1 ($98C1 bank 0), 1C4CD ($C4BD), 1CE88 ($CE78), 1E9B2 ($E9A2), all 60. No identified direct invocation or table coverage. Adjacent jump/return and next instruction/data start permit a dormant return or filler. CE79 and E9A3 arrays start one byte later. Check computed entries or explicit skip/return contracts in redirect. Literal C4BD at physical 18711 straddles opcode and operand, not a pointer. No incoming leads.

## Round 1 · pass-001 incomplete

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

Code 33641 (7797 Observed including artificial scenarios, 25844 Static), Data 97427, Text 16, Image 131072. Baseline and pass-001 validated and rebuilt byte-identically. See [verification](pass-001-verification.json), [routes](scenarios.json) and [investigation](investigation.md). Normal sector 6, assisted final gate, checkpoint, boss object and closing scene. No incoming leads. Resolve ambiguous single 60 bytes at 18D1, 1C4CD, 1CE88 and 1E9B2. No editorial completion claim. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

8 KiB physical bank counts (classified/unknown)

Header 16/0  
PRG0 8191/1  
PRG1 8192/0  
PRG2 8192/0  
PRG3 8192/0  
PRG4 8192/0  
PRG5 8192/0  
PRG6 8192/0  
PRG7 8192/0  
PRG8 8192/0  
PRG9 8192/0  
PRG10 8192/0  
PRG11 8192/0  
PRG12 8192/0  
PRG13 8192/0  
PRG14 8190/2  
PRG15 8191/1  
CHR0 8192/0  
CHR1 8192/0  
CHR2 8192/0  
CHR3 8192/0  
CHR4 8192/0  
CHR5 8192/0  
CHR6 8192/0  
CHR7 8192/0  
CHR8 8192/0  
CHR9 8192/0  
CHR10 8192/0  
CHR11 8192/0  
CHR12 8192/0  
CHR13 8192/0  
CHR14 8192/0  
CHR15 8192/0  

Correction to the traversal note above: 1D601 follows A9 01 8D 5F 04, so BEQ is **not** forced taken. This is a structural table barrier independent of flag reachability. Indexed CMP D5F3,Y at physical 1D5DA and LDA D5FA,Y at 1D5E5 pair two seven-byte arrays from 1D603 up to the return at 1D611. Jumps at 1D5B8 and 1D5E2 independently anchor 1D612. If that store actually runs, fallthrough could execute table bytes (10 09 BPL, then SECs and RTS). Investigate as a possible dual use, not evidence against the arrays. No execution of these table bytes was seen.

## Round 2 · pass-002 incomplete

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

Restored verified pass-001. [Independent check and edit](pass2.py) verified ground-attack in [leads](leads.json). Reused [scenarios](scenarios.json) and [ordinary replay](redirect/r1/verified.py) through frame 944, B for 3 at 920 then release for 6 + 15 traced. [Ground aggregates](redirect/r1/ground.json) give two hits each at D5F1, D5F3, D5FE, D5FF and D600 in [0,1,14,15], physical bank 14. Detail capacity zero, 134849 detail drops, zero aggregate drops. This establishes starts, not chronological counts of attacks. LDA #1 clears N/Z, STA preserves both, BEQ falls through and BPL +9 reaches SEC three times then existing RTS D601. Reclassified physical [1D603,1D605) and [1D60E,1D611) as Observed Code. CMP D5F3,Y and LDA D5FA,Y share the angle with seven attack frames and delays, retaining AttackLimits and RecoveryPoses as two seven-byte arrays across the slices. Static Data remains [1D605,1D60E). Connected gravity and pose paths already classified. No claim of deliberate overlap.

Retained postfight verified and isolated-60 blocked per [review](redirect/r1/review.md). No replay needed after ordinary sector 6 and assisted final encounter through mode 7 terminal screen. No changed premise for hex 60 at 18D1, 1C4CD, 1CE88, 1E9B2. Spare return and separator remain plausible at each. Reopen only with a discriminating entry or layout contract. Commentary unchanged for next worker to refresh the attack explanation and labels, then redirect.

[Verified rebuild](pass-002-verification.json) byte-identical, [map](../maps/pass-002.json) identical to internal state and current export. All 802 regions have evidence. All previous regions except split ID 584 preserved. Code 33646 including 7802 Observed (includes assisted paths) and 25844 Static. Data 97422, Text 16, Image 131072. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

| Physical bank | Code | Data incl. text/image | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header |0|16|16|0|
| PRG 0 |5528|2663|8191|1|
| PRG 1 |724|7468|8192|0|
| PRG 2 |6|8186|8192|0|
| PRG 3, 6 each |280|7912|8192|0|
| PRG 4, 5, 7, 8, 9, 13 each |0|8192|8192|0|
| PRG 10 |7168|1024|8192|0|
| PRG 11 |7062|1130|8192|0|
| PRG 12 |2020|6172|8192|0|
| PRG 14 |5634|2556|8190|2|
| PRG 15 |4944|3247|8191|1|
| CHR 0–15 each |0|8192|8192|0|

## Round 3 · pass-003 disassembly verified under explicit user override

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

262,156 bytes retain structural evidence. The remaining 4 bytes are user-authorized exceptions only. Before editing, the loaded state matched verified pass-002 and current export. The entire physical complement including header in the offset origin was exactly `[[6353,1],[115917,1],[118408,1],[125362,1]]` in decimal [offset,length] pairs, within the ten-byte limit. Applied map.annotate only there as unlabeled Manual Data of unknown meaning. Each $60 at 0x18D1, 0x1C4CD, 0x1CE88 and 0x1E9B2 could still be a spare RTS or a separator. The [prior review](redirect/r2/review.md) remains valid. The [isolated-60 lead](leads.json) remains blocked on structural evidence. Ground-attack and postfight remain verified. No research, execution or reachability change.

| Physical bank | Code | Evidence-backed data incl. text/image | Manual Data | Unknown |
|---|---:|---:|---:|---:|
| Header |0|16|0|0|
| PRG 0 |5528|2663|1|0|
| PRG 1 |724|7468|0|0|
| PRG 2 |6|8186|0|0|
| PRG 3, 6 each |280|7912|0|0|
| PRG 4, 5, 7, 8, 9, 13 each |0|8192|0|0|
| PRG 10 |7168|1024|0|0|
| PRG 11 |7062|1130|0|0|
| PRG 12 |2020|6172|0|0|
| PRG 14 |5634|2556|2|0|
| PRG 15 |4944|3247|1|0|
| CHR 0–15 each |0|8192|0|0|

Code 33,646 includes 25,844 Static and 7,802 Observed including assisted scenarios. Static Data 97,422, Text 16 and Image 131,072. All 802 prior regions preserved exactly. All 806 regions carry evidence or the explicit exception. Validation passed. Internal state, current export and [pass-003](../maps/pass-003.json) match SHA-256 ef6b8717ad706f7dfa96bd504d5a3eaebd7f0d6486ff927d098aab2590a11453. [Verified byte-identical rebuild](pass-003-verification.json), unchanged ROM and [no toolkit issues found](toolkit-issues.md). Handoff for current-source commentary on pass-003.
