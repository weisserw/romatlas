# Commentary uncertainties

Current classified-source readability is complete for round 1. Unknown game meaning has been kept separate from unknown structure. The 7,801 unclassified physical bytes remain verbatim with local boundary notes; no pointer or legal decoding was promoted to classification during commentary.

The RAM arrays are mode dependent. Cockpit code uses packed-decimal world coordinates, signed magnitudes, angle ratios and render candidate arrays; cavern code reuses the same RAM for ordinary screen positions, velocity, enemy state and collision masks. Symbols name established operand bases. Work0..Work3 and the sound work bytes are caller-owned scratch, not persistent game variables. Remaining numeric fields lack a sufficiently distinct established role, even where the containing algorithm is explained.

Sound code has readable duration/event/envelope/ownership mechanics, but exact effect identities and all dispatch selector domains are unresolved. B34D selects modulation pointers at B364, B217 selects effect pointers at B7D1, and B5A2 follows nested song/channel/pattern pointers. Their surrounding unclassified gaps are not claimed to be whole tables. A bounded redirect can inspect these consumers and the selected pointed-to records. See R001-SOUND-DISPATCH in analysis/leads.json.

The CHR bank-2 upload is a proven source/destination match, not an ordinary PRG execution view. UploadChrProgram copies physical C1E2..C46F to RAM 0470..06FD using the exclusive endpoint 06FE; the source remains the classified CHRToRAMProgram Data block. The toolkit cannot generate relocated uploaded instructions. Its endpoint/source contract and limitation are explained beside the maintained source. See NES-002 in analysis/toolkit-issues.md; commentary does not claim the unsupported uploaded listing exists.

The terrain system's packed masks, streams, boundary walks, PPU packets and collision probes are described mechanically. Exact art meanings, weapon identities and story names are unresolved and were not fabricated. The effect allocator cycles seven slots while the ordinary lifetime updater scans six; this local difference is retained, without assuming the seventh slot's lifetime or intended use. Static consumers describe behavior, not complete natural selector coverage.

AdvanceStageOrExit, UpdateSpecialCellState and RequestMenuState do not establish a final victory or ending route. Existing progression evidence includes artificial later-stage visits and an unsuccessful ending shortcut that wrapped stage 7 to 0. No new runtime reachability claim was made in commentary. See R001-ENDING and analysis/scenarios.json.

Final whole-ROM editorial/archive acceptance remains pending. No final audit was run; this is the completed current-source readability phase on an incomplete structural map.
