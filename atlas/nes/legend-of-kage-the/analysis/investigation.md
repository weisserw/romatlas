# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Pass 001, structural classification complete

ROM classification: 100.00% (49168 / 49168 bytes classified; 0 bytes unknown).

[Map](../maps/pass-001.json) records 95 physical intervals, all Static with rationale. Fixed CNROM PRG [0,1,2,3], CPU addresses below map to file by subtracting $7FF0. Per bank code/data/unknown, including text, image and fill as data

| Area | Code | Data | Unknown |
|---|---:|---:|---:|
| Header |0|16|0|
| PRG 0 |7399|793|0|
| PRG 1 |6407|1785|0|
| PRG 2 |1125|7067|0|
| PRG 3 |141|8051|0|
| CHR 0 |0|8192|0|
| CHR 1 |0|8192|0|
| Total |15072|34096|0|

No queued leads. Validated reset SEI/CLD, PPU synchronization, NMI register saves and IRQ RTI. Static discover_context at $8000/$88F9/$88F7 (13000 instruction cap, no exhaustion) gave 7423 candidates, 4660 references, bogus $5042/$5941 diagnostics. [Walk](walk1.py) rechecks direct flow via toolkit decode. $A608 BNE follows non-$FF CMP and STA preserving flags, so $A60A is PPU text. $A751 BNE returns via $A732 for nonwrapping four-byte OAM append. Overflow would hit $A753 but two FE-substitution records exactly align with pointers at $8959/$8967 and $A712 consumer, followed by $89E3 sprite address. Rejected linear decode there produces overlapping entries, KIL and false $D7FF BRK. No claim of overflow safety. $C910 JMP to next PC really targets $C913 STA. Corrected walk gives 7383 nonoverlapping official instructions, no indirect jumps, no further exposed successors. All accepted fetch offsets agree.
 
[Gap review](scan1.py) and [checks](check1.py) examined indexed references, split pointers, neighboring boundaries and repeated formats. $CAFE apparent JSR falls inside aligned channel descriptors for $CA7D. $CB87-$D233 contains many true code interruptions preserved individually. $D278 onward has tile repetition, addressed streams and packed attributes with separate code islands at $E27A and $D234. No unique internal layout claimed for mixed tables. $FDEC-$FFF7 uniform FF excludes indexed bank latch constants. CHR fixed by header and planar organization. [Annotation recipe](map1.py) for original empty store only. [Checkpoint](pass-001-verification.json) byte identical, map SHA256 2d9f7b98ceb388ee29610fc3552c3f6b09fa2b578492853a9ab4d837febd1c1f. No remaining unknown intervals. Gameplay, reachability, editorial review and semantic detail separate.

[Scenarios](scenarios.json) and [gameplay](gameplay.md) cover title, forest, artificial moat, climb, castle, boss mode and epilogue. [Counts](stats1.py) from same-named JSON fetch sets in physical offsets. 2127 unique natural instruction starts, 3581 union including artificial runs (7281 instruction bytes), all within static code. Initial startup 557, intro 1202 cumulative, forest 2127. Distinct artificial paths increased coverage, ending verified visually and via PPU. Zero aggregate drops, detail intentionally discarded at capacity zero, bounded frame calls completed. No claim of full execution or natural ending. No toolkit issues found in [report](toolkit-issues.md). Disk 22 GiB free, scratch 4 KiB.

Next phase full commentary and review on pass-001. Prioritize $817A stage machine, $88F9 NMI, $9E2D scripted states, $B99F sprite builder, $C7DD audio, $D234/$E27A decompressors and the mixed background tables. All intervals have structural evidence. Routine and variable labels, full semantic explanations, editorial and final fidelity review pending.
