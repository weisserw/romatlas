
## Round 1 · Disassembly handoff · incomplete

Verified pass-001c via run.py checkpoint and map.validate after map.save/export. See [verification](pass-001c-verification.json), [scenarios](scenarios.json), [gameplay](gameplay.md) and [toolkit issues](toolkit-issues.md) (no toolkit issues found). No incoming leads. Assembly and commentary review pending. Source generated/pass-001c/game.asm. Earlier intermediate checkpoints pass-001 and pass-001b verified byte-identical at 1312 and 9 unknown respectively.

R1 evidence is local. The static vector check in cfg.py disc used initial [0,1,30,31], budget 5000, 63 candidates with no diagnostics, all inside confirmed flow. Expanded using analysis.decode successors in cfg.py from vectors, sampled accepted fetches and supported entry contracts. The upper pair stays fixed. C134 serializes MMC1 bank n to select [2n,2n+1,30,31]. C051 and NMI sound calls use n=11. Title, password and ending use 13 via DC52/DC5A/DCD3. DD5D switches to 14 at DD6B, including demo via DFA8 and debug via E0B5. Initial demo traversal with 13 yielded invalid opcodes and overlap, corrected by inspecting this switch. Static fixed-bank views leave lower slots unspecified. Direct indexed accesses alone did not supply executable roots. Audio RTS dispatch at 84BF and 896A has bounded indices, high/low pushes and consistent target handlers. Final walk had no overlapping starts. 2346 distinct fetched physical instruction starts in scenario logs. Artificial routes prove execution only in the patched state. Trace detail discarded by design. Initial 90-frame trace with 10s timeout abandoned and superseded by selected windows.

Map scripts are historical, not resume commands. map1.py applied grouped code views, scene directories and generic noncode blocks, then close1.py and tails1.py applied narrower residuals. audit.py screened opcode continuity, scan1.py and direct dumps sampled boundaries, distributions and pointer shapes. Resource assignments rely on repeated tile planes and masks, indexed directories, recurring packed control formats and distinct bank selection in C882, D3AD, E4C8/E972 and E06B. Mixed data blocks do not specify every record or claim every byte consumed. Static classification of the broad resource spans is inferential and merits independent review. CC2A indirect dispatch and EC30 RTS dispatch resolve runs and motion including inline deltas. Two short sound tails accepted on review using repeated jumps to 84A4 (17) and matching effect variable plus split exit to 8919 or 8912 (39 jump sites clear there). No reachability claim for those tails.

Remaining question for redirect is physical 3C475, fixed C465. C464 already returns from PPU cleanup and C466 opens the queue wait routine. The second 60 lacks any identified transfer or distinct contract. Check for indirect return targets, alternate entries, or independent layout evidence. Mere adjacency and successful decoding do not distinguish code from a one-byte filler. More normal play repeats known engines. No ready leads pending. Broad gameplay included travel, password combat, later maze states and ending transition. No specific final boss or scrolling credits verified.

Physical PRG 8 KiB bank classified/unknown pairs below. Header 16/0 separate. Counted by count1.py from state.json.
ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).
Code 23869 data including header 238290
00 8192/0 | 01 8192/0 | 02 8192/0 | 03 8192/0
04 8192/0 | 05 8192/0 | 06 8192/0 | 07 8192/0
08 8192/0 | 09 8192/0 | 10 8192/0 | 11 8192/0
12 8192/0 | 13 8192/0 | 14 8192/0 | 15 8192/0
16 8192/0 | 17 8192/0 | 18 8192/0 | 19 8192/0
20 8192/0 | 21 8192/0 | 22 8192/0 | 23 8192/0
24 8192/0 | 25 8192/0 | 26 8192/0 | 27 8192/0
28 8192/0 | 29 8192/0 | 30 8191/1 | 31 8192/0
Unknown file intervals [start,end) in hex
3c475-3c476
