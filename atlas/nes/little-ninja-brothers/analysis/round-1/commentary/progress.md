# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 • pass-001

Frozen map and internal state both match the current files (SHA-256 9061791749539c916071d967df579da7182b4ae06338b1816681f487d2876171). Reviewed all 1,401 regions including 13 explained unknowns. The 2,601 unit records cover physical spans with source locations and available execution views. No classified range deferred. Editorial audit remains pending.

The local pass used control-flow and operand analysis for systematic branch, access and handler naming, with targeted interpretation of the shared routines. Coverage includes 29,621 instruction starts, 88 word tables, the inline stack contracts, PRG and CHR data, and the alternate CPU names for shared scratch storage. Pair 0 handles audio voices and requests, pair 2 menu and password paths, pair 4 script slots, pair 6 sprite lists, pair 8 tile data, pair 10 mode selection and player panels, pair 12 object state and damage, and fixed banks 14 and 15 contain arithmetic, frame, PPU and MMC3 services. Worked examples include QueuePlayerPanel, FormatDecimal, GainExperience, LoadRamRoutine and StreamVideoResource. The local Python helpers are historical first-pass tools, not migration tools. Do not rerun them over edited source. Preserve this tree and its inventory when carrying work to a changed map.

The final fresh commentary verification rebuilt byte-identically (SHA-256 d1ac260d9b0084469da292a42f06a49ec9042f80be85ad6d8909daa15828aaaa). The reading copy was refreshed. See uncertainties.md for bounded redirect checks and interpretation limits. No lead IDs consumed or assigned.

### Round 1 revision • same checkpoint

Rechecked terse register and call-order summaries across all code-bearing pairs. Replaced chained names and descriptions with conditions, packed fields, lifecycle and data flow, including RequestSoundWithFallback, ReadPartnerValue, DispatchScriptByte, ReadSceneScript, SelectRelatedSlot, CompareObjectBounds, DivideUnsignedByte and DecodePpuRecord. FallbackSound and SavedBackgroundPalette alias the same byte in different paths. Slot and command numbers remain table indices where the game concept is uncertain. The revised review contains 2,603 units over all 1,401 unchanged physical regions. Fresh verification passed byte-identically and read refreshed reading-after.asm. Source SHA-256 11963d256d7f6418086a41f5228a39e4bca9cd6fe1d058ad7ae0b36b369afb1e. Editorial audit remains pending.
