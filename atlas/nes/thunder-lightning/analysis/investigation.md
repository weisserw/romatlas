# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## D1 • Thunder & Lightning • incomplete

Verified baseline then pass-001, followed by **pass-001-motion** for a label correction after checking the two-component speed calculation. Use [latest verification](pass-001-motion-verification.json), [map](../maps/current.json) and [source](../generated/pass-001-motion/game.asm). map.validate succeeded. Whole ROM rebuilt byte-identically with SHA-256 bdb3942aca1a0564ec5180d98e5a912d61ceae7706a54c6299ae174e166e67a8. Map SHA-256 0f8317016cb9bdde16375f948282372abae392a17f5c301c39d489692ff9717a. No incoming leads. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Scenarios](scenarios.json) and [gameplay](gameplay.md) cover solo, simultaneous, cloud encounter, late play, round 30 clear and Game Over. The last three use explicit RAM edits. Observed coverage in this map is 8,049 code bytes. Static structure includes copied banks, state dispatch, screen lists, stage and sound assets. See [ledger](investigation.md) for evidence. Remaining ranges lack direct branches in reviewed control flow. Redirect can compare the split reset-like trailer across banks, duplicated exit opcodes and the sound register skip path. No ordinary gameplay extension currently singles out these fragments. Commentary should cover all physical copies and distinguish the sound test from game logic.

ROM classification: 99.96% (163788 / 163856 bytes classified; 68 bytes unknown).

Internal counts include the 16-byte classified iNES header. PRG banks are physical 8 KiB units. CHR is Image data.

|Bank|Code|Data incl. Image|Classified|Unknown|
|---|---:|---:|---:|---:|
|PRG 0|4959|3233|8192|0|
|PRG 1|4252|3939|8191|1|
|PRG 2|3144|5045|8189|3|
|PRG 3|2368|5824|8192|0|
|PRG 4|4959|3233|8192|0|
|PRG 5|4252|3939|8191|1|
|PRG 6|3144|5045|8189|3|
|PRG 7|2368|5824|8192|0|
|PRG 8|7543|646|8189|3|
|PRG 9|824|7343|8167|25|
|PRG 10|3144|5045|8189|3|
|PRG 11|2368|5824|8192|0|
|PRG 12|4959|3233|8192|0|
|PRG 13|4252|3914|8166|26|
|PRG 14|3144|5045|8189|3|
|PRG 15|2368|5824|8192|0|
|CHR 0|0|8192|8192|0|
|CHR 1|0|8192|8192|0|
|CHR 2|0|8192|8192|0|
|CHR 3|0|8192|8192|0|
|Total|58048|105740|163788|68|

Residual file offsets in hex, inclusive

- 035E7–035E7 (G0 $B5D7)
- 047B0–047B2 (G0 $C7A0)
- 0B5E7–0B5E7 (G1 $B5D7)
- 0C7B0–0C7B2 (G1 $C7A0)
- 10250–10250 (G2 $8240)
- 10B10–10B10 (G2 $8B00)
- 10F70–10F70 (G2 $8F60)
- 13FEC–14004 (G2 $BFDC)
- 147B0–147B2 (G2 $C7A0)
- 1B5E7–1B5E7 (G3 $B5D7)
- 1BFEC–1C004 (G3 $BFDC)
- 1C7B0–1C7B2 (G3 $C7A0)

Observed instruction bytes by evidence file, first attribution in alphabetical order

r1clear 2142, r1natural 1650, r1stage16 2805, r1stage30 150, r1two 1302

### Basis and limits

G0 through G3 denote complete 32 KiB windows, each with slots 4G through 4G+3. For address A the file offset is 16 + 32768G + A − $8000. [RPC helper](r1rpc.py), [static traversal](r1cfg.py), [initial annotations](r1map.py), [motion correction](r1motion.py) and [counts](r1stats.py) preserve the reconstruction method. The scripts document the pass and write local outputs, so avoid rerunning over current work.

