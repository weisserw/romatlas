# C2 commentary progress

Pass-002 complete for currently classified source. Preserved the full [pass-001 commentary](../analysis/round-1/commentary/progress.md) before preparing a verified baseline. Current and state match pass-002 (37ef3d25), distinct from both earlier frozen files (e5e46aab). Only six physical spans changed, all from unknown to Static code. Compared generated assembly, image, layout, and all physical ranges, labels, views and evidence before carrying the prior work. [Carry script](../analysis/c2/carry.py) depends on these exact baselines. Its results are already applied.

Reviewed 2,296 scaffold entries and 2,027 unit records across the header, PRG and CHR. 56,196 code bytes, 205,961 classified noncode bytes, three explained unknown bytes. Checked full inventory for numeric references, raw inclusions, long logic without stage comments, and routines with header only. Reviewed candidate stretches against the reading copy. Kept grouped notes for repeated stack arguments, unrolled transfers, simple helpers and bank gateways. Refined actor, caption, layout, palette, arithmetic, list and format routines and named status and caption buffers. No deferred source ranges or known remaining readability gaps.

Representative checks in source/game.asm

- 11615, 11659, 12089 and 36756 tie the repeated input transfer and framed exits to the active loops and the restore contract at 36355. No entry inferred. At 32608 the alternate full-page branch depends on Z and skips the unused sprite loop. At 34062–34105 the changed sample jumps to an event test, while the exit at 34075 would bypass it.
- 5202–5240 separates periods from local scores and connects all twelve requests to named score origins. Follow 5977 through phrase handling, the two scores at 16066 and the fixed loop and seven phrases at 36776. SampleArea at 16052 explains overlap and address units. See [R1 decoder output](../analysis/redirect/r1-exits/songs.txt).
- 13321 uses StatusLine for text, overlays hints and reuses storage for a timeline update. At 22670–22953 follow scene wrappers into ChangeScene and its X sentinel restoring both axes. At 28078 saved placement words survive evaluation. At 29531 the formatter shifts the frame to hide the output pointer. At 30252 fade band, original brightness and hue select the returned color.

First carry and later stage edits rebuilt identically. Final [verification](verification.json) returned byte_identical true for source b1505028e6c6d5d60b562319636b065fe278bace7db30a289e037f9885849ea6. Refreshed [reading copy](reading-after.asm). Editorial audit pending. See [limitations](uncertainties.md).

## Final editorial acceptance after R2

The [final review](editorial-audit.md) supersedes C2 line numbers after the sound lists. Original evidence and [source](../analysis/c2/pre-editorial/game.asm) remain local. All 2296 entries and 2039 reviewed unit records passed the [toolkit audit](audit.json), including a byte-identical rebuild. Refreshed reading-after.asm. Pass-002 and its three unknown bytes are unchanged.

SHA-256
- source/game.asm 026e42cca3b28eee6712df85ebf1aaac05415d92d9aba08cdfea46a2dd06dca6
- reading-after.asm e87d9ad2ec435e98ac47ee883ece6b58477521b8226eb1330a35e1375a2dee7d
- review.json 14e5929254fc94976550bf2153bb34da8f62a1e34ff22acac95ce9c393b51fee
