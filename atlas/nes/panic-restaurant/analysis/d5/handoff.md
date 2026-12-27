## Round 5 disassembly incomplete

Verified r4-panel-withdraw on pass-004. Superseded r1-alternate only at file $1B1D7, PRG 13 $B1C7 in [?,13,?,?]. Shortened Static region 1253 from 375 to 374 bytes through file $1B1D6. All other regions and views unchanged. Validated and saved state, exported current map and verified a byte-identical [pass-005](../pass-005-verification.json).

Reproduced the [panel audit](audit.txt) and independently [checked](apply.py) raw branch encodings and direct transfers ([results](results.txt)). Even allowing arbitrary instruction boundaries, no local relative branch encodes this target. The three absolute transfers at $06F00, $06F07 and $06F75 execute in the bank 3 window under the mapped contract. Phase $B133 calls $B1B7 with saved $B145. The palette load masks to 32 entries beginning at $B1C8. JMP $A074 enters ADC with palette A, bypassing CLC and LDA. Under unchanged upper mapping and ordinary nonoverlapping queue operation, $A633 balances its temporary push and inner calls, returning to $B146. No supported reason to resume at $B1C7. A computed entry remains possible. The lone 60 fits a redundant return or spare data, without enough structure to choose either.

Retain r2-17d50-open, r2-195c2-open and r2-1fc07-open as blocked per [R4 comparison](../redirect/r4/handoff.md). Removing an unsupported analogy adds no independent alignment. Reused [scenarios](../scenarios.json) including ordinary street play and artificial boss, balloon duel, reels, credits and final message. No new execution claims or edits to running state. Forcing entry cannot distinguish these roles. Next full commentary should retire ReturnFromPanel, preserve the uncertain service description and review the raw gap. Redirect can reconsider on independent exit alignment, bank-correct reference or non-code evidence. No toolkit issues found ([report](../toolkit-issues.md)).

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

[Bank and execution totals](counts.md)
