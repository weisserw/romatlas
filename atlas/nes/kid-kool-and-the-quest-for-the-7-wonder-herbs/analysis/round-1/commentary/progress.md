# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 current-source commentary

Prepared once from pass-001 with unchanged map and state 9fda49a0. No prior review credit. Reviewed the 830 code ranges, 47 classified non-code ranges and 179 unresolved gaps in the physical scaffold. review.json contains 732 named units split into 1,240 records across boundaries. All code bytes have unit coverage. No pending classified ranges. Final editorial audit remains pending.

The buildable listing covers 13,851 instructions, including distinct copies for world selectors four through six. Game.asm line numbers below refer to source/game.asm. TestJumpPress (2824) explains speed-dependent jump height, ChooseEnding (3604) the elapsed-time bands, InlineSoundJump (4482) the stack and inline addresses, RunVideoCommands (6074) literal and repeated runs, and DispatchScene (22245) the biased selector and address arrays. Branch conditions and shared destinations, RAM aliases, controller bits, OAM fields, actor arrays, voice offsets and mapper windows are symbolic. Small arithmetic literals and unresolved values remain numeric. Table operand names describe use, without asserting an extent. Some scratch fields change roles. See uncertainties.md for questions and bounded checks.

Fresh commentary verification succeeded against fdaab289fd355ffd1ea711b31b096f38f872fa999b6b9a11015aa4b2b74cdd59. Source SHA-256 7efaba8b459887e2525865ffa4a871356d34dff5c2eebc72c982e4a43fa88147. Refreshed reading-after.asm with commentary.py read. Verified source locations and code unit byte totals independently. No toolkit issues found. This review leaves classification at 107889/131088 bytes and makes no new reachability claims.
