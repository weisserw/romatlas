# Round 2 disassembly, pass-002

ROM classification: 100.00% (262151 / 262160 bytes classified; 9 bytes unknown).

Incomplete. 43,798 code bytes and 218,353 non-code bytes. Evidence present on all 1,383 regions. All 1,381 prior records preserved.

| Physical storage | Code | Non-code | Classified | Unknown |
|---|---:|---:|---:|---:|
| iNES | 0 | 16 | 16 | 0 |
| PRG 0 | 3479 | 4710 | 8189 | 3 |
| PRG 1 | 0 | 8192 | 8192 | 0 |
| PRG 2 | 1254 | 6938 | 8192 | 0 |
| PRG 3 | 105 | 8087 | 8192 | 0 |
| PRG 4 | 3745 | 4446 | 8191 | 1 |
| PRG 5 | 0 | 8192 | 8192 | 0 |
| PRG 6 | 6997 | 1193 | 8190 | 2 |
| PRG 7 | 3314 | 4878 | 8192 | 0 |
| PRG 8 | 4608 | 3583 | 8191 | 1 |
| PRG 9 | 2222 | 5969 | 8191 | 1 |
| PRG 10 | 332 | 7860 | 8192 | 0 |
| PRG 11 | 0 | 8192 | 8192 | 0 |
| PRG 12 | 7713 | 479 | 8192 | 0 |
| PRG 13 | 6092 | 2099 | 8191 | 1 |
| PRG 14 | 3929 | 4263 | 8192 | 0 |
| PRG 15 | 8 | 8184 | 8192 | 0 |
| CHR 0–127, each 1 KiB | 0 | 1024 | 1024 | 0 |

D1-RESIDUAL remains blocked on nine isolated $60 bytes at physical file offsets $00872, $008C8, $00994, $08B86, $0C2B0, $0DA3D, $10071, $124D7, $1A225.

[Checks](d2/verify.py), [decoded instructions and cursor tests](d2/results), [counts](d2/count.py), [lead history](leads.json). Both new regions are Static with unknown entry and natural reachability. Downstream handlers, queue and sprite loop were already classified.

* C1-CONDITIONAL verified at file [$008C9,$008D0), CPU $88B9 [0,1,14,15]. PlayMode compare matches $8893 and $8A0B through BCC. Like title $83B2 in pair 2, the branch displacement is zero. Both edges reach $88C0 with stack and indices untouched. $8A06 overwrites A and renews comparison flags before testing carry, then $88D2 seals the queue. This local predicate and exact join distinguish the fragment from row words. Exclude the preceding $60.
* C1-CURSOR verified at file [$1CBB9,$1CBBC), CPU $CBA9 [null,null,14,15]. From the state after $CB88 INY before saving X, Y=5i+1 and $0A=i. For four origins the prefix and $CBAC tail yield (5,1), (10,2), (15,3), (20,4) and branch to $CB76 with X and stack intact, matching the negative-tag skip. Four increments at the same vertical wrap fork in $C3D6 and $CC86 plus the added origin update support the exact prefix. Live wrap jumps past it with the origin already advanced, reaching Y=5i+4. Substitution there would double-count. Preserve that distinction in commentary.

[R1 controls](redirect/r1-dispatch/controls) and [review](redirect/r1-dispatch/review.md) still apply. Seven post-table bytes lack selected exits, one pre-table byte lacks the guard present at analogous returns, and the adjacent return at $08B86 lacks a separate selector. An optional separator and a spare return both fit. Reopen only on a discriminating binding or structure. No new reference from these five instructions. No ordinary replay or forced PC would resolve their role on this evidence.

Reused [scenarios](scenarios.json) and [samples](redirect/r1-dispatch/samples) covering solo, versus, edited round 80, final interlude, COM trophy and test modes. No distinct boss identified. No new execution runs. Coverage remains 4,423 physical starts and 9,474 instruction bytes including operands, 5,834 controller-only and 3,640 edited-only.

Loaded state, validated, saved and exported via configured server. [Checkpoint map](../maps/pass-002.json), current map and state SHA-256 511bb59c3363930fb8b8e8758942417cf67e33b6dc71838437d93669e6a939a3. [Verification](pass-002-verification.json) passed stock validation and byte-identical [source](../generated/pass-002/game.asm) rebuild matching input SHA-256 45fdc3bb616e939708b7e3e499ac13c550e13d7a9337c440c424081975c33b1b. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Commentary unchanged on pass-001. Next review pass-002 in full, especially generated lines 1265 and 24978, before redirect. Editorial audit pending.