* All four vector triples agree. $FF50 disables rendering, initializes stack and RAM and uses $FFB2 with index 15, reading and writing $33 at $FFC9. This selects G3 even with bus conflicts. $FFCA jumps through $8000 to the saved-register NMI at $F700 and $FFCD returns. Static analysis.discover_context with use_observed false, G0 reset budget 2000 visited 21, G3 reset/NMI/IRQ/$8003 budget 30000 visited 68. These probes stopped short of the ordinary paths. The local traversal uses toolkit decode lengths for all 256 opcodes, follows conditional branches, absolute transfers and matching call continuations, and merges checked physical analysis.contexts fetches. No overlap, low targets or undocumented code found. Branches are structural possibilities only.
* Bank continuation checked separately. $8013, $FF2C and $FFB2 write indexed latch tables. $858E preserves low CHR bits and changes the PRG index in $38. G0 and G1 match byte for byte and G3 differs from them only in the final 36 bytes before $C000. These support corresponding structural views even where no same-bank fetch exists. G2 matches G3 from $B700 up, including NMI, sound and latch code. $FEE0 combines target 2 and current CHR selection, pushes return $FF21 then $8002+3X for RTS. X=0,1,2 call stage setup, update and loading via three adjacent JMPs. $FF22 restores the calling window. A loaded selector or inherited continuation never contributes Observed status.
* G2 uses $0503 & 7 at $8030 and nested state bytes $06A0/$06A1,X/$06A2,X with doubled offsets, paired loads to $0000 and JMP indirect. Explicit directories in r1cfg.py end at the first handler. Their JMP/JSR paths converge, update those same state arrays and return. $8770 and $88AD also unpack saved Y for OAM writes. G3 $B4D2 has four handlers from a masked selector. The separate audio dispatcher masks four bits and uses all 16 words at $DB2A. Its routines operate on the driver channel arrays and rejoin the common update path. The isolated pair of JMPs at $E220 leads to sound initialization, controller strobe, rising-edge queries and bounded sound choice, plus an interrupt handler preserving A/X/Y and ending in RTI. This corroborates $C984 as code. No claim of a user-accessible sound test.
* Static islands were checked by contracts. G3 $93A2 reads the same $9770 pointers as $9374, drains the $0664 queue, dispatches brick updates and terminates PPU addressing. Its $FA53 counterpart parallels $FA25, whose 20-cell batches wait through $FE9D. G2 $8D89 uses the same sprite table as $8CC7 and saves/restores X while emitting OAM attributes. $8F4C flips $7F,Y with XOR 3 and wraps $A9,Y to three bits, matching neighboring collision responses. $9146 clears the $06C1 flag set by the following routine, $95B6 hides all six local OAM slots with $F8 and $9BBB clears X entries from sprite A using four-byte OAM stride. These are structural inferences only. $C000–$C014 consists of consecutive sound JMP veneers to matching initialization, request, flag and tick contracts.
* Each data gap was inspected using adjacent routines, indexed operand references, layout patterns and possible embedded call targets. The screen parser $85A1 skips eight-byte records by mask and interprets PPU transfers. The stage directory was additionally tested with analysis.pointers at G2 $A20D, count 31. Stage sizes 28+8N match every adjacent distance. Final flag $80 at $AE9B triggers $44=10, bypasses row decoding and returns from $9ACD to Game Over. Repeated sound command streams, LE directories and parameter blocks flank executable code including the independent sound-test island. The bit patterns between $E903 and $EFEF support generic data only. Header and CHR bounds follow inspection. All four CHR windows share the first sprite pattern and have hundreds of distinct 16-byte tiles.
* [Solo](r1natural.json), [pair](r1two.json), [stage 16](r1stage16.json), [stage 30](r1stage30.json) and [clear](r1clear.json) retain per-fetch contexts, hits, and trace summaries. Context roots respectively 1716, 2349, 2433, 2155, 1036. Zero detail capacity intentionally discarded all detail, with no aggregate drops. A preliminary fully traced 125-frame probe exceeded 20 s, and an early capture hit an existing scratch PPM. Neither contributes evidence. Short traced windows and fresh scratch captures succeeded. Gameplay changed coverage while reusing the same dispatchers. Last-stage playback confirms the practical terminal route. Further ordinary repetitions have little discriminating value for the isolated bytes.

### Redirect questions

