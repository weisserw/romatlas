# Round 2 disassembly • pass-002 • incomplete

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

[Checkpoint](../../maps/pass-002.json) SHA-256 3c28eec771542057469edd09e0d0413d840987da1e9a940064b82253eb43e3ed. [Rebuild](../pass-002-verification.json) byte-identical. 25,343 code, 236,813 non-code. [Evidence](review.py) checks pass-001 and original image. [Annotations](annotate.py) add two Static regions. Commentary should refresh the reading copy, including comments on the following six constants. No editorial audit yet.

* R1-raid verified $25E09–25E10, CPU $9DF9–9E00, MMC1 [18,19,30,31]. $D00A returns X zero and writes $12. $9DF1 loads the result timer. $9DF4 branches directly to $9E01 or $9DF6 jumps away. Within this frame contract the fragment zeros X and the freshly sampled pad, preserves carry, masks A and joins $9E01 via both successors. That LDA overwrites A and N/Z. Steering and firing read the pad before resampling. $84DE masks a timer and branches +0 into a reload too. Together the pad operation and unusual same-bank control idiom discriminate against unexplained literals here. No caller claimed.
* R1-outcome verified $3EC65, CPU $EC55, [*,*,30,31]. The two sides of the StoryEncounter dispatch share an exact eight-byte display, wait and double RTS ending at $EC55 and $EE11. JMP at $ED83 independently identifies the second return of the latter. This functional match outweighs prefixing the following 05 03 03 03 00 00 with an unanchored $60. No second entry established in ordinary results. Neither addition leads to new code or reads an unresolved interval.

[Prior review and primary links](../redirect/r1-gaps/review.md) stand on four individual $60 gaps. A fresh control against filtering bias in review.py ignores all non-code labels and measures every interval between pass-001 code regions. All three one-byte intervals are $60, no non-$60 singleton. This strengthens the repeated-exit hypothesis independently of which data were accepted. It cannot distinguish a recurring one-byte separator from a spare RTS on its own. Unlike $EC55 there is no matching paired suffix with a separate exit established.

* R1-box $280DE [20,21,30,31] $80CE follows a complete win return. Loss jumps past it and corresponding wins elsewhere return once.
* R1-boss $2ED00 [22,23,30,31] $ACF0 lies between a tail transfer and the alternate attack entry. Both already have exits.
* R1-loss $3C1B0 [*,*,30,31] $C1A0 follows the flash path's unconditional loop jump. Expiry returns separately and the call targets $C1A1.
* R1-airship $25693 [18,19,30,31] $9683 follows two complete signed octets indexed with mask 7. Neither their ring pattern nor any return path extends here. The prior code returns before the arrays. A data trailer remains possible.

Reopen with a discriminating analogue or independent data or control evidence. Reuse [scenarios](../scenarios.json) including active boss, victory and loss. No further input test suggested by these bypasses. [Toolkit](../toolkit-issues.md) NES-001 remains nonblocking.
