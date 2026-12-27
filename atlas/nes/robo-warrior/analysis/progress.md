# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly in progress

Initialized state, no baseline or input checkpoint. No incoming leads.

## Round 1 disassembly | pass-001 | incomplete

ROM classification: 100.00% (131083 / 131088 bytes classified; 5 bytes unknown).

Counts use the physical union in the internal store. The 16-byte header is data outside PRG. Each row is one effective 8 KiB bank. Data includes Image and Text.

| PRG | Code | Data | Classified | Unknown |
|---:|---:|---:|---:|---:|
|0–6 each|0|8192|8192|0|
|7|476|7716|8192|0|
|8|6379|1813|8192|0|
|9|1947|6244|8191|1|
|10|4169|4023|8192|0|
|11|167|8025|8192|0|
|12|4076|4116|8192|0|
|13|2941|5251|8192|0|
|14|7523|669|8192|0|
|15|6002|2186|8188|4|
|Full file|33680|97403|131083|5|

No incoming leads. [Baseline](baseline-verification.json) verified once. Internal map validated, saved and exported. [Checkpoint verification](pass-001-verification.json) passed validation, fresh generation and byte comparison for [map](../maps/pass-001.json) and [source](../generated/pass-001/game.asm). Map SHA-256 9b1ec28111b817780667e8610c3bce736e6165a35222568b9aa2909959889646. 910 regions carry evidence and 81 labels precede commentary. Execution samples cover 2797 unique opcode positions spanning 5775 bytes, including 1191 positions and 2462 bytes only after edits. Other code is static. [Scenarios](scenarios.json) include ordinary movement and inventory plus edited Period 7-1, final boss and END. [Build logic](pass-001/build.py) and [context observations](pass-001/contexts.json) preserve the accepted structural batch. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

The rounded percentage leaves five open bytes. Review $13D9B (duplicate RTS) and $1F691, $1F705, $1F77D, $1F7FD (skipped INY in each sprite orientation) after commentary. [Investigation](investigation.md) records the supporting contracts, open questions and game progression limits. Preserve observations separately from static reachability. This is the first disassembly checkpoint, with full source commentary and editorial review pending.

## Round 1 — commentary in progress

Input pass-001, verified. No incoming redirect leads. Five unknown bytes remain.

## Round 1 — commentary complete | pass-001

[Commentary handoff](../commentary/progress.md) covers all classified code and data with 915 reviewed rows, 1,400 unit records and explicit boundary notes for all five unknown bytes. [Verification](../commentary/verification.json) freshly matched 131,088 bytes and [reading copy](../commentary/reading-after.asm) was refreshed. Map and state remain 9b1ec28111b817780667e8610c3bce736e6165a35222568b9aa2909959889646. [Redirect questions](../commentary/uncertainties.md) cover the possible independent return at $13D9B and the two-field skip hypothesis at $1F691, $1F705, $1F77D and $1F7FD. Whole-ROM classification remains incomplete and final editorial acceptance is pending.

## Round 1 — redirect in progress

Input pass-001 with reviewed commentary. No existing lead IDs. Investigate both residual questions.

## Round 1 redirect complete | pass-001 | incomplete

[Review and exact ledger](redirect/r01-contracts/review.md) · [leads](leads.json) · [scenarios](scenarios.json). Input state and current map SHA-256 9b1ec28111b817780667e8610c3bce736e6165a35222568b9aa2909959889646 unchanged. 131,083 of 131,088 bytes classified. Zero accepted in redirect. R001 ready for independent disassembly review of four Static INYs at $1F691, $1F705, $1F77D and $1F7FD. Every direct frame interval and the cursor, stack and flag contracts agree. No natural entry claim. R002 blocked at $13D9B after comparison of adjacent returns, vector and branch forms and boss indices. Reuse the rejection review unless evidence changes. Artificial probes added side room play and return, shop purchase and stage advance. Existing END coverage stands. Free space 21 GiB, shared scratch 464 KiB. No toolkit issues found ([report](toolkit-issues.md)). No map or source changes. Next step is disassembly review of R001 as one batch.

