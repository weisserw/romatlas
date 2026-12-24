# Investigation ledger

See the [redirect rejection review](redirect/r1/review.md) for the original structural assessment and the [manual fallback](manual-fallback.md) for the final disposition of the three residual bytes.

## Round 1 disassembly — pass-001b

ROM classification: 100.00% (262157 / 262160 bytes classified; 3 bytes unknown).

Incomplete. Header 16 data. CHR banks 0–15 each 8192 data, zero unknown. PRG physical 8 KiB counts follow.

|Bank|Code|Data|Classified|Unknown|
|---|---|---|---|---|
|0|0|8192|8192|0|
|1|0|8192|8192|0|
|2|0|8192|8192|0|
|3|0|8192|8192|0|
|4|0|8192|8192|0|
|5|0|8192|8192|0|
|6|0|8192|8192|0|
|7|0|8192|8192|0|
|8|0|8192|8192|0|
|9|3008|5184|8192|0|
|10|795|7397|8192|0|
|11|2108|6084|8192|0|
|12|855|7337|8192|0|
|13|1822|6370|8192|0|
|14|7432|759|8191|1|
|15|5915|2275|8190|2|

All 744 regions have structural evidence. Code 21935, data including text and graphics 240222. Sampled fetch coverage 10187 instruction bytes, 4626 unique starts including 4150 with natural evidence. Other code Static. No editorial review yet.

Baseline and both pass-001 and pass-001b passed validation and verified byte-identical generation. Latest [pass-001b verification](pass-001b-verification.json), [map](../maps/pass-001b.json), [source](../generated/pass-001b/game.asm). SHA256 292268616129d7984ca883cb0adf6dbacc6928472e5ea954dad10e8e775c4ce0. The initial checkpoint had six unknown bytes. A final reference check established 17FBF..17FC1 as the three difficulty cursor positions via X clamped in bank 11 DF19..DF35. Saved and exported the updated internal map. No incoming leads. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Disk 22 GiB free, no workspace scratch, 4.8 MiB traces.

### Structural basis

Physical offsets in hex. Fixed E000 reset, E087 NMI and E084 IRQ from final six bytes with power-on banks [0,1,14,15]. Static analysis.discover_context budget 1000 from those entries produced 17 candidates and indirect vector barrier. E000 clears RAM, sets SP and changes MMC3 mode, then enters 970A in bank 14 at 8000. E0B1 and E0C6 select interrupt handlers, E476 delegates mapping by target high byte to E47D or E496, with switches at A000 and C000. [Instruction ledger](round1.lst) and [classifier](classify1.py) preserve per-instruction roots and chain origins before final difficulty-table addition. Scripts are historical, not resume commands. Observed contexts come from analysis.contexts in traces/*.roots. The first supporting scenario in filename order supplies a view, not a claim that all contexts apply simultaneously. Static tuples in the ledger are decoding witnesses, only the relevant slot and fixed last bank asserted on static map entries. Direct execution evidence remains distinct from file shape.

Bounded local traversal from fetched instructions plus banked call wrappers, validated interrupt and state selectors and indirect tables. Direct branches, local jumps, calls and conventional continuations in stable windows, no undocumented-opcode or overlap conflicts. No speculative linear traversal through indirect jumps. Tables at 9734 (971C state dispatch), C06E bank 11 (player action), E60A (script with stream in $74/75 and actor X), E93F (contact via $19), F130/F162/F194/F1C6 (collision with indexed IDs and $0E) lead to consistent flag, velocity and state updates, exits and shared returns. Bank 9 D4CD drives three shelf stages and DCA0 dispatches effects. Bank 13 DE8A picks sound sequences. Independently static contracts include paired E381/E3B7 initializers resetting slot velocities and flags, E8E5..E903 paired flag changes and script operand fetch via E6BF, EC25 actor coordinate copy and X preservation, EC68..EC92 reciprocal mask and state resets, 96F9 synchronized direction flips, D774 bank 9 mismatch sound back to D699, F2D2 points $30/31 at delimiter list F1FD, F545/F57D choose coordinate pairs and invoke F671 which sets F419 output to $064A. F75A follows F686 register-save and F69D restore convention. Short state setters mirror consumers at D307 ($021C) and shelf/player flags. Caller identities remain unproven for isolated contracts.

[Survey](survey1.py), local physical samples, reference targets, contrasting opcode densities, and mapped consumers distinguish repeated non-code regions. $9883 selects speech streams, $99E4 advances across pages and $98FD writes samples. Banks 6–12 show repeated tile and compressed sequences, e.g. 9DA7 bank 12, 9DB3 bank 9 and 9F5E bank 7. DB CB in bank 12 unpacks runs to $2007. Generic blocks assert non-code only, not complete semantic layouts. CHR classified by cartridge partition and planar content. Unrecognized subformats and any future conflicting execution warrant review.

### Route evidence

[Scenarios](scenarios.json) stores replay order, exact patches, frames and gains. The title idle branch used ineffective singular button params which meant neutral. Actual experiments used port 1 buttons array, explicitly reasserted after load. Initial separate 120-frame full trace timed out at 20 seconds after 58 frames, excluded. Accepted windows used Instruction detail filter and zero capacity, intentionally dropping detail, zero aggregate drops. No step budget stops in accepted routes. See [gameplay](gameplay.md). Transition from run uses E24A exit timer, E337 outcome and E354 land count increment, D5D9 compares $04C5 to $0224 and D4AC checks six counters. Restoring land and setting $217 selects the last row at DB3C. No ROM edits. Subsequent ending waits gave only small sampled gains.

### Redirect frontier

Unknown file 1C399 (bank 14 CPU 8389) is EA before 838A initialization. 82C2 uses table 8366 indexed by actor ID minus one. Check whether type 36 fits the E93F 36-word domain including zero and whether EA could select a valid palette via 82EA. It might instead be a NOP or alignment. 1E093 (E083) is 40 after vector addresses and before IRQ trampoline. Check if a separate default RTI contract is evidenced by vector initialization or parallel arrangement. 1F13F (F12F) is 60 after JMP ED4C and before the collision handler address array. Check sibling callback tails and possible encoded indirect access. Literal PRG word searches found no E083 or F12F and no code reference to 8389. Single opcode shapes do not establish a structural role. Repetitive gameplay lacks a discriminating condition. No ready leads were supplied.

## Round 2 — pass-002

[Manual fallback](manual-fallback.md) closes the exact three gaps by user exception only. No new leads or experiments. The header has 16 classified bytes and each 8 KiB PRG and CHR block has 8192 classified, zero unknown. PRG 14 includes one manual exception and PRG 15 includes two. [Verification](pass-002-verification.json) passed byte-identically.
