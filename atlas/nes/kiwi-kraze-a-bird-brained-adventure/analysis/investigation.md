# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 · easy gains

No inherited leads. [Progress and per-bank results](progress.md), [checkpoint](pass-001-verification.json), [routes and evidence](scenarios.json), [tool report](toolkit-issues.md). Current ROM size 262160, classified 262149, 11 unknown. Validated map and byte-identical assembly. State and all captures stay local.

### Reproduction and observed claims

Use python3 run.py serve, map.load, emulator.start NTSC. [Branch helper](d1/branch.py) defines buttons, frame budgets, snapshots, RAM and analysis.contexts pagination. Replay [scenarios](scenarios.json) in order with explicit held port 1 arrays. The first probe used singular button and pressed (GB example) rather than the NES array, ignored by this adapter. Hence hold is neutral including the 6-frame probe and wait at 623. A fresh route starts at reset and waits 623 frames then follows attack. Restore clears trace and reasserts all buttons on next step. No trace detail retained, counts dropped by design, aggregate_dropped zero. Initial separate 240-frame traced test timed out at 20 s and was discarded. Longer neutral intervals in productive runs often disable tracing. Per-route JSON has sampled fetch contexts, RAM, trace.summary, ending state and attempted inputs. Contexts include RAM $07FA/FD trampolines, excluded from ROM. [Map snapshot](d1/map.snap) at frame 693 [0,13,14,15] after Start, [earlier load](d1/load.snap) at 655. Session-local names rebuilt by route prefixes. First independent branch gets score and pause [map](../traces/paused.png) then [combat](../traces/attack.png).

For edited runs set RAM $04=3,7,11,15,20, player index $04C8=0, advance one operation then PC=$C38B. This is the $FAFB restart target with bank 13 at A000, resets stack, installs vectors and clears transient zero page before stage setup. [World 5](../traces/act20.png) and other run/act frames show different scenery and initialized entities. Diminishing novelty after 3 and 7 (11 adds zero new starts) led to [coordinate patches](d1/boss.py) based on $A0AF in PRG13. Set camera $50/53 and world $65/67 plus screen coordinates and protection after clean restore and stage load, without forcing boss state. Confirmed four distinct HP seeds at $8F and phase 1 at $90 and bank 12 logic. Background may be stale after coordinate teleport. [Final boss](../traces/boss20.png). Stage 15 has sentinel $8000 coordinates, treated as separate ship play. For ending from stage 20 jump to $FC1F (bank 12 tail gate at $B308, direct JSR from bank 13 $A418, no caller return needed), see final route. [Rescue](../traces/rescue.png) then saved beforeSkip, set music wait $8B=0. Stage increments to 21, then FF. Restored ending and endtransition branches show [reunion](../traces/credits.png). No natural clear claim. Further ordinary play has no identified discriminant for residuals.

### Structural checks

Vectors inspected via analysis.pointers at 131082, count 3 and effective reset [0,1,14,15]. $FF00 startup via analysis.decode/references and static analysis.discover_context budget 100. MMC3 writes limit propagation. [Static traversal](d1/scan.py) uses official lengths, physical fetches, branches, local/fixed calls with [14,15] fixed, mapper register checks and explicit entry contracts. Unresolved external slots null. $FA97 selects low slots, NMI saves/restores via shadows. Audio switch [10,9,14,15], gameplay and display gates supported by observed contexts. [Code batch](d1/apply.py) submits inspected groups with common views through map.annotate. Exact transfer tables and inline barriers are in scan.py. Each stacked dispatch has high then low pushes and RTS +1, handlers match object arrays, command cursors or per-world arena control and rejoin established paths. Audio negative command arrays bounded by high/low base separation and next handler. $B72E consumes tile text through command $87. PPU calls $EFB9/$F071/$F149 consume 7/2/6 inline bytes via adjusted stack return. $EF63/$F022/$F096 similarly adjust 6/5/5 and drive bounded PPU loops. Standalone static entries include bank 11 $A0C0 pad-controlled sprite preview, $A193 screen setup, bank 13 $A258 boss loop, $A43E slot scan with stacked escape, $A44D sprite motion. Fixed $CEAF and $E865 apply signed object coordinates, $EC26/$EF2A are parallel eight-step random scaling routines, $ECF8 sets RAM NMI trampoline and cycles CHR with controller, $EDBE/$EEAB clear OAM, $EED6 sends two nibble tiles, $FBAB/$FC2D bracket display calls with bank setup. These are role and boundary claims only.

[Data pass](d1/finish.py) uses reference hits and patterns in complementary gaps, checked for competing calls, density and surrounding terminations. Stage maps show repeated low cells and long tile runs. Audio has command and pitch arrays. Apparent calls within 0x180B3..18C86 coincide with tile/XY triples. All 256 split pointers at 180B7/181B7 address 147 packed sprites starting 182B7, two header bytes then triples and FF ending exactly at next block. Bank 8 $8C00 has 28 words to successive records with 1+7*(1+first) bytes each through 11D19 exclusive. Extra repeated seven bytes kept separate. All ranges in map are physical with header. [Report script](d1/report.py) computes union and per-bank counts.

### Redirect questions (hex file offsets)

* 14A82 and 14C18, bank 10 at $8000. Correcting the initial analogy with $9106 and $9231, BIT here would consume only two bytes of a three-byte alternate LDA, leaving $07. Follow $07C2/C3 flag writes and actual negative audio commands to discriminate a reachable alternate stream from a dormant skip, and test representation of alternate starts. Single-byte Code fails truncated instruction. See NES-001.
* 18F4C (bank 12 $AF3C), 1DE81, 1DEFA and 1EA54 fixed. Isolated RTS after unconditional jumps. Compare branch targets, minus-one dispatch and adjacent placeholders. Adjacent handlers explain some nearby RTS bytes, no direct entry yet for these.
* 1CCA6..1CCA8 fixed JMP $CCA5 enters allocation continuation after preceding tail jump. Inspect X and slot contract and matching object spawn variants to decide if independently supported alternate tail.
* 1FCA2..1FCA3 fixed F7 60 before FF span. Compare with adjacent copy loop tail and same-bank padding. Purpose and code/data unresolved. No evidence against the uniform run itself.

