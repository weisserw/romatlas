## Disassembly pass 003 · complete under the four-byte user exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The physical pass-002 complement including the iNES header matched exactly `[[54558,1],[85442,1],[93094,1],[116084,1]]`. The user authorized generic Data of unknown meaning for these four bytes alone. Applied via map.annotate with Manual provenance, confidence 0.5 to reflect ambiguity, no labels or execution views. The other 262,156 bytes retain their prior structural evidence. All 1,039 old regions are unchanged. The new map has 1,043 regions and 185 labels.

Each byte is $60. [Redirect 002](../redirect/r2-transfers/handoff.md) could not distinguish a standalone or redundant RTS from a resource trailer or separator. The authorization supplies no new structural or reachability proof. The [lead history](../leads.json) retains the blocked interpretations. Reconsider only with distinguishing evidence. No new research or gameplay. [Execution coverage](../scenarios.json) remains 5,989 ordinary and 2,920 additional artificial bytes.

| Lead | File offset | Length | PRG bank and CPU alias | Unresolved alternative to RTS |
|---|---:|---:|---|---|
| R1-sprite | $D51E | 1 | 6 at $B50E | Sprite resource trailer |
| R1-picture | $14DC2 | 1 | 10 at $ADB2 | Picture routine separator |
| R1-hud | $16BA6 | 1 | 11 at $AB96 | HUD routine separator |
| R1-cell | $1C574 | 1 | 14 at $C564 | Cell routine separator |

MMC3 mode 0 uses [unknown, service, 14, 15] in CPU slot order. The first three aliases use the listed service bank. The last uses fixed bank 14.

Internal and portable validation passed. [Pass-003 verification](../pass-003-verification.json) confirmed a byte-identical rebuild. State, export and checkpoint map match, SHA256 dcb4546b71b7fca15fa8bb8cd72370f6b19e006c3e7168ab040e8cadd2b18dc9. Commentary remains on pass-002 pending refresh. [Toolkit report](../toolkit-issues.md) — no toolkit issues found.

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

[Annotation script](apply.py) targets only the original pass-002 state. 21 GiB free, D1 scratch 4 KiB, no new scratch.
