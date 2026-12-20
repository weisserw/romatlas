# Pass 001 interpretation notes

Fixed PlaySample (source/game.asm line 22910) selects a page and local index from SampleDirectory (line 23005), reads a pointer via the switchable window and drives the DAC. For all 69 directory pairs the index fits the corresponding local directory. Pages 1 through 5 each have twelve identical pointers and a single seven-bit stream. Page 6 has nine distinct pointers, the first eight streams each ending in FF immediately before the next pointed-to byte. The last stream has 32 zero levels. Source names supersede the tentative StageRecords names in the frozen map. Pointer targets identify the storage, while playback begins at a displacement in Y and stops on a negative lookahead. Which sounds are selected naturally remains open.

ScrollEvents (line 2137) begins at page 7 CPU $8B40. ReadSceneEvents (line 6825) scales the index by six. The next 456 records have type bytes below the dispatch bound, followed by an all-zero record and an FF run. The earlier mask block's exact role is unclear. Player, shot and hit terminology follows slot ownership, pad selection, energy subtraction and score credit. Actor species, exact names of modes, story context, individual animation frames and some table tails remain uncertain. The fixed slot scanner AllocateMainY sets carry on both exits. Treat Y reaching fourteen as exhaustion. Do not assume the auxiliary allocator's carry convention there.

The map's boundaries and independent reference review in analysis/investigation.md remain the structural basis. Source subdivisions name indexed fields, recognizable formats and fills. They do not imply that every byte is read. Page numbers in prose refer to 16 KiB pairs. Review units give 8 KiB bank indices. Low slots stay unspecified for the fixed page unless a local call or data reference supplies its own bank contract.

## Redirect questions

All eleven unknown intervals have local boundary notes in source/game.asm. Physical offsets include the header. Preserve these questions from the disassembly handoff.

- $00044+2 and $030A9+4 on page zero sit after completed wrappers or exits. Test the wrapper stride and compare the duplicate score tail with any independently referenced entry.
- $31F45+1, $32D96+1, $3C71B+1, $3CA03+1, $3CFF4+1 and $3E418+1 contain isolated return-shaped bytes. Check for independent branch, table or stack-derived entries, and test neighboring data extents individually.
- $33DBD+3 and $3CF23+3 resemble jumps to shot cleanup and the interlude. Check the predecessor's stack and any alternate incoming route before treating a duplicate destination as evidence for an entry.
- $3F02C+10 follows exactly eighteen additional-stream end words at $EFF8, matching eighteen four-byte source and destination records at $EFB0. The apparent call destinations lie in transfer metadata and the last opcode would borrow two bytes from the scrolling task. Check for a bounded adjacent record layout or an independent execution view. The transfer count alone does not establish these ten bytes.