## Round 2 — disassembly in progress

Input pass-001, R001 ready from redirect-001. Preserve R002 review and prior scenarios.

## Round 2 disassembly | pass-002 | incomplete

ROM classification: 100.00% (131087 / 131088 bytes classified; 1 bytes unknown).

Physical union of internal regions including 16 header data bytes. PRG rows use effective 8 KiB banks.

| PRG | Code | Data | Classified | Unknown |
|---:|---:|---:|---:|---:|
|0–6 each|0|8192|8192|0|
|7|476|7716|8192|0|
|8|6379|1813|8192|0|
|9|1947|6244|8191|1|
|10|4169|4023|8192|0|
|11|167|8025|8192|0|
|12|4076|4116|8192|0|
|13|2941|5251|8192|0|
|14|7523|669|8192|0|
|15|6006|2186|8192|0|
|Full file|33684|97403|131087|1|

[R001 verified, R002 blocked](leads.json). The [independent check](pass-002/verify.py) advanced from $822A by count through 903 sprite parts, ending exactly at $8EAB. All 164 frame bases match the 244-entry directory after resolving aliases. In [12,13,14,15], the normal, vertical, horizontal and double reflection loops each consume Y, X and tile. After Y, cursor 4+3k needs two increments to reach 6+3k. Physical $1F691/$1F705/$1F77D/$1F7FD (CPU $F681/$F6F5/$F76D/$F7ED) provide the first. Both X rejection branches target the second. EmitSprite preserves Y and its caller jumps past both. DEC replaces N/Z before BNE, then another part refreshes registers or the exit restores the stacked page and returns. A one-byte separator would reproduce the exact missing operation inside each loop. Accepted as Static code at 0.96 confidence with no entry claim. Connected paths already mapped.

[Prior rejection review](redirect/r01-contracts/review.md) and [reproduced checks](redirect/r01-contracts/check.txt) stand for $13D9B, CPU $BD8B in [8,9,14,15]. The branch to $BD8A consumes the scan return, both seven-value operands start later and contiguous vector matches cross instructions. An isolated $60 could be an independent return or data. The new INYs only fall through locally. Reopen for independent stack, pointer or separator evidence. [Scenarios](scenarios.json) already include late play, boss, shop, side room, stage advance and END under edits plus ordinary movement and inventory. No new runtime or natural reachability claims. Pass-001 execution samples remain 2797 starts spanning 5775 bytes, 1191 starts and 2462 bytes edit-only in that sample.

All 910 prior regions preserved. 914 regions with evidence and 81 labels. [State](state.json) validated and exported, [map](../maps/pass-002.json) SHA-256 c6d0ab644ecc00a7f6f79e6883067075d364dd753b94e69d6f61b2c8fc3d0c88. [Fresh verification](pass-002-verification.json) matched all bytes from [source](../generated/pass-002/game.asm). [Toolkit report](toolkit-issues.md) — no toolkit issues found. Free 21 GiB and scratch 464 KiB before and after. Next review current commentary including the four new instructions. Editorial acceptance pending.

## Round 2 — commentary in progress

Input pass-002, R001 verified Static, R002 unresolved. Carry forward pass-001 review by physical identity.

## Round 2 commentary complete | pass-002

[Handoff](../commentary/progress.md) covers all current source, with 915 rows and 1,400 units reviewed. [Round 1](round-1/commentary/) preserved. The four R001 skip instructions are named and explained. [Verification](../commentary/verification.json) matched 131,088 bytes and the [reading copy](../commentary/reading-after.asm) is current. R002 at $13D9B remains the sole unknown. [Limitations](../commentary/uncertainties.md) and prior rejection review stand. No new structural lead. Editorial acceptance pending.

## Round 2 — redirect in progress

Input pass-002, reviewed current source. R001 verified, R002 review to check against changed source.

## Round 2 redirect | pass-002 | incomplete

