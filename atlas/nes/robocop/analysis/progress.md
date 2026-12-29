# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly active

Input is the initialized workspace, no baseline or prior leads. Separate worker assigned prompts/disassembly.txt.

## Disassembly pass 001 • incomplete

ROM classification: 100.00% (262149 / 262160 bytes classified; 11 bytes unknown).

[Verified pass-001](pass-001-verification.json) is byte-identical after internal validation, portable validation and generated assembly rebuild. Map SHA256 3c8910875aa408c5eb33398858d93b944b987b74299cda9d7390f62f4489c543. [Handoff and primary evidence index](d1/handoff.md) includes nine exact residuals and [scenarios](scenarios.json) document 5,989 naturally sampled instruction bytes plus 2,920 additional artificial bytes. 1,034 regions with evidence, 182 labels. Editorial review pending.

No incoming leads. Verified D1-flow and D1-dispatch from MMC3 selectors, vectors, trampoline banks, typed call contracts, inline barriers and sampled contexts. Verified D1-data via tile, sprite, audio and parameter layouts checked against control flow. Verified D1-progression through all stage starts, training, actor and terminal scenes. Superseded direct $7D edit with $04C7 spawn cell and restored ending CHR setup. D1-residual needs redirect review of isolated RTS bytes, wait wrapper and boundary values. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

| Bank | Code | Data and image | Unknown | Observed bytes |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 0 | 0 |
| PRG 0 | 0 | 8192 | 0 | 0 |
| PRG 1 | 0 | 8192 | 0 | 0 |
| PRG 2 | 0 | 8192 | 0 | 0 |
| PRG 3 | 0 | 8192 | 0 | 0 |
| PRG 4 | 0 | 8192 | 0 | 0 |
| PRG 5 | 0 | 8192 | 0 | 0 |
| PRG 6 | 3596 | 4595 | 1 | 941 |
| PRG 7 | 0 | 8192 | 0 | 0 |
| PRG 8 | 0 | 8192 | 0 | 0 |
| PRG 9 | 7641 | 551 | 0 | 269 |
| PRG 10 | 7573 | 617 | 2 | 360 |
| PRG 11 | 4512 | 3679 | 1 | 980 |
| PRG 12 | 4520 | 3672 | 0 | 1019 |
| PRG 13 | 2200 | 5991 | 1 | 1693 |
| PRG 14 | 6373 | 1814 | 5 | 2286 |
| PRG 15 | 6607 | 1584 | 1 | 1361 |
| CHR 0 | 0 | 8192 | 0 | 0 |
| CHR 1 | 0 | 8192 | 0 | 0 |
| CHR 2 | 0 | 8192 | 0 | 0 |
| CHR 3 | 0 | 8192 | 0 | 0 |
| CHR 4 | 0 | 8192 | 0 | 0 |
| CHR 5 | 0 | 8192 | 0 | 0 |
| CHR 6 | 0 | 8192 | 0 | 0 |
| CHR 7 | 0 | 8192 | 0 | 0 |
| CHR 8 | 0 | 8192 | 0 | 0 |
| CHR 9 | 0 | 8192 | 0 | 0 |
| CHR 10 | 0 | 8192 | 0 | 0 |
| CHR 11 | 0 | 8192 | 0 | 0 |
| CHR 12 | 0 | 8192 | 0 | 0 |
| CHR 13 | 0 | 8192 | 0 | 0 |
| CHR 14 | 0 | 8192 | 0 | 0 |
| CHR 15 | 0 | 8192 | 0 | 0 |
| Total | 43022 | 219127 | 11 | 8909 |

## Round 1 · commentary active

Input pass-001, verified identical. [Disassembly handoff](d1/handoff.md) includes D1-residual for redirect.

### Commentary 001 • verified

[Handoff](c1/handoff.md) and [readable source](../commentary/reading-after.asm) cover pass-001, 1,043 entries and 977 distinct reviewed units. [Verification](../commentary/verification.json) passed byte-identically. No new classification or runtime observations. The [nine residuals](../commentary/uncertainties.md) total eleven bytes. Final editorial audit pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 1 · redirect active

Input pass-001 and verified commentary 001. Investigate D1-residual across all nine gaps.

## Redirect 001 • pass-001 • incomplete

[Research and review](redirect/r1-layout/handoff.md) and [leads](leads.json) cover the unchanged nine intervals. Independent stack, slot, branch, parser and trailer checks support R1-wait, audio, vector, cross and job for disassembly review (7 Static bytes). No classifications accepted in redirect. Sprite, picture, HUD and cell singletons lack a distinction between redundant RTS and separator. No new observations. Unchanged 43,022 code, 219,127 non-code, 11 unknown. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 · disassembly active

