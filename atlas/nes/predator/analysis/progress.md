# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 disassembly • pass-001

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Structural pass complete subject to independent review. 41963 code bytes, 220197 non-code bytes including 16-byte header and 16 CHR pages of 8192 bytes each, all classified with zero unknown per page. Evidence accompanies all 1098 regions. Source commentary and editorial review pending.

|8 KiB PRG|Code|Data|Classified|Unknown|
|---|---:|---:|---:|---:|
|0|0|8192|8192|0|
|1|0|8192|8192|0|
|2|0|8192|8192|0|
|3|0|8192|8192|0|
|4|0|8192|8192|0|
|5|0|8192|8192|0|
|6|7881|311|8192|0|
|7|3320|4872|8192|0|
|8|2794|5398|8192|0|
|9|212|7980|8192|0|
|10|1916|6276|8192|0|
|11|498|7694|8192|0|
|12|7874|318|8192|0|
|13|4374|3818|8192|0|
|14|7655|537|8192|0|
|15|5439|2753|8192|0|

No input leads. Restored empty initial store. [Baseline](baseline-verification.json) and [checkpoint](pass-001-verification.json) verified byte identical. Internal map.validate OK, saved and exported. Validated [pass-001 map](../maps/pass-001.json), SHA256 a366b7ef9df6843f7176dc6f330692640242e3803c09ed5ad7a2cdcbcef8114c. [Generated source](../generated/pass-001/game.asm). [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Scenarios](scenarios.json) include ordinary jungle play and artificial stages 3, 4, 30, Big Mode 6 boss and ending scene. Across retained trace windows 7540 unique physical instruction starts, 16045 instruction bytes including 7556 naturally fetched instruction bytes. Map Observed count 16041 bytes because alternate starts inside canonical static instructions remain documented separately. Untraced fast-forward frames excluded. Static code and data inference details in [investigation](investigation.md), [control traversal](d1/build.py), [entry contracts](d1/extend.py) and [mapping](d1/map.py). Scripts reconstruct from initial empty map only. Next phase should use map.load on saved state, preserve alternate controller entries and audit classifications alongside full commentary. No proof of natural completion or hardware compatibility.

### Round 1 commentary started

Input pass-001, no prior commentary. Preserve both alternate controller entries. No incoming lead IDs.

[Commentary handoff](../commentary/progress.md) on unchanged pass-001 covered 1,098 regions, 1,619 slices and both controller paths. [Verified](../commentary/verification.json) byte identical, reading copy refreshed. No lead IDs produced. Editorial acceptance pending.

### Round 1 redirect started

Input pass-001 and commentary source 0051c3179c64c3be7d373904598593f4ddcce09501734af2690e302525a88a67. No incoming IDs. Review [remaining uncertainties](../commentary/uncertainties.md).

[Redirect 001](redirect/001/review.md) complete on unchanged verified pass-001. 41,963 code and 220,197 non-code, zero unknown, zero proposed or newly accepted bytes. R1-flow, R1-old, R1-fade and R1-route closed, none ready. [Scenarios](scenarios.json) add an artificial congratulations screen. Clarify the single required fade terminator in editorial review. No toolkit issues found in [report](toolkit-issues.md).

### Round 1 final editorial acceptance in progress

The coordinator checked the seven exceptional edges, displaced code comparisons, palette terminators and congratulations frame in [redirect 001](redirect/001/review.md). No new disassembly cycle indicated. Returned the commentary to its worker for the R1-fade correction and replacements for comments that repeat routine labels. The checkpoint is unchanged.

## Round 1 terminal handoff — whole-ROM complete

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Final checkpoint [pass-001](../maps/pass-001.json) matches [current](../maps/current.json), the saved internal store and both frozen commentary inputs byte for byte. Internal reload and map.validate and configured release map validate passed. All 1,098 regions have evidence. Code comprises 16,041 Observed bytes and 25,922 Static bytes. Static non-code comprises 87,177 Data, 1,948 Text and 131,072 Image bytes. The two alternate controller entries explain the distinction from traced instruction coverage above.

[Disassembly verification](pass-001-verification.json) and [final commentary audit](../commentary/audit.json) both report byte identity with the unchanged input. [Editorial review](../commentary/editorial-audit.md) resolved the duplicate openings and R1-fade clarification without map changes. Coordinator verified all 1,619 slices cover the file in order, their label or storage locations match, and the [reading copy](../commentary/reading-after.asm) reflects [game.asm](../commentary/source/game.asm) SHA-256 3ce4a4acd05d3dbaa38cce8728f53f635a6e74a251f9c59c324ce6e7d3ba322e. Use this maintained commentary for porting. The phase-1 map retains its original structural labels.

[Redirect review](redirect/001/review.md) closes the four [leads](leads.json). None ready. [Scenarios](scenarios.json) distinguish ordinary play from patched progression through the final message. Neither a natural win nor every execution path is established. [Remaining interpretations](../commentary/uncertainties.md) include actor identities, possible fill and use of the old palette copy. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Document choices](../archive-options.json) retain the investigation plan and final redirect review alongside default documents. No additional scratch Markdown. Disk check found 21 GiB free, no scratch directory. No archive, cleanup or publication performed.