1. G2/G3 $BFDC–BFF4 follows a complete wait helper. $BFDC starts with $10 $40, matching the ending operand of the reset write at $FFA7. $BFDE–BFE5 equals $FFAA–FFB1. $BFE6 has a five-iteration serial bit write to ($00),Y and $BFF1/$BFF4 mirror JMP/RTI stubs. Trailer words point to $FFF1/$FF50/$FFF4, so they do not directly invoke the neighboring stubs. Assess the old 16 KiB alias hypothesis and split fragments from complete routines. Local GxROM latch code uses a different protocol.
2. Every $C7A0 encodes JMP $C7BA just like $C789. The preceding JMP at $C79D skips it, and both branches target $C7A3. Evaluate whether channel shadow-state contracts distinguish a retained tail from noncode.
3. G2 $8240/$8B00/$8F60 each follow RTS and precede another routine. Check whether all three are common epilogues of indirect dispatch blocks. G0/G1/G3 $B5D7 similarly has a lone RTI before FF fill. A return byte alone is insufficient. No ready incoming lead was rejected.

### R1 redirect • pass-001-motion

[Findings](redirect/r1-fragments/handoff.md) and [exact complement](redirect/r1-fragments/check.txt). D1 lacked incoming edges. Reassessed the trailer by split reset correspondence, timer JMP by shared register contracts, and effect tails by repeated group boundaries. [Leads](leads.json) propose 62 bytes plus 3 lower-confidence RTS candidates and a DMC data refinement. $B5D7 remains ambiguous in three copies. No map changes. Still 68 unknown and 8,049 observed code bytes. No toolkit issues found, see [report](toolkit-issues.md).

### D2 • pass-002-fragments • incomplete

Input pass-001-motion. [R1 comparisons](redirect/r1-fragments/check.txt), [review](redirect/r1-fragments/handoff.md), [D2 checks and annotations](d2map.py), [lead history and exact intervals](leads.json). Restored internal state and used bank-aware analysis.decode. Accepted 61 Static code and 4 Static data bytes. All 714 classified regions have evidence. No new fetch or reachability claims. Reused 8,049 Observed bytes and the [solo, pair, cloud, final and terminal routes](scenarios.json). Alternation shares the stage engine and no distinct boss or credits path was indicated. No additional gameplay or artificial edits would discriminate these structural remnants.

* **reset-remnant** verified (+50). G2/G3 $BFDC–DD match the truncated STA operand at $FFA8, immediately after the wait RTS. A BPL into the middle of channel gating cannot explain the ten-byte reset correspondence. $BFDE–E5 duplicates the frame write and jump to $8003 (G2 needs a return stack). The five-store loop ends at RTS with a stable destination contract. $BFF1 and $BFF4 mirror $FFCA and $FFCD and agree with the low 14 bits of the two boundary interrupt words. No historical reset alias or bank continuity across mapper writes assumed.
* **timer-tail** verified (+12). All copies contain the exact $C789 JMP inside the independent gap between JMP $C7B5 and branch landing $C7A3. $C7BA reloads X from $E1 and saves $EA/B to $07B5/6,X then returns. A data triplet would duplicate a local exit with exactly the available inputs.
* **effect-returns** verified (+3). Lower confidence. The three distinct nested groups alone end their handler sections with a second RTS. Each lies on a 32-byte boundary immediately before a setup helper called within that same group ($80A4, $8ABF, $8ED8). Compare the established empty exit $8071 immediately before JSR target $8072. The dispatchers preserve subroutine frames. A separator would leave each next entry one byte past alignment and depart from the local zero/FF fill convention. Together this favors repeated empty exits. No selector established. Revisit if a competing marker convention emerges.
* **dmc-windows** verified (+0). $DB30 names $C33D. F3 00 and F3 01 at $D038 and $D062 select $CC63 pairs for $4012/13. $C000+64A and 16L+1 give $E900–ECF0 and $ED00–F130, independently of zero content. Isolated 15 zeros between windows. No claim of full playback.
* **flash-end** blocked (+0). G0/1/3 $B5D7 is one duplicated module boundary. The flash routine ends on a subroutine frame. Neither the paired stubs and interrupt words at $BFF1 nor the recurring subroutine layout in G2 applies. RTI and a trailing constant remain viable. Reopen on an independent interrupt layout or data convention. Forcing PC cannot distinguish these.

map.validate passed. [Checkpoint](pass-002-fragments-verification.json) verified [source](../generated/pass-002-fragments/game.asm) byte-identically with input SHA-256 bdb3942aca1a0564ec5180d98e5a912d61ceae7706a54c6299ae174e166e67a8 and [map](../maps/pass-002-fragments.json) SHA-256 1fa96c23c527521219ae8f3906a4165780f88d6c73e9c3f0e1040a70c9254a25. [Toolkit report](toolkit-issues.md) — no toolkit issues found. C2 should cover the split sound windows, new static fragments and the three unresolved singletons.

