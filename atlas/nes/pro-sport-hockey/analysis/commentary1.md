### Question for redirect

At file $1BBF7 in pair [12,13,14,15], PackBracketNibbles jumps to CPU $4000 on four carry bits set (four values at $0C..0F each at least 3). Trace the inputs from CompareBracketTeams and the legal bracket domain before inferring feasibility. This is outside PRG and supplies no ROM entry. Independently check the $F7AB cold-start target and inline dispatch gaps noted in investigation.md. The fixed code at $E36C is part of the queue reader despite following the NMI disable helper.

Priority data and code checks from commentary
- Fixed PRG [?, ?,14,15] file [130557,130573), CPU $FDED. Reset checks X=$0F down to 0 against $0600,X, then on mismatch copies the same 16 bytes to RAM. Cold and warm paths leave through StartMainLoop. Next code InitializeMapper begins immediately after the signature. Confirm in map and annotate the signature as data.
- File $1F995, CPU $F985, one $60 byte. First of three scene initialization words resolves here, and two parallel dispatch lists have equivalent idle returns. Compare the second and third initializer starts and scene masking before classifying this code.
- Fixed table at CPU $CA06, file $1CA16. TransformSelectionBits reads fifteen consecutive bytes in reverse. EncodeSelection and DecodeSelection convert the same fifteen bytes to and from 24 five-bit glyphs. Verify exact neighborhood and absence of code conflict.
- Pair [12,13,14,15] uses PackSelectionBits / UnpackSelectionBits in the fixed bank. Inspect the two descriptor lists at CPU $C7EE and $C826 (file $1C7FE and $1C836). Entries have two RAM address bytes then a count minus one. High bit of address high terminates. Check field extents and whether the final descriptor is shorter. This is independent of proving the grid's user-facing purpose.

### Handoff

All current classified source reviewed with no deferred ranges. See commentary/progress.md and commentary/uncertainties.md. The 29,384 unknown bytes retain their classification. No map or evidence changes. Editorial audit pending. Verification and reading refresh succeeded.

For later rounds, preserve this complete commentary directory before changing a baseline. commentary1-index.json records the reviewed names and notes by physical start along with operand aliases and table bases. The archived source and review records are authoritative. cbase.py, cfields.py, cnames, cnotes and cedit.py use first-round ordering and are for reference only on changed maps. Carry by physical range after checking instructions, dependency views, branch destinations and unknown boundaries. Recheck the three dispatch lists if any targets change. Preserve valid existing notes rather than replacing them with baseline output.
