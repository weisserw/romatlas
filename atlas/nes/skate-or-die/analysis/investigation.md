# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## pass-001 • Structural work and handoff

No incoming lead IDs. Verified new investigations below. Reuse [scripts and output](pass1/inspection.txt) and [routes](scenarios.json). All offsets include 16-byte header. Reachability kept separate.

* Vectors at $2000A give NMI $C072 (save, OAM DMA, input, dispatch, RTI), reset $C001 (vblank polling, RAM clear), IRQ $C0E2 (RTI). Static analysis.discover_context from fixed views found no diagnostics but stops conservatively at calls. [graph.py](pass1/graph.py) uses adapter-decoded lengths, direct branches/calls and bounded inline dispatch. $C14C saves $8000 and writes $FEF8,Y back to itself via $C151. Table is 0..7. $C158 restores. $C16A selects page zero, $C174 restores for sound. Each low page p uses banks [2p,2p+1,14,15], fixed code [null,null,14,15]. Wrappers $C179..C30C supply low targets, including A/Y stack preservation at $C2CC. No inferred low identity from unknown fixed context.
* $C87B consumes the JSR return word, ASL of selector plus Y increment indexes inline LE words, JMP ($02). 34 sites. Extents in graph.py agree with adjacent first targets except file $19431 (nine indexed flags at $19446), $1A336 (parallel 20-state dispatch and independent call to $A351), $1C699/$1C6B2 (independently entered $C69A/$C6B5), $1D71E and $1DDF2 (mask 3/7, separate call/branch after list). Matched entries to coherent handlers, branches, shared returns and table boundaries. Other indirect jumps in sound use six channel and 21 normalized command vectors. BNE fallthrough barriers at file $C473/$C4B0/$C521/$1CAF4 after nonzero literals, $7851 after six INYs at end of record loop before referenced descending bit masks. No graph overlaps or sampled fetch conflicts. Eight independent routines without proven caller are detailed in [classify.py](pass1/classify.py) under isolated. They include the matched lookup pair at $B5F2/$B5F9 and $CCE4 mirror calculation into $CCDD. No reachability claim for static-only paths.
* [assets.py](pass1/assets.py) pairs all 32 $C9FF bank and $CA1F address entries. $C959 decoder sets PPU address, $7F resets address, high-bit literals otherwise repeat, $FF terminates. Each stream parsed to end without code overlap. $EB4C also expands page two $BDD3 map to $0500,X. $8157 loads DMC parameter rows $F278. $E8/$05 and $EA/$25 select file $1FA10+81 and $1FA90+593 using $C000+64A, 16L+1. Kept trailing bit patterns generic. Uniform FF padding excludes program lengths and stream terminators. Generic data bounded by graph and bank edges, direct indexed references in inspection.txt, recurring record layouts and [gap audit](pass1/audit.py). Long valid-looking runs in sound/graphics resolve to repeating notes, pointer arrays, tile or bit patterns. No inferred exact subdivision where references are insufficient.
* Additional data constraints. $86A7,Y is biased into code for states 1..4 using 2*state, file $186B9..C0. $9268,Y reaches $19282..83 for states 10 and 11 sharing the $91C4 handler. $D2AB,Y with twice Race/Jam event number indexes $1D2BD..C0. $CEFB,X with 1..5 reaches $1CF0C..10. Similar base bias at $C803 for queue types. $1A49D..A2 contain AI comparisons via $A48C/$A48F,X. Generic designation makes no claim about any nonselected index.
* [Scenarios](scenarios.json) sampled 2,888 distinct natural ROM opcodes spanning 6,101 bytes. Including artificial windows, union 4,760 opcodes spanning 10,112 bytes. Boot timeout preserved as partial, other steps hit frame budgets. Detail capacity zero, aggregate_dropped zero. Each sampled start independently matched the structural graph. Gameplay and broad transitions resolved, further repeated sport inputs unlikely to settle the one-byte issue.
* **Open $19595** at CPU $9585 [12,13,14,15]. $9559 chooses X=0..3 by packed score, loads $9586,X and $958A,X, then $9582 JMP $C19D. Next code $958E. Lone $60 at $9585 has no fallthrough. Raw $85 $95 words elsewhere are in page four encoded graphics. No sampled fetch, supported edge or immediate table use for the extra byte. Could be orphan RTS or adjacent constant. Neither pure decoding nor absence of reads settles role. Redirect should compare repeated compiler/author tail patterns, shared return contracts and negative/biased indexing across both neighboring arrays. Isolated $60 needs different evidence from longer self-contained routines. No direct gameplay selector known.

Verification passed internally and via [checkpoint](pass-001-verification.json), map SHA256 eef20ed8ba2fc36d0c1f6b7ce300d0322a92c35fe717d6ccd450f60329820037. See [progress](progress.md) for annotation and toolkit status. Per effective 8 KiB bank code/data/unknown follow, plus header 0/16/0.

|PRG bank|Code|Data incl. image, text, padding|Unknown|
|---|---:|---:|---:|
|0|2511|5681|0|
|1|0|8192|0|
|2|1634|6558|0|
|3|1148|7044|0|
|4|0|8192|0|
|5|0|8192|0|
|6|1384|6808|0|
|7|6240|1952|0|
|8|159|8033|0|
|9|0|8192|0|
|10|0|8192|0|
|11|0|8192|0|
|12|6539|1652|1|
|13|1000|7192|0|
|14|7012|1180|0|
|15|3680|4512|0|

ROM classification: 100.00% (131087 / 131088 bytes classified; 1 bytes unknown).

## Round 2 • pass-002

[Pass handoff](progress.md#round-2--pass-002-disassembly-handoff) records verification and the sole user exception at [103829,103830), file $19595. [R1-9585](redirect/r1-9585/review.md) remains structurally ambiguous. Manual Data region 424 has unknown meaning. Prior evidence and execution totals unchanged. PRG 12 now has 6539 code, 1653 data, 0 unknown. Every PRG bank has 8192 classified, 0 unknown. Header unchanged. [Byte-identical rebuild](pass-002-verification.json). Static 131087, Manual 1.

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).