ROM classification: 100.00% (163853 / 163856 bytes classified; 3 bytes unknown).

Internal counts include the 16-byte classified iNES header. PRG banks are physical 8 KiB units. CHR is Image data.

|Bank|Code|Data incl. Image|Classified|Unknown|
|---|---:|---:|---:|---:|
|PRG 0|4959|3233|8192|0|
|PRG 1|4252|3939|8191|1|
|PRG 2|3147|5045|8192|0|
|PRG 3|2368|5824|8192|0|
|PRG 4|4959|3233|8192|0|
|PRG 5|4252|3939|8191|1|
|PRG 6|3147|5045|8192|0|
|PRG 7|2368|5824|8192|0|
|PRG 8|7546|646|8192|0|
|PRG 9|847|7345|8192|0|
|PRG 10|3147|5045|8192|0|
|PRG 11|2368|5824|8192|0|
|PRG 12|4959|3233|8192|0|
|PRG 13|4275|3916|8191|1|
|PRG 14|3147|5045|8192|0|
|PRG 15|2368|5824|8192|0|
|CHR 0|0|8192|8192|0|
|CHR 1|0|8192|8192|0|
|CHR 2|0|8192|8192|0|
|CHR 3|0|8192|8192|0|
|Total|58109|105744|163853|3|

Residual file offsets in hex, inclusive

- 035E7–035E7 (G0 $B5D7)
- 0B5E7–0B5E7 (G1 $B5D7)
- 1B5E7–1B5E7 (G3 $B5D7)

Observed instruction bytes by evidence file, first attribution in alphabetical order

r1clear 2142, r1natural 1650, r1stage16 2805, r1stage30 150, r1two 1302

## Round 3 disassembly • pass-003-manual

ROM classification: 100.00% (163856 / 163856 bytes classified; 0 bytes unknown).

Explicit user batch authorization permits generic Data with Manual provenance and unknown meaning only for the exact residual complement of pass-002-fragments. Independently checked all physical offsets including the header against the restored store and matched the previous checkpoint. The gaps were exactly `[[13799,1],[46567,1],[112103,1]]` in decimal offset and length.

|Inclusive file range|PRG bank|Group and effective PRG slots|Region ID|
|---|---:|---|---:|
|$035E7–$035E7|1|G0 [0,1,2,3]|715|
|$0B5E7–$0B5E7|5|G1 [4,5,6,7]|716|
|$1B5E7–$1B5E7|13|G3 [12,13,14,15]|717|

Each $40 at CPU $B5D7 follows RTS and precedes an FF run. The copies share one module ending. RTI on a separate interrupt frame and a leftover literal both remain plausible. [R2 evidence](redirect/r2-flash/handoff.md) still applies. The [flash-end lead](leads.json) remains blocked pending independent layout, interrupt or read evidence. No ready leads. No new research, gameplay or execution claims.

Three unlabeled map.annotate additions have confidence 0.0 to express unresolved structure. All 714 prior records are unchanged. The total includes 163,853 evidence-backed bytes and three manual exceptions. Code remains 58,109 bytes including 8,049 observed. Non-code totals 105,747 including Image and the header. [Verification](pass-003-manual-verification.json) passed after store validation, save, portable export and validation. The rebuilt ROM is byte-identical and the input hash is unchanged. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Current source awaits round 3 commentary.

[Fallback record and bank counts](fallback.md)

|Physical bank|Code|Non-code|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|4959|3233|8192|0|
|PRG 1|4252|3940|8192|0|
|PRG 2|3147|5045|8192|0|
|PRG 3|2368|5824|8192|0|
|PRG 4|4959|3233|8192|0|
|PRG 5|4252|3940|8192|0|
|PRG 6|3147|5045|8192|0|
|PRG 7|2368|5824|8192|0|
|PRG 8|7546|646|8192|0|
|PRG 9|847|7345|8192|0|
|PRG 10|3147|5045|8192|0|
|PRG 11|2368|5824|8192|0|
|PRG 12|4959|3233|8192|0|
|PRG 13|4275|3917|8192|0|
|PRG 14|3147|5045|8192|0|
|PRG 15|2368|5824|8192|0|
|CHR 0|0|8192|8192|0|
|CHR 1|0|8192|8192|0|
|CHR 2|0|8192|8192|0|
|CHR 3|0|8192|8192|0|
