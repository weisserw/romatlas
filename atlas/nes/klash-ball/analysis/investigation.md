# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 structural review

No incoming lead IDs. New observations from the [routes](scenarios.json) and [vectors](r1/vectors.json) support the following static closure. References are CPU hex unless explicitly file offsets. [Graph](r1/graph.py), [decoder helper](r1/look.py), [annotation recipe](r1/build.py) and [gap review](r1/data-review.txt) preserve exact decisions for the initialized empty store. The recipe is historical, do not rerun over saved classifications. The review lists physical starts, lengths, potential operand base counts, possible embedded fixed calls and edge bytes. All ranges have evidence in [state](state.json).

* Mapper 2 leaves slots 14/15 fixed. Switchable pair 2k,2k+1 maps at 8000/A000. Each bank begins with a seven-byte SEI, INC mapper address, JMP fixed reset path. Nine zero bytes then bank content. C000 jumps C102, hardware setup E347 resets SP then E39F dispatches via FFDE to C105. NMI ED83 stacks state and invokes callbacks. IRQ EE0C is RTI. Static-only discover_context from these vectors gave 30 candidates, with indirect transfers unresolved. The fixed jump slots C010-C0FF are three bytes each with a single EA EA EA reserved slot at C025. Its position between JMPs and isolation support padding without claims about original intent. C100 is a word read at BC14 in pair 0/1 and by three other banks.
* Fixed wrappers C15A-C3C1 select banks via E3CD, call aligned 8010+3n entries, restore through C3D0 or equivalent. Regular save, switch, call and return contracts independently establish tables in banks k=1,2,5,6. Fixed match calls C7AB and C8D4 onward target k=0 slots 80B0-80D7. E3DD writes through matching identity bytes at E3E5. Fixed code keeps unknown lower slots in the map, while the aggregate context files retain actual slots. Switched paths use the local mapping only, without propagating it through a fixed-bank callee. Graph traversal follows direct control paths, stops at indirect transfers and returns, and has no overlapping starts or unofficial stops. Sampled instructions all agree. Initially decoding straight through EF3B/EF71 calls produced false BRKs. Both helpers pop the saved PC and read three bytes, a length and RAM address. Those bytes are now barriers. EE0D consumes a table with no fallthrough, EE2B pushes the continuation adjusted by twice X. C51D loads four before C51F. File F4D and 1376 have repeated handlers, coherent indexed paths and first adjacent code, with no assertion all selectors occur.
* Other entry contracts include CACC callbacks invoked through 7D at C91D, NMI continuations created by stacked return-minus-one and the 0B callback installers E425 onward, plus indexed sound commands at 9924 with five LE handlers including 98C1, which stores the command parameter at 071F,X and returns just like adjacent 98C5. 992E pushes 993B to return through 993C RTS. 9B36 similarly pushes 9B44. File CF5 and 25C4 are compare/branch fragments joining gameplay handlers, 26CE wraps C082 with a mask. File 4301/4394 calculate with register inputs and return, 5D95 sets Y before joining the adjacent path, 628E drives stacked transfer calls, 62C3/72FA duplicate delay loops. File 16077 writes the same 0412-14 fields as the preceding alternative then shares its tail. 164C9 waits for release then falls into input polling. Static entries carry no natural reachability claim.
* Data check included references, neighbors, repeated rows, possible code runs and indirect pointers. Files 51F5 and 1D2D5 contain the same apparent call inside identical repeating layout bytes. Other fixed-call coincidences are inside direction fields or graphics masks, with no matching handler structure. For k=3/4, E002 selects 8010+5n descriptors. E057 copies sixteen bytes per count with zero meaning 256. Aliased sources union to file C04D-FC1C and 10034-127B3 inclusive. E0AE and E10F separately select screen and palette data. File 9C6B onward has pointer, period and audio sequence patterns. Generic blocks retain unresolved internal formats. Tile alphabet 0A=A, 2F=space explains short letter strings. No unclassified gaps.
* CCA9 divides the active clock by 16 ticks, CCB1 decrements B0, C9B3 compares B8/B7. The shortcut uses B9=FF as seen on the League path and 06CB=20 for CA03, preserving game-driven transitions. Natural season progression remains untested. All evidence is local. No additional actionable classification leads.

## Round 1 disassembly checkpoint pass-001

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

44,469 code bytes and 86,619 non-code bytes. All 946 regions carry evidence. Unique sampled instruction footprints cover 11,687 bytes at 5,683 starts including 10,655 bytes in unedited scenarios, 1,032 additional bytes in edited play. Other 32,782 code bytes are static. Capacity zero intentionally discards details, aggregate drops zero. [Scenarios](scenarios.json) include ordinary Knockout gameplay, League, controls, an artificial win and terminal congratulations. [Investigation](investigation.md) records bank contracts and data checks. No incoming lead IDs or failed leads pending. Structural pass complete subject to review. Full current-source commentary and editorial verification remain.

[Raw baseline](baseline-verification.json) verified once. Internal map.validate passed, [saved state](state.json) exported to [current map](../maps/current.json). [Checkpoint](pass-001-verification.json) validates [pass-001](../maps/pass-001.json) and byte-identical [source rebuild](../generated/pass-001/game.asm). Map SHA-256 6bae49dd8d2372cddca75b45175cf33bc1d7ee4edbc45cf737414f3321fa1f0b. Input SHA-256 unchanged. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

| PRG 8 KiB | Code | Data incl. text, images, padding | Unknown |
|---|---:|---:|---:|
| Header |0|16|0|
| 0 | 7684 | 508 | 0 |
| 1 | 3262 | 4930 | 0 |
| 2 | 2959 | 5233 | 0 |
| 3 | 2634 | 5558 | 0 |
| 4 | 4947 | 3245 | 0 |
| 5 | 735 | 7457 | 0 |
| 6 | 7 | 8185 | 0 |
| 7 | 0 | 8192 | 0 |
| 8 | 7 | 8185 | 0 |
| 9 | 0 | 8192 | 0 |
| 10 | 6490 | 1702 | 0 |
| 11 | 4280 | 3912 | 0 |
| 12 | 1171 | 7021 | 0 |
| 13 | 850 | 7342 | 0 |
| 14 | 4695 | 3497 | 0 |
| 15 | 4748 | 3444 | 0 |
