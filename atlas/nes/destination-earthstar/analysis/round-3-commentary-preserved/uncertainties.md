# Commentary uncertainties

Round 2 current-source readability is complete. The current map classifies 65,551 of 65,552 bytes. Physical $7DBC..$7DBD (CPU $FDAC) remains an isolated second RTS: no discriminating entry, caller or noncode structure establishes its role. Its boundary and uncertainty are explained in source. Rounded 100.00% does not mean whole-ROM classification is complete.

RAM arrays remain mode dependent: cockpit packed-decimal coordinates/projection and cavern screen positions, velocity and collision reuse storage. Scratch and unknown fields retain mechanical or numeric names. The indexed zero-page word helper uses operand bases $00/$01 without establishing scroll semantics for its caller.

Sound selector structure is now established: seven effect pointers at B7D1 and six modulation pointers at B364. B370 keeps Y=4 by consuming the embedded LDY bytes as BIT's operand; B373 instead executes LDY #2 and joins B375. Exact song/effect names and every internal music resource schema remain unresolved. Noise pointer slot zero overlaps unused last-record padding, so resource schemas are not globally disjoint. Source comments describe these limitations beside the resources.

Both enemy pointer families have 24 entries. The primary four-bit spawn producer does not bound all enemy types: a secondary producer supplies type $13. Initializers, movement, periodic firing and overlapping phase arrays are explained mechanically; exact art/enemy identities and natural selector frequencies remain unresolved. Terrain data includes the sixteen-byte palette and seven 256-byte tile-pattern pages; exact art meanings remain unknown.

The proven CHR bank-2 program copies physical C1E2..C46F to RAM 0470..06FD with exclusive endpoint 06FE. It remains a documented Data block because uploaded instruction-view generation is unsupported (NES-002). Diagnostic decoding established calls to CopyChrNametableAndPalette and InitializeCockpitWorld without converting the CHR payload into unsupported generated code.

Ending evidence now includes welcome/home output after deliberate artificial altitude and encounter setup. AdvanceStageOrExit wraps stage seven to zero; altitude and encounter state independently select later progression. Source comments explain the initializer's altitude boundary and special encounter messages. This is neither natural full-game completion nor exhaustive ending/credits coverage. Reuse the exact patches, timeout/frame distinctions and bounded context pagination in analysis/redirect/r001-a/findings.md; do not replay unchanged.

Existing NES-001/NES-002 toolkit reports remain unchanged. No new toolkit defect was found. Final editorial acceptance is complete; see editorial-audit.md. This does not establish whole-ROM classification or authorize archive execution.
