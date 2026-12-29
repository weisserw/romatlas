# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1

Disassembly active from initialized workspace. No previous checkpoint or ready leads.

R1 disassembly finished. Normal Channel 1 and TV menu routes, edited Channel 5, checkpoint, boss and victory animation. Review [R1 ledger](investigation.md) for structural evidence and seven unresolved intervals, in particular the neighboring $0454 stores and mapper setter boundary. Work continues with commentary and redirect.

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


Round 1 commentary active from pass-001. Classification reported before phase transition.

Round 1 commentary complete on pass-001. All 1,588 inventory entries reviewed, including 990 named code units. Final commentary verification byte-identical and reading refreshed. Classification unchanged at 262140/262160 with 20 unknown bytes. [Handoff](../commentary/progress.md) and [questions](../commentary/uncertainties.md) cover R1-residual, R1 password glyph boundary, R1-chr-selector and R1-arc-bias. Editorial audit reserved for final acceptance.

Round 1 redirect active from pass-001 and the verified round 1 commentary. No prior redirect attempt.

Round 1 redirect r1a complete on pass-001. [Report and rejection review](redirect/r1a/report.md), [leads](leads.json), [progression](scenarios.json). Paid basketball, staff pages and extra stage visited artificially. New forced-branch scan, contact-domain comparison, CHR page matching and mapper boundary evidence. Four Static proposals, 12 unknown bytes and two-byte code→data correction. No bytes accepted in redirect. 262140/262160 classified (99.99%), seven actual gaps unchanged as above. If accepted residual [00010,00012), [007B4,007B5), [058D1,058D2), [083AD,083AF), [1EAA4,1EAA5), [1FB4B,1FB4C). Next independent disassembly review. No toolkit issues found. See [report](toolkit-issues.md).

## Round 2

Disassembly active from pass-001, r1a proposals R1a-glyphs, R1a-upper, R1a-pair, R1a-mirror.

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

Round 2 commentary active from pass-002, carrying round 1 review. Percentage reported.

Round 2 redirect active on pass-002 with refreshed commentary.

Round 2 redirect r2a complete on pass-002 with verified current-source commentary. [Rejection review](redirect/r2a/report.md), [comparison](redirect/r2a/results), [progression](scenarios.json), [leads](leads.json). Compared terminal instructions, bank origins, aliases and stack encodings including address minus one. Known comparison stubs have independent targets. Edited shop, item confirmation and Channel 3 visits show only classified starts. No proposals or acceptances. The six intervals above remain unresolved, 262152/262160 classified (99.997%). No ready leads or promising revised test left. Incomplete pending coordinator review. No toolkit issues found ([report](toolkit-issues.md)).

### Coordinator review of pass-002

Round 2 commentary on pass-002 reviewed 1,589 entries, 992 named units and refreshed reading and byte-identical verification. [Commentary handoff](../commentary/progress.md). Inspected [r2a reasoning](redirect/r2a/report.md), [comparison logic](redirect/r2a/compare.py), [results](redirect/r2a/results), [r1a transfer checks](redirect/r1a/results), physical neighborhoods and relevant source. The $8002 destination skips both EA bytes. Other bank entries do not establish a two-byte convention. Both a harmless executable prefix and literal padding fit. The six 60 bytes have neither a distinguishing register effect like the accepted mapper store nor a supported table slot like other empty handlers. The 30 selected neighboring examples cannot establish a universal rule. The last two bytes at $839D–E follow two complete wrappers and even individually have no independent contract. The tail jump before $FB3B returns elsewhere and the alternate transfer begins one byte later. The minus-one candidates intersect unrelated data or an operand, and the recovered stacked PC leads elsewhere. No independent reason to treat these short runs as non-code, no broader negative claim about computed entry or natural play. Rejection upheld for these six intervals. No actionable method remains on this evidence. Final editorial acceptance active, structural outcome incomplete.

