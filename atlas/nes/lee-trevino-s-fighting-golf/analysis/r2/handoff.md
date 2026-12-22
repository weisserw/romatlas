## Pass 002 — structural classification complete, editorial review pending

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Lead R1-C1](../leads.json) verified, +3 Static Code. [Independent check](check.py) and [results](check.log) from verified pass-001. Reset selects MMC1 control $1E, fixing banks [unknown, unknown,14,15]. Sampled five-bit writer ends at $C387 RTS. Reset JSR $C046 fixes audio entry $C38B. The sole gap at file $1C398–$1C39A inclusive in bank 14 encodes one unconditional JMP back to precisely its own start $C388. No stack or register precondition and no downstream path beyond itself. The [operand audit](../redirect/r1-c388/results.txt) finds no matching tag/pointer layout or reader. Independently decoded AND #$0F then TAX limits $C2B1 to $C2E7–$C2F6. Isolated data would require an unexplained exact origin match between these routines. Region 646 SpinForever describes behavior if entered. Interrupts may divert execution. No caller, purpose or fetch established. Reopen only with competing evidence.

[Scenarios](../scenarios.json) reused for USA, Japan, Practice, Nassau, hole 18 and edited finale through credits. No new play or patches. Putting deferred with no link to this isolated transfer. Execution unchanged at 5104 sampled instruction offsets, 10368 instruction bytes. All 645 previous regions preserved. Internal validation, save and export passed, 646 annotated regions, Code 24656, Data 106432 including header 16, Image 131072. PRG banks as code/data/unknown

    0 1263/6929/0   1 0/8192/0      2 0/8192/0      3 0/8192/0
    4 617/7575/0    5 2359/5833/0   6 617/7575/0    7 1183/7009/0
    8 0/8192/0      9 0/8192/0     10 0/8192/0     11 2299/5893/0
   12 665/7527/0   13 384/7808/0   14 7433/759/0   15 7836/356/0

CHR banks 0–15 each 8192 image bytes, zero unknown. [Verified byte-identical](../pass-002-verification.json) [map](../../maps/pass-002.json) and [assembly](../../generated/pass-002/game.asm). [Report](../toolkit-issues.md) — no toolkit issues found. Next update round 1 commentary's former gap, review current source and complete editorial gates.