Input pass-001. [R1 batch](redirect/r1-layout/handoff.md) for independent review of R1-wait, R1-audio, R1-vector, R1-cross, R1-job.

## Disassembly pass 002 • incomplete

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

[Review and evidence](d2/handoff.md) and [lead history](leads.json). Verified R1-wait by NMI and bank-zero fallthrough, R1-cross and R1-job by post-directory stub placement and synthetic returns, R1-audio and R1-vector by parser and vector barriers. Static gains of five code and two data bytes. 1039 regions with evidence and 185 labels. R1-sprite $D51E, R1-picture $14DC2, R1-hud $16BA6 and R1-cell $1C574 each retain one ambiguous return or separator. [Scenarios](scenarios.json) reused unchanged, 5,989 ordinary and 2,920 additional artificial execution bytes.

Internal and portable validation passed. [Pass-002 verification](pass-002-verification.json) byte-identical, map SHA256 26ed45cd674a1d2c5e1743141c4013237ed87cb7102e4960601c1ebb074b52f0. Commentary refresh pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

| Bank | Code | Data and image | Unknown | Observed bytes |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 0 | 0 |
| PRG 0 | 0 | 8192 | 0 | 0 |
| PRG 1 | 0 | 8192 | 0 | 0 |
| PRG 2 | 0 | 8192 | 0 | 0 |
| PRG 3 | 0 | 8192 | 0 | 0 |
| PRG 4 | 0 | 8192 | 0 | 0 |
| PRG 5 | 0 | 8192 | 0 | 0 |
| PRG 6 | 3596 | 4595 | 1 | 941 |
| PRG 7 | 0 | 8192 | 0 | 0 |
| PRG 8 | 0 | 8192 | 0 | 0 |
| PRG 9 | 7641 | 551 | 0 | 269 |
| PRG 10 | 7574 | 617 | 1 | 360 |
| PRG 11 | 4512 | 3679 | 1 | 980 |
| PRG 12 | 4520 | 3672 | 0 | 1019 |
| PRG 13 | 2200 | 5992 | 0 | 1693 |
| PRG 14 | 6377 | 1814 | 1 | 2286 |
| PRG 15 | 6607 | 1585 | 0 | 1361 |
| CHR 0 | 0 | 8192 | 0 | 0 |
| CHR 1 | 0 | 8192 | 0 | 0 |
| CHR 2 | 0 | 8192 | 0 | 0 |
| CHR 3 | 0 | 8192 | 0 | 0 |
| CHR 4 | 0 | 8192 | 0 | 0 |
| CHR 5 | 0 | 8192 | 0 | 0 |
| CHR 6 | 0 | 8192 | 0 | 0 |
| CHR 7 | 0 | 8192 | 0 | 0 |
| CHR 8 | 0 | 8192 | 0 | 0 |
| CHR 9 | 0 | 8192 | 0 | 0 |
| CHR 10 | 0 | 8192 | 0 | 0 |
| CHR 11 | 0 | 8192 | 0 | 0 |
| CHR 12 | 0 | 8192 | 0 | 0 |
| CHR 13 | 0 | 8192 | 0 | 0 |
| CHR 14 | 0 | 8192 | 0 | 0 |
| CHR 15 | 0 | 8192 | 0 | 0 |
| Total | 43027 | 219129 | 4 | 8909 |

## Round 2 · commentary active

Input verified pass-002. Preserve C1 and reconcile seven newly classified bytes and references.

## Commentary 002 · pass-002

[Handoff](c2/handoff.md) covers all 1,043 entries after preserving C1 and updating five newly classified intervals, both related directories and four residual notes. [Verified](../commentary/verification.json) byte-identical and refreshed reading copy. Classification unchanged at 43,027 code, 219,129 data and four unknown bytes. No new observations. Editorial audit pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 · redirect active

Input pass-002 and C2. Review R1-sprite, R1-picture, R1-hud and R1-cell against the accepted inferences.

## Redirect 002 · pass-002 · incomplete

[Rejection review and evidence](redirect/r2-transfers/handoff.md). Four isolated $60 bytes remain ambiguous at $D51E, $14DC2, $16BA6 and $1C574. Synthetic returns, indirect jumps including wrapped inline offsets and parity comparisons yielded no distinguishing structural role. Zero ready leads or classification changes. No further supported test identified. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 · final editorial acceptance active

