# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 structural pass

No incoming leads. See [scenario checklist](scenarios.json) and [gameplay](gameplay.md). Normal and artificial context samples retained in exec-*.json. The frame checklist supersedes exploratory scripts. play1.py was interrupted during index 7 and boss1.py during index 2, with no partial results from those interrupted branches used. Completed fresh shorter routes captured both. One exploratory 380-frame continuation from frame 538 hit operation budget and was abandoned. Detail capacity zero intentionally discards individual events while retaining aggregate accepted instruction roots. Named snapshots are session-local.

**Code.** [cfg1.py](cfg1.py) records physical roots and traversal. Reset $FF90 sets stack and hardware state, NMI $FDE0 saves registers and disables rendering, IRQ $FF81 masks then RTI. Static-only discover_context from these in [0,1,14,15] hit the 80-instruction budget. Continued by local finite official-opcode CFG, ROMAtlas analysis.decode independently matched every length and start ([check1.py](check1.py)). No illegal stops, overlapping claims or missing observed roots. Physical uniqueness counts each instruction once with an observed view preferred. Additional views retained in scenario files. No execution inferred from static edges.

MMC3 $F511/$F515 switch slot 0 only. $FF25 restores after NMI sound [8,9,14,15] selected at $FEEB. $FFF4 enters main $A000 with bank 13. Stage $A798 and boss $A7BE choose via $F580 and $F589 respectively before frame wait. $A583 uses eight boss targets excluding index 8 via $A1BE. $A3BC and $A3E8 explicitly select 6 and 7, respectively. $A740/$A749/$A757, $A02D and $F16B wrappers select 10. $B9E2 selects 11 for data. Followed fixed or local calls under these contracts. No presumed arbitrary cross-window targets.

$F49B consumes JSR return and dispatches little-endian words by doubled A. 34 tables bounded by abutting handler entry, except $A586 bounded by eight-stage contract and bank 10 $8ECA by nine stage indices followed by RTS at $8EDC. Checked coherent handler paths, valid branch joins, stack returns and no code overlaps. Audio $815C masks 31 then RTS via high/low pairs at $82C8. $F413 advances stacked address by two for $F3C4, so 20 embedded words are barriers. Four additional static entries have no required natural caller. Bank 0 $98FD exactly repeats nearby $98F4 and $9913 jumps to boss loop $98A9 between two exit cases. $B411 initializes alternate coordinates in X/Y consumed immediately at $B415, parallel to $B40A jumping there. $D28A clears Y before $D28C reads ($58),Y for OAM records. $F4B1 preserves input A while zeroing $5D then forms a 16-bit product by 16 via four shifts and returns. These structural inferences are suitable for independent review.

**Data.** [class1.py](class1.py) records exact boundaries. [inspect1.py](inspect1.py) was used during development before residual annotation to screen gaps for calls and operand matches. Checked adjacent code endings, repeated layouts, indexed operands and long legal decodes. Apparent long decodes included $157CF repeating high-byte pointer runs and $1DD53 packed fields inside $DCxx-indexed data, without coherent routine paths. Stage $E959 expands 120 by 16 indices from $8923 downward using $8B24 plus page adjustments, $E842 computes eight attribute pages, and $B9F8/$B9FF index spawn lanes. Zero bank tails are generic, not a claim about padding boundaries. Audio command repetitions run from bank 8 into 9, bank 11 contains object word lists and repeated four-byte sprite offsets. Fixed parameter area $1F54A..1FDEF has stepped ramps, repeated records and many indexed operands. Generic mixed data includes unresolved substructure and no assertion every byte is consumed. No residual unknown interval found. Recheck if new code evidence conflicts.


### Round 1 results

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

40,704 code and 221,456 data including images. Observed 3,092 unique instruction starts spanning 6,545 bytes, of which 3,822 bytes had controller-only evidence. All 744 regions carry evidence and 40 have labels. Structural coverage complete pending independent review. Editorial review and readable source commentary still pending.

| Physical bank | Code | Data | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 0 | 2656 | 5536 | 0 |
| PRG 1 | 0 | 8192 | 0 |
| PRG 2 | 0 | 8192 | 0 |
| PRG 3 | 3223 | 4969 | 0 |
| PRG 4 | 3353 | 4839 | 0 |
| PRG 5 | 1886 | 6306 | 0 |
| PRG 6 | 1573 | 6619 | 0 |
| PRG 7 | 443 | 7749 | 0 |
| PRG 8 | 712 | 7480 | 0 |
| PRG 9 | 0 | 8192 | 0 |
| PRG 10 | 3281 | 4911 | 0 |
| PRG 11 | 0 | 8192 | 0 |
| PRG 12 | 2646 | 5546 | 0 |
| PRG 13 | 7514 | 678 | 0 |
| PRG 14 | 7542 | 650 | 0 |
| PRG 15 | 5875 | 2317 | 0 |
| CHR 0–127, each 1 KiB | 0 | 1024 | 0 |

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) validated and rebuilt byte-identically. Internal state and export matched. [Checkpoint map](../maps/pass-001.json) and [generated source](../generated/pass-001/game.asm). No incoming leads. See [investigation](investigation.md) for bank contracts, dispatch evidence and review priorities, [scenarios](scenarios.json) for all nine stage starts, final boss and artificial ending entry. No proof of full credits or natural late progression. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

### Redirect 1

[Control flow, stage dictionaries, audio, object lists, demo aliases and ending review](redirect/r1-bank/results.md). No missing physical classification. Five verified research leads and no proposals. Earlier ending prerequisite resolved through boss state and intact return stack.

### Pass-001 evidence clarification after redirect

The bank 1 zero run in region 27 begins at physical $3A3F. “Beyond stage records” in the original evidence describes the onset of uniform bytes only. It does not bound dictionary access. [Redirect's consumer check](redirect/r1-bank/results.md) shows the second stage uses $3A3F and $3A88 through $3A8B as tile values. Keep this interval as static data and preserve the zeros. The same report supersedes the earlier uncertainty about the two demo recordings sharing physical banks with sound and screen data.
