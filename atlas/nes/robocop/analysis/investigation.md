# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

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

## Redirect 001 • pass-001 • incomplete

[Research and review](redirect/r1-layout/handoff.md) and [leads](leads.json) cover the unchanged nine intervals. Independent stack, slot, branch, parser and trailer checks support R1-wait, audio, vector, cross and job for disassembly review (7 Static bytes). No classifications accepted in redirect. Sprite, picture, HUD and cell singletons lack a distinction between redundant RTS and separator. No new observations. Unchanged 43,022 code, 219,127 non-code, 11 unknown. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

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

## Redirect 002 · pass-002 · incomplete

[Rejection review and evidence](redirect/r2-transfers/handoff.md). Four isolated $60 bytes remain ambiguous at $D51E, $14DC2, $16BA6 and $1C574. Synthetic returns, indirect jumps including wrapped inline offsets and parity comparisons yielded no distinguishing structural role. Zero ready leads or classification changes. No further supported test identified. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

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
