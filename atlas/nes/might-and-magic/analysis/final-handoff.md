# Might & Magic: Secret of the Inner Sanctum

## Terminal incomplete · pass-003

ROM classification: 100.00% (524297 / 524304 bytes classified; 7 bytes unknown).

The percentage rounds up. The NES image has 112,166 code bytes and 412,131 data bytes including the 16-byte header and 32 CHR banks of 8,192 bytes each. Each classified interval carries evidence. The observed subset totals 8,304 bytes and includes artificial execution. See [scenarios](scenarios.json) for natural movement, combat and late progression shortcuts. The Inner Sanctum sequence returned to town under edited conditions. No natural playthrough or separate credits claim.

[Round one](progress.md) and its [redirect findings](redirect/r1/findings.md) led to [nine verified leads](r2-review.md) including 56 observed BRK opcodes on the artificial invalid-save path. Follow-up [loop comparisons](redirect/r2/handoff.md) established [three more static return slots](r3-review.md). The [final rejection review](redirect/r3/handoff.md) leaves lead r1-hold unresolved. No ready leads remain. The PRG15 byte at file $1E016 is $EA. PRG29 $3B121, PRG30 $3CBD9, $3CC4B, $3CFD2, $3DAF0 and PRG31 $3E4CD are $60. A NOP or six returns are possible. None can be distinguished reliably from spacing. Reopen if an independently supported entry or parallel layout constrains those slots.

The configured binary validated both the internal state and portable map. The pass-003 checkpoint, current map, internal store and frozen commentary inputs all have SHA-256 867ad69c9957ba16bc6a6e27ab64b1cc868caa76b17fbcf156b11aa6118cccea. The checkpoint rebuilt byte-identically. See [commentary](../commentary/progress.md), [limits](../commentary/uncertainties.md) and [source verification](../commentary/verification.json). NES-01 limits direct cartridge RAM edits. The boot-path experiment used a controlled PC diversion instead.

## Physical PRG bank counts

Bank | Code | Data | Unknown
---|---:|---:|---:
0 | 5100 | 3092 | 0
1 | 5519 | 2673 | 0
2 | 5266 | 2926 | 0
3 | 4276 | 3916 | 0
4 | 4850 | 3342 | 0
5 | 3827 | 4365 | 0
6 | 4498 | 3694 | 0
7 | 4206 | 3986 | 0
8 | 4879 | 3313 | 0
9 | 4514 | 3678 | 0
10 | 3306 | 4886 | 0
11 | 4574 | 3618 | 0
12 | 1840 | 6352 | 0
13 | 1534 | 6658 | 0
14 | 928 | 7264 | 0
15 | 2434 | 5757 | 1
16 | 997 | 7195 | 0
17 | 7312 | 880 | 0
18 | 6253 | 1939 | 0
19 | 5475 | 2717 | 0
20 | 2661 | 5531 | 0
21 | 96 | 8096 | 0
22 | 5394 | 2798 | 0
23 | 1921 | 6271 | 0
24 | 0 | 8192 | 0
25 | 0 | 8192 | 0
26 | 0 | 8192 | 0
27 | 0 | 8192 | 0
28 | 0 | 8192 | 0
29 | 6844 | 1347 | 1
30 | 7432 | 756 | 4
31 | 6230 | 1961 | 1

## Editorial acceptance

The [audit](../commentary/audit.json) and standalone rebuild both passed for the current assembly. The refreshed [reading copy](../commentary/reading-after.asm) covers all 1,689 regions and 2,564 units. Uncertain field meanings retain mechanical descriptions. The seven gaps are explained in place. See [progress](progress.md) for the coordinator decision and [lead history](leads.json) for the local evidence trail.
