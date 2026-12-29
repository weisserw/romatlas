# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## R1 disassembly evidence

No incoming leads. [Replay](r1/play.py) and [scenarios](scenarios.json) give frame budgets, exact button replacements including empty releases, RAM patches, snapshots and end states. Per-call cap is 100 million ticks and 30 seconds with 4-frame traced or 28-frame untraced chunks. [Trace log](r1/trace.log) lists window endpoint banks, unique starts and dropped aggregates. Detail deliberately discarded at capacity zero. No aggregate losses, no budget stops in accepted replay. Preliminary 140-frame full tracing and a 430-frame idle step timed out. A preliminary aggregate reader treated a repeated terminal offset as another page. Discarded these probes, fixed pagination and shortened steps for the clean replay. Captures use fresh filenames. For replay in this workspace choose a fresh scratch prefix. All script ROM reads are immutable.

- **R1-route verified.** Selector snapshot [5,6,14,15]. Down for 3 frames then neutral 10 took RAM $0108 from zero to one. Bank 5 $8941–$8960 wraps among seven rows. Bank 5 $8B99 and bank 4 $83EE–$842E support $0102=FF, $0108=04 and checkpoint $0103=40. Active game [4,5,14,15]. Reached stage 5 outdoors and the later industrial checkpoint. Zero-trace milestones five and check are frame/state observations only.
- **R1-boss verified artificially.** From check, stack suffix at $01F6 was BD C1 89 85 F4 EA 00 00 21 C0, showing the nested calls through $8587 and the $EAF5 bank restore over $C021. One operation advances to an instruction boundary. Restore the outer stack depth FD, select PC $8522, keep [4,5,14,15], feed the table row 26 1D 01 85 using values in scenarios. This uses the real transition handler, not a claim about traversal to the exit. State $0584 became 09 and room $0480 became 2E. Bank 2 $801F doubles $04B0=09 to select bank 3 $BB32. Its state $04B3=07 and X position $04CB=04 invoke $BF14 → $BF41. See [boss](r1/boss.png), [jump](r1/jump.png), [launch](r1/victory.png), [Moon](r1/end.png). Ending animation visited. Later credits unresolved. Bonus menu attempted, no confirmed minigame. Avoid repeating these routes without a new question.
- **R1-static verified.** JSON-RPC discovery with the three hardware vectors in [null,null,null,15], static only, default 1000 instructions completed with 53 candidates and no diagnostics. [Walk](r1/walk.py) extends this with accepted physical coverage intersected with CPU contexts, toolkit opcode lengths, known dispatch and stack contracts. No overlap, bad opcode or unresolved fetched start in [log](r1/build.log). Internal script offsets are PRG-relative, add $10 for physical. Fixed [null,null,14,15] drops unrelated switch slots. $EA95 consumes four inline bytes via stacked return plus Y and adjusts the stacked return by four. The first two bytes load MMC3 registers 6/7 in PRG mode 0. The second pair targets the indirect jump through $07FC. $EAF5 restores both slots. Temporary [5,13] text calls cannot confer arbitrary bank 13 targets for normal [5,6] menu actions. No automatic indirect jumps followed.
- [Dispatch](r1/tables.py) tests adjacent LE vectors consumed by doubled selectors and JMP ($0100), ($069F) or ($07FE). Bounds from contiguous vector run to distinct data or handler boundaries, with masks for four boss phases and 16 audio commands. Object paths reuse $26, X and $04xx indexed state, IRQ paths restore stacked registers and RTI, sound commands advance ($E6) and rejoin $88BA. $8478 uses $84A5 script selectors for either indirect transition handlers or signed scene dispatch. Natural selector domains unclaimed. Pruned impossible fallthroughs after nonzero loads at PRG $603E, $A115, ORA #8 at $1C6AC and nonnegative APU index at $189B9.
- Static isolated routines use independent contracts. PRG $1626, $2005, $59B7, $5E00, $66BB, $986E/$9884 manipulate the same indexed actor and coordinate fields as neighbors and return or tail-join. $5CE8 calls the screen init chain with an explicit bank pair then clears a display bit. $A987 tests Select after a menu draw call, $C585 supplies XY to $FF08. $12B18 updates graphics flags. $18AD8 advances the per-channel state then jumps to audio decode. Fixed $D0B7 returns a state predicate, $D4C5 shares direction handling at $D4CC, $E81F scales actor decrements and branches into adjacent logic, $F277 transforms attribute flags, $F395 advances a signed-terminated index through ($7E), $F4B9/$FE3F synchronize PPU writes with $2002. $FF28 matches consecutive tail jump stubs and targets the terminal RTS at $F419.
- [Map builder](r1/build.py) checked exact flow gaps, data operands, small constants and repeated structures. Large PRG areas show FF-separated placement rows, repeated palette and tile indices, sprite tile/flip pairs, LE pitch and pointer arrays followed by repeated audio commands. Sampled through bank interiors and checked candidate JSR/JMP or RAM write patterns for conflicts. Table labels describe roles, not guaranteed original source partitions. Header and CHR from inspect. No execution inferences from the map export or raw baseline.

