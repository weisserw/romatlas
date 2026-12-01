# r02-a01 follow-up: executed-PC vs map pre-check (round 3 final acceptance)

Purpose: the round-2 redirect compared runtime coverage with Code/Static regions only; this bounded
check confirms that no executed opcode address lands in a non-Code region or mid-instruction.

Method (`pcheck.py`, result `precheck-result.json`): fresh `romatlas serve` on a scratch copy of
analysis/state.json (deleted afterwards), Instruction tracing with capacity 0 (aggregates only), then
`analysis.coverage` over all traced windows. Scenarios replayed (from analysis/scenarios.json):
S01 boot/title (260f), S02 difficulty, S03 game start room 1, S05 weapons (fire/special/select),
S04 room 1 -> 2 transition, S15 level-3 teleporter (RAM warp to room 74; trigger, warp, double flip
74 -> 75 -> 76; ~200f traced), A -> StartNextLevel -> ending (124f traced), ending text (300f traced
after 200f untraced). Setup and the tally wait ran untraced. Each executed PRG offset was checked
against maps/current.json: it must lie in a Code region and on an instruction start obtained by
decoding the region from its start (official + unofficial 6502 lengths).

Result: 4132 distinct executed PRG opcode addresses, 0 conflicts (none in Data/Image/Padding,
none mid-instruction). Classification unchanged; no new lead. Incidental observation consistent with
the round-3 comments: after the level-3 warp the tally ended with LevelEndRoomFlag already 0 in room
76 (the flag is only set for rooms 16/40), so A was accepted immediately.