Redirect finished without ready leads. Coordinator checked [transfer tests](redirect/r2-transfers/evidence.txt), [layout comparisons](redirect/r1-layout/evidence.txt), [D2 controls](d2/results.txt) and C2 source at the four gaps. The B50D sprite stop limits the list only. The ADAF long transfer serves out-of-range branches and QueuePicture already returns. RefreshAmmo and CellVramAddress both close independently before the extra opcode. No wrapped inline pointer selects these bytes. The post-directory controls supply an independent slot and stack explanation absent here. Equal opcode and parity across these four boundaries fit either spare RTS or separator. No corrected test remains on present evidence. Accept [R2 rejection review](redirect/r2-transfers/handoff.md) as structural exhaustion, pending editorial acceptance for pass-002.

## Final editorial acceptance · pass-002

[Handoff](c2/editorial/handoff.md). Corrected HUD and ammo labels, pointer and mask references and scheduling explanations. [Audit](../commentary/audit.json) passed for 1,043 entries and 1,422 records covering 977 distinct units. Fresh byte-identical verification and reading refresh passed. Classification unchanged, 43,027 code, 219,129 non-code, four unknown. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Terminal handoff · round 2 · incomplete ROM classification

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

Rounding hides four single-byte gaps. The [lead ledger](leads.json) retains R1-sprite ($D51E), R1-picture ($14DC2), R1-hud ($16BA6) and R1-cell ($1C574) for any future evidence of a distinguishing transfer, data contract or matched layout. [Redirect 002](redirect/r2-transfers/handoff.md) and the coordinator review above support stopping here. No ready leads or pending editorial ranges remain.