[Review](redirect/r02-boundary/review.md) and [exact complement](redirect/r02-boundary/ledger.txt) from c6d0ab644ecc00a7f6f79e6883067075d364dd753b94e69d6f61b2c8fc3d0c88. 33,684 code and 97,403 data, 131,087 of 131,088 classified. No proposals or map changes. [R002](leads.json) remains blocked at physical $13D9B, CPU $BD8B in [8,9,14,15]. Beyond the prior direct scan, no implicit JSR return fits on any page. No independent stack or separator contract distinguishes an empty RTS from data. No ready leads. Reused [progression](scenarios.json) through END. [Current commentary](../commentary/progress.md) reviewed and [verified](../commentary/verification.json) byte-identical. Final editorial acceptance pending. [No toolkit issues found](toolkit-issues.md). Free 21 GiB and scratch 464 KiB. Coordinator rejection review next.

## Round 2 — coordinator rejection review and final acceptance pending

I inspected both redirect reviews, [direct edges and vector hits](redirect/r01-contracts/check.txt), [all-page ledger](redirect/r02-boundary/ledger.txt), and the [scan and table boundary](../commentary/source/game.asm#L6278). The scan's saved part index is balanced and its existing return consumes the caller's address. No ordinary JSR return can land one byte later on any page. The contiguous hits cross instructions. Those negatives do not exclude computed entry. Both seven-entry groups start after the gap and neither adjacency nor the $FF separators elsewhere identify this $60. A detached RTS would need only an assumed stack entry, whereas R001's exact operation follows independently from the three-field stride and surviving skip path. There is no comparable discriminator here for either code or generic data. The progression checklist includes END and targeted later mechanics. Further selection within the seven bosses cannot extend the two tables backward. I accept terminal exhaustion of R002 with no ready leads or productive corrected test. Final editorial acceptance follows on pass-002.

## Round 2 — terminal handoff | classification incomplete

ROM classification: 100.00% (131087 / 131088 bytes classified; 1 bytes unknown).

One unknown byte remains at physical $13D9B in bank 9. The displayed percentage rounds up. [R001 verified and R002 unresolved](leads.json), no ready leads after [rejection review](redirect/r02-boundary/review.md) and coordinator inspection above. This ends the investigation on current evidence. Reopen R002 for an independently supported entry contract or a discriminating data convention.

[Pass-002](pass-002-verification.json) is the final checkpoint. Internal and portable validation both passed. The state, current and checkpoint maps and frozen commentary inputs match c6d0ab644ecc00a7f6f79e6883067075d364dd753b94e69d6f61b2c8fc3d0c88. The 914 classified regions carry evidence for 33,684 code and 97,403 non-code bytes, including the header. Sampled execution spans 5,775 bytes. [Scenarios](scenarios.json) separate ordinary inputs and patched visits. [No toolkit issues found](toolkit-issues.md).

[Editorial acceptance](../commentary/editorial-audit.md) and [audit](../commentary/audit.json) passed with 915 reviewed ranges including the unknown and 1,400 reviewed units. [Verification](../commentary/verification.json) matches the current source hashes and all 131,088 original bytes. [Reading copy](../commentary/reading-after.asm) matches the source. [Semantic limits](../commentary/uncertainties.md) remain. [Archive options](../archive-options.json) retain both redirect plans and reviews and the earlier commentary handoff and uncertainties. Only three identical prior instruction copies are omitted. All additional Markdown accounted for. No archive or publication performed. Free disk 21 GiB, shared scratch 464 KiB.

## Round 3 disassembly | pass-003 | complete under the user exception

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

131,087 bytes have structural evidence. One byte counts only under the user's explicit batch exception. Before editing, the [pass-002 map](../maps/pass-002.json), state and export matched. Their exact physical unknown complement was `[[81307,1]]` (offset and length), below the ten-byte limit. Only physical $13D9B, bank 9, CPU $BD8B in [8,9,14,15] changed. Region 915 uses generic Data via map.annotate, provenance Manual, confidence 0.0, unknown meaning.

[R002](leads.json) remains unresolved on evidence. The [prior review](redirect/r02-boundary/review.md) and [ledger](redirect/r02-boundary/ledger.txt) show the scan returns at $BD8A and the arrays begin at $BD8C. No ordinary call return lands in the gap. The isolated $60 could still be an independent RTS or data. The exception closes map coverage only. R001 stands. No new gameplay, redirect or reachability claims. [Prior scenarios](scenarios.json) sampled 5,775 execution bytes.

Data includes the manual byte and 16 header bytes. PRG banks are 8 KiB.

| PRG | Code | Data | Of which manual exception | Unknown |
|---:|---:|---:|---:|---:|
|0–6 each|0|8192|0|0|
|7|476|7716|0|0|
|8|6379|1813|0|0|
|9|1947|6245|1|0|
|10|4169|4023|0|0|
|11|167|8025|0|0|
|12|4076|4116|0|0|
|13|2941|5251|0|0|
|14|7523|669|0|0|
|15|6006|2186|0|0|
|Header|0|16|0|0|
|Full file|33684|97404|1|0|

All 914 prior regions preserved. Internal and portable validation passed. [State](state.json), [export](../maps/current.json) and [checkpoint](../maps/pass-003.json) match SHA-256 67b66e420b02712fb4bfd161bbd2f961a6afd54b4619b12097813b30e3ae67c3. [Fresh verification](pass-003-verification.json) rebuilt all 131,088 bytes identically from [source](../generated/pass-003/game.asm). [Toolkit report](toolkit-issues.md) — no toolkit issues found. Free disk 21 GiB before and after, no new scratch. Next refresh commentary and editorial verification for pass-003.

## Round 3 commentary | pass-003

[Current-source handoff](../commentary/progress.md) and [editorial review](../commentary/editorial-audit.md) cover 915 regions and 1,400 units. Only the three boundary comments and corresponding inventory record changed from [pass-002](round-2/commentary/progress.md). R002 remains ambiguous, no leads added. [Verification](../commentary/verification.json) matched all bytes and the [reading copy](../commentary/reading-after.asm) is current. Redirect closure on pass-003 follows under the user exception.

## Round 3 redirect closure | pass-003

Confirmed 915 contiguous regions covering 131,088 bytes, zero unknown. The [checkpoint](../maps/pass-003.json), current map and state match. Both source hashes match the byte-identical [commentary verification](../commentary/verification.json).

[Leads](leads.json) remain unchanged with R001 verified, R002 blocked and none ready. The [terminal review](redirect/r02-boundary/review.md) still applies. The return at $BD8A and arrays starting at $BD8C leave physical 81307 ($13D9B, CPU $BD8B in [8,9,14,15]) unresolved between data and a separate RTS. Only the user exception counts this one byte as Manual generic Data. No new experiments or reachability claims. Next step is strict audit.

## Round 3 terminal handoff | pass-003 accepted under the user exception

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Structural evidence covers 131,087 bytes, comprising 33,684 code and 97,403 non-code bytes. The user's batch exception covers exactly `[[81307,1]]` as generic Data with Manual provenance and confidence 0.0. Physical $13D9B could still be a separate RTS. [R002](leads.json) remains unresolved on evidence. No pending leads or new reachability claims. See the [retained conclusions](investigation.md) and [prior rejection review](redirect/r02-boundary/review.md).

The coordinator confirmed that pass-003 adds only region 915 and advances the ID counter. Store and portable validation passed. The [checkpoint](pass-003-verification.json) and [commented source](../commentary/verification.json) both reproduced the original 131,088 bytes. The [strict audit](../commentary/audit.json) passed for 915 regions and 1,400 units. The [reading copy](../commentary/reading-after.asm) is current. [Editorial findings](../commentary/editorial-audit.md) and [uncertainties](../commentary/uncertainties.md) remain available.

[Archive options](../archive-options.json) preserve the game profile, fallback record, redirect plans and reviews and earlier commentary findings. Six identical prior instruction copies are marked for omission. All 25 Markdown files accounted for under the archive selection contract. No archive, deletion, toolkit change or publication performed. Free space 21 GiB. [No toolkit issues found](toolkit-issues.md).