No unchanged failed lead queued. Prioritize control/stack evidence and representation over repeated early play. This is an ordinary handoff, not terminal exhaustion.

### Round 1 redirect

[Review and exact ledger](redirect/r1/review.md) and [combined leads](leads.json). Modelled noise command streams, paired branch bodies, emitter accounting, score suffix and stacked exits. Resolved mixed data boundaries and visited two artificial preset areas. Earlier scenario deferral for bonus areas is superseded by these visits.

## Round 2 disassembly · incomplete

ROM classification: 100.00% (262155 / 262160 bytes classified; 5 bytes unknown).

[Pass 002](../maps/pass-002.json) validated, [assembly](../generated/pass-002/game.asm) [verified byte-identical](pass-002-verification.json) to 82a9aaa2d9b390bfb9961f5f97d4ff9c370a480f846b637d5412ed36bbac0631. Map SHA-256 31c41fabae03855833732889094be13742c2ab34335122d9ed98faec9b8e4c78. 976 evidenced regions, 84 labels, 27086 code bytes. [Independent checks and outcomes](d2/review.md), [lead history](leads.json), [routes](scenarios.json). R1-BURST, COLUMN, SCORE, DEMO, CLOCK and MAPS verified Static. No new gameplay or execution claims. Reused pass-001 observed 12649 code bytes and subsequent preset evidence. R1-NOISE file 14A82 and 14C18 and R1-RET 18F4C, 1DE81 and 1DEFA remain unknown, one byte each. [Toolkit report](toolkit-issues.md) has one missing overlap feature limiting alternate views, no confirmed or suspected bugs or checkpoint blocker. 23 GiB free before and after, no scratch tree. Next phase commentary on revised source.

| Physical area | Code | Data incl. images/text | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 0 | 0 | 8192 | 0 |
| PRG 1 | 0 | 8192 | 0 |
| PRG 2 | 0 | 8192 | 0 |
| PRG 3 | 0 | 8192 | 0 |
| PRG 4 | 0 | 8192 | 0 |
| PRG 5 | 0 | 8192 | 0 |
| PRG 6 | 462 | 7730 | 0 |
| PRG 7 | 1116 | 7076 | 0 |
| PRG 8 | 0 | 8192 | 0 |
| PRG 9 | 0 | 8192 | 0 |
| PRG 10 | 5056 | 3134 | 2 |
| PRG 11 | 2195 | 5997 | 0 |
| PRG 12 | 3209 | 4982 | 1 |
| PRG 13 | 1131 | 7061 | 0 |
| PRG 14 | 7167 | 1023 | 2 |
| PRG 15 | 6750 | 1442 | 0 |
| CHR 0 | 0 | 8192 | 0 |
| CHR 1 | 0 | 8192 | 0 |
| CHR 2 | 0 | 8192 | 0 |
| CHR 3 | 0 | 8192 | 0 |
| CHR 4 | 0 | 8192 | 0 |
| CHR 5 | 0 | 8192 | 0 |
| CHR 6 | 0 | 8192 | 0 |
| CHR 7 | 0 | 8192 | 0 |
| CHR 8 | 0 | 8192 | 0 |
| CHR 9 | 0 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 0 |

## Round 3 · Disassembly complete under user exception · pass-003

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The user waived structural proof only for the five remaining bytes. Before editing, the validated state, current export and pass-002 matched. The physical complement including the header in the coordinate system was exactly `[[84610,1],[85016,1],[102220,1],[122497,1],[122618,1]]` in decimal offset and length pairs, within the ten-byte cap. Each received its own unlabeled generic Data annotation via map.annotate with Manual provenance, zero confidence and unknown meaning (IDs 993–997).

| PRG bank | Physical offsets (hex) | Evidence-backed bytes | Manual exceptions | Classified | Unknown |
|---|---|---:|---:|---:|---:|
| 10 | 14A82, 14C18 | 8190 | 2 | 8192 | 0 |
| 12 | 18F4C | 8191 | 1 | 8192 | 0 |
| 14 | 1DE81, 1DEFA | 8190 | 2 | 8192 | 0 |
| Each other PRG bank and each CHR bank (8 KiB) | unchanged | 8192 | 0 | 8192 | 0 |
| Header | unchanged | 16 | 0 | 16 | 0 |

262155 bytes retain structural evidence and five count only by authorization. Totals are 27086 Code and 235074 non-code including 136106 Data (136101 supported and five exceptions), 98304 Image and 664 Text. Execution coverage is unchanged. Reused [scenarios](scenarios.json) and [prior review](redirect/r2/review.md). [R1-NOISE and R1-RET](leads.json) remain unresolved as interpretations. The two possible BIT skips overlap normal loads ([NES-001](toolkit-issues.md)). The three possible RTS entries lack independent structural support. No new reachability or non-code evidence.

Validated before and after annotation, saved state and exported the current map. Both match [pass-003](../maps/pass-003.json), preserving all 976 earlier regions exactly. The [checkpoint rebuild](pass-003-verification.json) was byte-identical and the input SHA-256 still matches workspace.json. Hand off 981 regions to commentary for pass-003 review. Prior editorial acceptance applies to pass-002. No new toolkit issues. 23 GiB free.