### Handoff to commentary and redirect

R1-residual deferred for independent investigation. Physical $1C959 starts a plausible fixed $C949 setter for $0454 beside another store to that same address. Compare opposite-motion routines and field consumers to decide whether the six-byte unit has an independent setter contract. Physical $1EA9E follows eight proven selector bytes at CPU $EA86. Determine whether another selector pair can be distinguished from a partial mapper setter and spare returns before $EA95. Check index bounds and $A000 writer idioms separately. Physical $10 has EA EA before the bank 0 routine. Other remaining bytes are 60 after returns or a tail jump. Check aliases, table endpoints and comparable stubs. Their short lengths leave padding, data and callable entries ambiguous. Do not infer deadness. Additional play of the same routes unlikely to discriminate. Review generic ranges with nearby consumers during commentary, especially composite sprite records and bank-pair transitions. These are structural hypotheses with Static confidence 0.97, Observed 1.0 for fetches.

ROM classification: 99.99% (262140 / 262160 bytes classified; 20 bytes unknown).

Incomplete. All 1581 annotated regions have evidence. Sampled execution includes artificial runs and covers 4,534 ROM opcode starts. Observed bytes include operands. Full commentary and editorial review pending.

| Physical section | Code | Data incl. CHR | Classified | Unknown | Observed code |
|---|---:|---:|---:|---:|---:|
| iNES | 0 | 16 | 16 | 0 | 0 |
| PRG 0 | 7140 | 1049 | 8189 | 3 | 595 |
| PRG 1 | 4692 | 3500 | 8192 | 0 | 15 |
| PRG 2 | 7138 | 1053 | 8191 | 1 | 325 |
| PRG 3 | 7591 | 601 | 8192 | 0 | 137 |
| PRG 4 | 5550 | 2640 | 8190 | 2 | 822 |
| PRG 5 | 7465 | 727 | 8192 | 0 | 440 |
| PRG 6 | 4494 | 3698 | 8192 | 0 | 158 |
| PRG 7 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 8 | 2816 | 5376 | 8192 | 0 | 0 |
| PRG 9 | 2494 | 5698 | 8192 | 0 | 1431 |
| PRG 10 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 11 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 12 | 2240 | 5952 | 8192 | 0 | 783 |
| PRG 13 | 1411 | 6781 | 8192 | 0 | 0 |
| PRG 14 | 6779 | 1407 | 8186 | 6 | 1902 |
| PRG 15 | 7374 | 810 | 8184 | 8 | 3222 |
| CHR 0–15 each (8 KiB groups) | 0 | 8192 | 8192 | 0 | 0 |
| Total | 67184 | 194956 | 262140 | 20 | 9830 |

Unknown physical file intervals, half-open, in hex. [00010,00012), [007B4,007B5), [058D1,058D2), [083AD,083AF), [1C959,1C95F), [1EA9E,1EAA5), [1FB4B,1FB4C).

No incoming leads. See [investigation](investigation.md) for R1-route, R1-boss and R1-static, [scenarios](scenarios.json) for controls and edits and [build log](r1/build.log) for validation. Baseline and [pass-001](pass-001-verification.json) rebuilt byte-identically. [State](state.json) matches [export](../maps/current.json). Frozen [map](../maps/pass-001.json) and [source](../generated/pass-001/game.asm) are local. [Toolkit report](toolkit-issues.md) — no toolkit issues found.


Round 1 redirect r1a. [Independent static review, residuals and edited progression](redirect/r1a/report.md). Four ready leads in [ledger](leads.json), including a correction. No classification edits.

### Round 2 disassembly from pass-001

Incomplete. [Validation and fetch checks](r2/build.py), [output](r2/build.log), [lead history](leads.json), [redirect evidence](redirect/r1a/report.md). All four verified structurally. No retry needed unless contrary evidence appears. Physical half-open hex offsets include iNES header.