[Pass-002](pass-002-verification.json) matches current state, portable map and frozen commentary inputs. Coordinator revalidated both maps and checked ROM, checkpoint, [source verification](../commentary/verification.json), [editorial audit](../commentary/audit.json) and [reading copy](../commentary/reading-after.asm) against current files. Coverage remains 43,027 code and 219,129 non-code bytes. [Scenarios](scenarios.json) sampled 8,909 code bytes including 2,920 only on artificial routes. No ordinary victory claimed. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Document selection](../archive-options.json) retains the phase handoffs, investigation plans, counts and prior review conclusions. Only three superseded instruction copies are explicitly omitted. Game identity and release follow the [US cartridge record](https://nescartdb.com/profile/view/466/robocop) and the flashing fist description follows the [US manual](https://www.thegameisafootarcade.com/wp-content/uploads/2017/03/Robocop-Game-Manual.pdf). No archive, cleanup or publication performed.

## Disassembly pass 003 · complete under the four-byte user exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The physical pass-002 complement including the iNES header matched exactly `[[54558,1],[85442,1],[93094,1],[116084,1]]`. The user authorized generic Data of unknown meaning for these four bytes alone. Applied via map.annotate with Manual provenance, confidence 0.5 to reflect ambiguity, no labels or execution views. The other 262,156 bytes retain their prior structural evidence. All 1,039 old regions are unchanged. The new map has 1,043 regions and 185 labels.

Each byte is $60. [Redirect 002](redirect/r2-transfers/handoff.md) could not distinguish a standalone or redundant RTS from a resource trailer or separator. The authorization supplies no new structural or reachability proof. The [lead history](leads.json) retains the blocked interpretations. Reconsider only with distinguishing evidence. No new research or gameplay. [Execution coverage](scenarios.json) remains 5,989 ordinary and 2,920 additional artificial bytes.

| Lead | File offset | Length | PRG bank and CPU alias | Unresolved alternative to RTS |
|---|---:|---:|---|---|
| R1-sprite | $D51E | 1 | 6 at $B50E | Sprite resource trailer |
| R1-picture | $14DC2 | 1 | 10 at $ADB2 | Picture routine separator |
| R1-hud | $16BA6 | 1 | 11 at $AB96 | HUD routine separator |
| R1-cell | $1C574 | 1 | 14 at $C564 | Cell routine separator |

MMC3 mode 0 uses [unknown, service, 14, 15] in CPU slot order. The first three aliases use the listed service bank. The last uses fixed bank 14.

Internal and portable validation passed. [Pass-003 verification](pass-003-verification.json) confirmed a byte-identical rebuild. State, export and checkpoint map match, SHA256 dcb4546b71b7fca15fa8bb8cd72370f6b19e006c3e7168ab040e8cadd2b18dc9. Commentary remains on pass-002 pending refresh. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

| Bank | Code | Data and image | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 0 | 0 | 8192 | 8192 | 0 |
| PRG 1 | 0 | 8192 | 8192 | 0 |
| PRG 2 | 0 | 8192 | 8192 | 0 |
| PRG 3 | 0 | 8192 | 8192 | 0 |
| PRG 4 | 0 | 8192 | 8192 | 0 |
| PRG 5 | 0 | 8192 | 8192 | 0 |
| PRG 6 | 3596 | 4596 | 8192 | 0 |
| PRG 7 | 0 | 8192 | 8192 | 0 |
| PRG 8 | 0 | 8192 | 8192 | 0 |
| PRG 9 | 7641 | 551 | 8192 | 0 |
| PRG 10 | 7574 | 618 | 8192 | 0 |
| PRG 11 | 4512 | 3680 | 8192 | 0 |
| PRG 12 | 4520 | 3672 | 8192 | 0 |
| PRG 13 | 2200 | 5992 | 8192 | 0 |
| PRG 14 | 6377 | 1815 | 8192 | 0 |
| PRG 15 | 6607 | 1585 | 8192 | 0 |
| CHR 0 | 0 | 8192 | 8192 | 0 |
| CHR 1 | 0 | 8192 | 8192 | 0 |
| CHR 2 | 0 | 8192 | 8192 | 0 |
| CHR 3 | 0 | 8192 | 8192 | 0 |
| CHR 4 | 0 | 8192 | 8192 | 0 |
| CHR 5 | 0 | 8192 | 8192 | 0 |
| CHR 6 | 0 | 8192 | 8192 | 0 |
| CHR 7 | 0 | 8192 | 8192 | 0 |
| CHR 8 | 0 | 8192 | 8192 | 0 |
| CHR 9 | 0 | 8192 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 8192 | 0 |
| Total | 43027 | 219133 | 262160 | 0 |

[Disassembly handoff](d3/handoff.md).

## Commentary 003

[Handoff](c3/handoff.md) covers 1,043 reviewed entries, 977 distinct units and four explained Manual Data bytes of unknown meaning. Rebuild byte-identical, reading copy refreshed. Final editorial acceptance pending.

## Redirect 003

[Terminal handoff](redirect/r3-closure/handoff.md) records zero ready leads and zero unknown bytes under the four-byte exception. The four interpretations remain blocked. Final editorial acceptance pending.

## Final editorial acceptance · pass-003

[Editorial handoff](c3/editorial/handoff.md) records a passing strict audit, byte-identical rebuild and refreshed reading copy. All 1,043 entries and 977 distinct units reviewed. The four authorized Manual Data bytes retain unknown meanings.

## Round 3 · terminal handoff under the user exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Pass-002 → [pass-003](pass-003-verification.json). The 1,039 unchanged regions account for 262,156 evidence-backed bytes, including 43,027 code and 219,129 data and image bytes. The exact physical gaps in decimal offset and length pairs were `[[54558,1],[85442,1],[93094,1],[116084,1]]`. The user authorized [four Manual Data annotations](d3/handoff.md) of unknown meaning in place of structural proof. R1-sprite, R1-picture, R1-hud and R1-cell retain the same uncertainty in the [ledger](leads.json). Dispatch positions distinguish the previously accepted stubs. Neither the transfer tests nor boundary parity establish whether these four $60 bytes encode returns or separate adjacent structures. No inference of reachability. [Execution coverage](scenarios.json) remains 8,909 bytes including 2,920 additional bytes on artificial routes.

Sequential [commentary](c3/handoff.md), [redirect closure](redirect/r3-closure/handoff.md) and [editorial acceptance](c3/editorial/handoff.md) all used pass-003. No leads added or promoted. No pending review. The coordinator revalidated both maps and compared the checkpoint, current and frozen inputs. The [strict audit](../commentary/audit.json) and [fresh verification](../commentary/verification.json) match the current [source](../commentary/source/game.asm) and input ROM. The [reading copy](../commentary/reading-after.asm) matches a fresh expansion. The inventory matches every map region and covers the entire image.

[Archive options](../archive-options.json) preserve the fallback and game profile. All 33 Markdown files are accounted for under scripts/archive.py, including 18 explicit selections and six superseded instruction copies marked for omission. Rechecked [US release](https://nescartdb.com/profile/view/466/robocop) and [punch indicator](https://www.thegameisafootarcade.com/wp-content/uploads/2017/03/Robocop-Game-Manual.pdf#page=6). No archive, cleanup or publication performed. 21 GiB free, D1 scratch 4 KiB. [Toolkit report](toolkit-issues.md) — no toolkit issues found.
