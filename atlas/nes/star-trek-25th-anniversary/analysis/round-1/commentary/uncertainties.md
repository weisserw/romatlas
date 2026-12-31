# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

Round 1 questions for redirect

* Fixed bank 31 InterpretActorScript selects two word tables at $e9f0 and $f40b by opcode sign. Compare handler words with patched RAM jump destinations, then establish durable instruction and operand widths from individual paths. Adjacent handlers include alternate BIT operand entries, so linear decoding alone is insufficient.
* ChooseSceneExit reads seven-byte rectangles after the spawn sentinel. LoadAwayScene obtains the descriptor through SelectSceneResources. Inspect the bounded directory and check map limits, script hooks and the final $ff fallback before extending scene data classification.
* Bank 13 ReadDialogueBit / ContinueDialogueBank explains the packed alphabet and an upper-window switch from bank 15 to bank 8 at $bc00. Trace this transition and the starting text cursor before assuming bank 8 bounds.
* Bank 16 StartSound uses bank-local directories at $8b86 and $8caa, and RepeatTrack consumes a displacement before a count. Check supported command indices and trace pointer lengths before mapping the packed tail.
* Bank 9 ResolveDialogueText and DecodeBridgeText use a different format from the away decoder. Inspect the index range and prefix or terminator use before assigning exact boundaries to adjacent speaker metadata. Bank 29 PatchChoicePage reads an eleven-word table at the beginning of bank 24. Compare the nine-byte headers and rectangle extents against the copied 256-byte working window, which need not equal a record length.
* Bank 29 DrawPicturePieces consumes a four-byte bank 21 directory, a palette word and frame pointers, then five-byte pieces until the high byte of the ID is $ff. Bank 9 LoadPictureData resolves the ID through bank 19 into bank 20. The pointer relationships and picture dimensions offer a bounded test of data roles inside existing generic data banks.
* Bank 27 speaker advice uses mode times sixteen and a two-byte stride across the first four progress flags. Test the actual supported mode rows in the six 64-byte gaps before claiming the complete directory. Some event entries into bank 26 remain unclassified. The names of borrowed routines there express their caller's apparent use only.
* Bank 31 and bank 13 contain branches into operands of BIT skips. Alternate entry symbols in symbols.inc denote CPU aliases. They do not add new physical code or a second structural decoding. Several details of actor fields, sequence commands, silhouettes and the event conditions still have mechanical descriptions only.