### Terminal incomplete handoff • Rockin' Kats

ROM classification: 100.00% (262152 / 262160 bytes classified; 8 bytes unknown).

Rounding only. Pass-002 remains structurally incomplete. Physical hex bytes $00010–11, $007B4, $058D1, $083AD–AE, $1EAA4 and $1FB4B remain unresolved. 67,192 code and 194,960 non-code bytes, all 1,583 classified regions with evidence. Four [leads](leads.json) verified, none ready. [Rejection review](redirect/r2a/report.md) upheld above. Reopen on specific new evidence or a discriminating inference. [Edited and natural scenarios](scenarios.json) remain distinct.

[Checkpoint](pass-002-verification.json), internal store and portable map validated. Frozen inputs and current map match. [Editorial acceptance](../commentary/editorial-audit.md) and [audit](../commentary/audit.json) passed for 1,589 entries and 2,194 fragments. [Source](../commentary/source/game.asm) rebuilt byte-identically and matches [reading copy](../commentary/reading-after.asm). The editorial changes clarify unit boundaries without changing the residual evidence. No toolkit issues found in the [report](toolkit-issues.md).

[Archive options](../archive-options.json) account for all ten additional Markdown paths. Seven retained, only three superseded instruction copies omitted. Release evidence in [gameplay](gameplay.md). No archive, publication or cleanup performed.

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

Round 3 commentary complete on pass-003. [Handoff](../commentary/progress.md) covers all 1,589 entries, 2,194 unit fragments and 1,016 code units. Verified byte-identical with the [reading copy](../commentary/reading-after.asm) refreshed. Compared the prior source with this revision. Only the heading and six boundary explanations changed. No leads consumed or produced. Round 3 redirect closure on pass-003 will reuse the completed rejection review under the user's narrow authorization.

### Round 3 redirect closure • pass-003

Checked [pass-003](../maps/pass-003.json) in physical order. All 262,160 bytes are mapped with zero gaps or overlaps. The 1,583 prior records are unchanged. Only the six authorized Manual Data ranges above lack structural proof (eight bytes of unknown meaning). The [commentary changes](../commentary/progress.md) leave the [r2a review](redirect/r2a/report.md) intact. The skipped prefix and possible returns still lack independent evidence distinguishing instructions from literals or padding.

[r3a](leads.json) added and updated no leads. Four verified, zero ready. Reused [scenarios](scenarios.json), including the ending, credits and extra stage, preserving the distinction between edited and natural play. No new experiments or changed premises. Redirect complete under the exception. Hand off to final editorial audit.

### Round 3 terminal handoff under the authorized exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The pass-003 map covers the entire file. Structural evidence supports 262,152 bytes. The eight bytes in the six ranges recorded above count only under the user's Manual Data exception. Their meaning and code versus data status remain unresolved. [Investigation record](investigation.md) and [review](redirect/r2a/report.md) retained. No changes to prior evidence or execution claims.

Final checks validated the [state](state.json) and [export](../maps/current.json) and matched them to the [checkpoint](pass-003-verification.json) and frozen commentary inputs. Both the generated checkpoint and [commented source](../commentary/source/game.asm) rebuilt byte-identically. [Editorial acceptance](../commentary/editorial-audit.md) clarified ten placement and menu branch names. The [strict audit](../commentary/audit.json) passed all 1,589 regions and 2,194 unit fragments. Verified continuous code unit coverage, the [final source digest](../commentary/verification.json) and refreshed [reading copy](../commentary/reading-after.asm). No pending review or ready [leads](leads.json). No toolkit issues found in the [report](toolkit-issues.md).

Checked scripts/archive.py selection rules. [Options](../archive-options.json) retain the fallback and verified [game profile](gameplay.md). Of 16 additional Markdown paths, ten preserve findings and handoffs and six are superseded instruction copies. Ready for archive. No archive execution, publication, toolkit changes or cleanup.