- R1a-glyphs. [0A125,0A175) Static data. In [5,6,14,15] LDA #$51 / STA $20 leaves Z clear. D0 BD at $8113 returns to $80D2. Y starts at zero and increments through sixteen five-symbol rows, destination switches after eight. All 80 entries distinct. No competing entry. Shrunk previous code by two and upgraded the remaining 83 loop bytes to Observed using [natural password replay](r2/password.json). Physical coverage counts for $80C2, $80D2, $80E3, $8113 are 1,16,80,1 respectively. Context hits also include related events and were used for bank identity only.
- R1a-upper. [1C959,1C95F) fixed $C949 [?, ?,14,15]. LDA #$10 / STA $0454 / RTS matches the sole affirmative value among 16 bytes at $CB8F. Both resolved terrain reads after [9,10,14,15] calls index that array and branch on the stored result. $D79A takes nonzero to BeginFall. Exact setter between previous RTS and BMI target $C94F, analogous nearby floor helper but clobbers A,N,Z. Static only.
- R1a-pair. Extended [1EA96,1EAA0) Static fixed data. BeginTimedRise sets pose $13, TrackBAction supplies $16–1D. Every such $E9FD+2*pose byte is 4. RequestChrPair uses it directly or via $E624 which is again 4. Commit clears bit 7 then doubles, reads $EA8E/8F for registers 2/3. WriteMapper preserves Y. Pages 0 and 78 fit the other pairs. Page 78 independently shares 425 and 387 matching bytes with pages 2 and 3, next closest 192. Five alternate selectors plus the following mapper routine delimit this choice. Clarified the connected pose and alternate tables without inferring global selector bounds.
- R1a-mirror. [1EAA0,1EAA4) fixed $EA90 [?, ?,14,15]. STA $A000 / RTS takes A bit 0 preserving registers and flags. IRQ split routines from $F618 explicitly store 0 and 1 to this register. InitChrPair, WriteMapper and CommitChrPair provide the local register helper context. A continuation as a sixth pair would introduce $8D unlike the first pages 0/1 and lacks support from either selector path. Static with lower confidence. No invocation claimed for either setter or fifth pair.

[Scenario checklist](scenarios.json) supersedes earlier deferral of credits and extra stage through r1a. Reused R1 final channel, checkpoint, boss and Moon, r1a basketball, staff and playable extra stage. Rechecked every r1a and R2 ROM coverage start against corrected instruction boundaries and physical bank identity. [New route](r2/play.py) and [log](r2/play.log) show natural Down → Start then A, Right, A entering [BC](r2/choose.png). No timeouts, zero aggregate loss, detail disabled. Other shop or channel choices do not discriminate the isolated residual bytes. No useful further progression shortcut identified.

Handoff to commentary and redirect. Update alphabet, terrain, pose and mapper notes. Keep the second $60 after $EA90 separate. Checked [prior rejection review](redirect/r1a/report.md) against physical neighborhoods. Each $60 sequence begins after a completed return or tail jump. Even the pair at $083AD lacks distinguishing data context, while a callable null routine is equally plausible. The bank-start EA EA could supply four cycles before $8002 or be padding. No demonstrated entry or layout distinguishes these interpretations. New selector, timing or placement evidence would be useful. Do not infer deadness or treat rounded percentage as completion.

[Verified pass-002](pass-002-verification.json) rebuilt byte-identically. [Internal state](state.json) matched [current](../maps/current.json). Frozen [map](../maps/pass-002.json) and [assembly](../generated/pass-002/game.asm). [Toolkit report](toolkit-issues.md) — no toolkit issues found. Observed column counts map bytes including operands, not all replayed instructions.

ROM classification: 100.00% (262152 / 262160 bytes classified; 8 bytes unknown).

| Physical section | Code | Data incl. CHR | Classified | Unknown | Observed code |
|---|---:|---:|---:|---:|---:|
| iNES | 0 | 16 | 16 | 0 | 0 |
| PRG 0 | 7140 | 1049 | 8189 | 3 | 595 |
| PRG 1 | 4692 | 3500 | 8192 | 0 | 15 |
| PRG 2 | 7138 | 1053 | 8191 | 1 | 325 |
| PRG 3 | 7591 | 601 | 8192 | 0 | 137 |
| PRG 4 | 5550 | 2640 | 8190 | 2 | 822 |
| PRG 5 | 7463 | 729 | 8192 | 0 | 523 |
| PRG 6 | 4494 | 3698 | 8192 | 0 | 158 |
| PRG 7 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 8 | 2816 | 5376 | 8192 | 0 | 0 |
| PRG 9 | 2494 | 5698 | 8192 | 0 | 1431 |
| PRG 10 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 11 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 12 | 2240 | 5952 | 8192 | 0 | 783 |
| PRG 13 | 1411 | 6781 | 8192 | 0 | 0 |
| PRG 14 | 6785 | 1407 | 8192 | 0 | 1902 |
| PRG 15 | 7378 | 812 | 8190 | 2 | 3222 |
| CHR 0–15 each (8 KiB groups) | 0 | 8192 | 8192 | 0 | 0 |
| Total | 67192 | 194960 | 262152 | 8 | 9913 |

