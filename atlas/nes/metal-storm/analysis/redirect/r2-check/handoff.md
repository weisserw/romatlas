# Redirect 2 • pass-002

[Plan](plan.md) and [results](results.txt) from running python3 analysis/redirect/r2-check/check.py at workspace root. Internal state equals both current and pass-002 maps. Exact physical complement [] across 393,232 bytes from offset 0, 1,109 contiguous regions, 44,809 code and 348,423 non-code. No residual banks or neighbors. Both verified leads from round 1 account for all six newly classified bytes. This redirect proposed and accepted zero bytes. Ready IDs [].

[Current source](../../../commentary/source/game.asm) and [review](../../../commentary/progress.md) cover every region. Compared with pass-001, only three existing records have changed descriptions or labels. The new fixed transfers at $E689 and $FFDD match [prior fragments and search results](../r1-fixed/results.txt) and [independent review](../../investigation.md). No new incoming edge, inline data conflict or changed consumer. Entry remains unestablished. The [earlier checks](../r1-fixed/handoff.md) still apply to the generated and unlabelled storage, indirect directories, short embedded transfer candidates and apparent audio overflow. In particular $F0A3 splits an instruction and $4F20 lies outside PRG. The two pulls at $CD32 still require the saved column and pair. A regular service call cannot supply both. Complementary branches skip $8E43 but its own crush and mask path remains coherent. The adjacent $010A1 groups and the final six metadata bytes remain non-code without confirmed field interpretations. Pair 3 demo reads can cross into fixed sprite data without changing its role. No evidence for further changes from those uncertainties.

## Shared empty frames

The previous local-grid test left two external words unexplained. With [12,13,14,15] selected at BuildSpriteList, LoadFrameTiles uses the selector at +$0D+8×pose+phase to index words at +$CD. PositionSpriteGrid and MultiplyGridSize determine the copy count. EmitSpriteGrid at $F417 hides a zero tile. [Check](check.py) compares the selectors with actual directory entries and product bytes.

* Type $59 at $C131 uses word 2 for every phase of poses 2–7. The one zero cell at $A427 (file $1A437) is also the first byte of the definition for types $03/$66.
* Types $44/$70 at $C786 use word 4 on odd phases of pose 0. The 4×2 read covers eight zeros at $A4B4–BB (file $1A4C4–CB). This is the pattern field of $A427 at +$8D, also referenced by its own word 0 for a single zero cell.

These conditional reads explain the overlaps without extending local grid storage or establishing natural use. Carry to editorial review. No structural proposal or further selector test needed.

[Scenarios](../../scenarios.json) include later areas, bosses, final transition and normal ending animation. Full credits and expert play remain unverified. The ending shortcut already reached the interpreter and further fade updates gave diminishing returns. Neither further play nor changing difficulty discriminates these storage roles. No emulator replay. [NES-01](../../toolkit-issues.md) remains a nonblocking input documentation mismatch. No new issues. Proceed to editorial audit and verification.
