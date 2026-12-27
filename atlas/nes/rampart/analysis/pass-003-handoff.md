# Rampart · pass-003

This round supersedes the [pass-002 terminal status](terminal-handoff.md). Its evidence, [rejection review](redirect/r2/ledger.md) and [source review](round-2/commentary/editorial-audit.md) remain the basis for the unchanged regions.

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The user's batch exception accounts for ten bytes. The other 262,150 bytes retain their original 853 regions, including 31,445 bytes of code and 230,705 bytes of evidence-backed non-code. Observed code coverage remains 10,014 mapped bytes. See [bank counts](investigation.md) and [gameplay scenarios](scenarios.json) for the distinction between structural inference and sampled execution.

## Manual Data of unknown meaning

The user explicitly authorized waiving structural proof for exactly the following decimal physical [offset,length] pairs, including the iNES header. These were all the gaps in pass-002. The map assigns IDs 854–862 in physical order with Manual provenance and zero confidence in a data interpretation.

* C1-returns covers [106888,1], [109470,1], [110090,1], [110229,1], [110916,1], [117399,1] and [124089,1]. Neighboring exits and sprite boundaries admit both separate returns and separators.
* C1-split covers [122895,1] and [106512,2]. Under [14,13,7,15] the observed STA $05A4,X at $9FFF takes its opcode from PRG14 and its operands from PRG13. The NES-1 limitation requires consecutive physical bytes for one Code view. The generic Data annotation preserves these fragments without changing the execution finding.

Neither lead gained new evidence. The [prior review](redirect/r2/ledger.md) stands. No ready leads remain. The local [toolkit report](toolkit-issues.md) records one missing feature, with no blocking impact under this exception.

## Checkpoint

The [portable map](../maps/current.json), [internal store](state.json) and [pass-003 map](../maps/pass-003.json) share SHA-256 1700bb0977ddbbb5b5e7831b352cbdcf8199037179c4988cba78e683bec2fa41. Both validators passed. The [checkpoint rebuild](pass-003-verification.json) matched input SHA-256 8cb487ae9be993975491be5f495e3770ad79b47956ad2d174683799ed1c6d367. The [progress record](progress.md) links the sequential handoffs.

## Final acceptance

The [strict audit](../commentary/audit.json) passed across 862 regions and 1,150 units. The [commented source](../commentary/source/game.asm) at SHA-256 e54a96a8b19d03dead4c02f0f52b2c83042f981193751182fba8a3ff58d4a627 [rebuilt byte-identically](../commentary/verification.json). The [reading copy](../commentary/reading-after.asm), [editorial review](../commentary/editorial-audit.md) and [uncertainties](../commentary/uncertainties.md) reflect pass-003. This completes the workflow under the specified exception. No archive or publication was performed.