Unknown physical file intervals, half-open, in hex. [00010,00012), [007B4,007B5), [058D1,058D2), [083AD,083AF), [1EAA4,1EAA5), [1FB4B,1FB4C).

## Round 3 disassembly • pass-003 from terminal pass-002

The user authorized a structural evidence exception only for the exact remaining physical gaps, capped at ten bytes. The [preserved internal state](r3/pre-state.json) matched the starting export and [pass-002](../maps/pass-002.json) byte for byte. The [script](r3/apply.py) verified the input digest and eight-byte physical complement before map.annotate. [Validation log](r3/verification.log).

| Decimal offset | Length | Physical hex, end excluded | PRG | Unresolved alternatives |
|---:|---:|---|---:|---|
| 16 | 2 | [00010,00012) | 0 | NOP prefix or padding |
| 1972 | 1 | [007B4,007B5) | 0 | RTS or literal |
| 22737 | 1 | [058D1,058D2) | 2 | RTS or literal |
| 33709 | 2 | [083AD,083AF) | 4 | Independent RTS entries or literal bytes |
| 125604 | 1 | [1EAA4,1EAA5) | 15 | Second RTS after mapper helper or literal |
| 129867 | 1 | [1FB4B,1FB4C) | 15 | RTS after tail jump or literal |

The [prior review](redirect/r2a/report.md) stands. Entry at $8002 skips both NOPs. Neighboring returns and jumps leave the six $60 bytes ambiguous. Six unlabeled generic Data regions (IDs 1584–1589) carry Manual provenance, confidence 0 and unknown meaning. No proof of non-code or reachability follows. All 1,583 prior regions survived unchanged.

**Map coverage under the authorized exception**

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

**Evidence-backed structural coverage remains incomplete**

ROM classification: 100.00% (262152 / 262160 bytes classified; 8 bytes unknown).

The latter percentage rounds up. Evidence supports 67,192 code and 194,960 other bytes. Map data includes the eight manual bytes. Observed code includes instruction operands. Banks count physical intersections of regions with 8 KiB groups.

| Section | Code | Map data | Manual subset | Mapped | Map unknown | Observed code |
|---|---:|---:|---:|---:|---:|---:|
| iNES | 0 | 16 | 0 | 16 | 0 | 0 |
| PRG 0 | 7140 | 1052 | 3 | 8192 | 0 | 595 |
| PRG 1 | 4692 | 3500 | 0 | 8192 | 0 | 15 |
| PRG 2 | 7138 | 1054 | 1 | 8192 | 0 | 325 |
| PRG 3 | 7591 | 601 | 0 | 8192 | 0 | 137 |
| PRG 4 | 5550 | 2642 | 2 | 8192 | 0 | 822 |
| PRG 5 | 7463 | 729 | 0 | 8192 | 0 | 523 |
| PRG 6 | 4494 | 3698 | 0 | 8192 | 0 | 158 |
| PRG 7 | 0 | 8192 | 0 | 8192 | 0 | 0 |
| PRG 8 | 2816 | 5376 | 0 | 8192 | 0 | 0 |
| PRG 9 | 2494 | 5698 | 0 | 8192 | 0 | 1431 |
| PRG 10 | 0 | 8192 | 0 | 8192 | 0 | 0 |
| PRG 11 | 0 | 8192 | 0 | 8192 | 0 | 0 |
| PRG 12 | 2240 | 5952 | 0 | 8192 | 0 | 783 |
| PRG 13 | 1411 | 6781 | 0 | 8192 | 0 | 0 |
| PRG 14 | 6785 | 1407 | 0 | 8192 | 0 | 1902 |
| PRG 15 | 7378 | 814 | 2 | 8192 | 0 | 3222 |
| CHR 0–15 each | 0 | 8192 | 0 | 8192 | 0 | 0 |
| Total | 67192 | 194968 | 8 | 262160 | 0 | 9913 |

No new gameplay or research. All four [leads](leads.json) remain verified and none ready. Existing [scenarios](scenarios.json) stand. The validated [internal state](state.json), [current export](../maps/current.json) and [frozen map](../maps/pass-003.json) match. [Generated assembly](../generated/pass-003/game.asm) rebuilt [byte-identically](pass-003-verification.json). [Toolkit report](toolkit-issues.md) — no toolkit issues found. No blockers.

Round 3 disassembly handoff to commentary on pass-003. Refresh source and review the six ranges while retaining their ambiguity and prior editorial history.
