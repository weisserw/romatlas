# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 2 • pass-002

The map and internal state both changed from 90617917 to c5ef18a4. Preserved the entire prior tree under ../analysis/round-1/commentary before preparing this baseline. Both frozen hashes match their current inputs. Checked ROM identity, physical offsets, lengths, kinds, evidence and views before carrying 1,387 unchanged regions. Replaced 14 old spans with 45 reviewed regions using ../analysis/d2/results.md and ../analysis/redirect/r1/ledger.md. The local migration helpers changes.py, carry.py and finish.py are historical records. Running them again would overwrite later work.

All 1,432 regions and 2,643 units reviewed, including three explained unknown bytes. No classified ranges deferred. Checked source references and unit partitions throughout. Matched 29,620 PRG mnemonics to the baseline in physical order and verified code unit offsets against instruction boundaries. Corrected unit CPU addresses to point at their own starts within each region. Reviewed long or misleading summaries, jumps into shared paths, table references and overlay names. Examples include FormatVideoNumber, ApplyContactReaction, InitializeSceneFromUpload, StageSelection, PhaseMessages, RefillAmounts and PercentThresholds. Removed repetitive loop annotations that confused scratch and output arrays.

The 63,039 PRG Code bytes are separate from 645 bytes of embedded 6502 instructions assembled in CHR Data. Selectors $17 through $23 have local tags, code, physical source references and RAM context notes. RunSoundTest uses TrackBase in RAM. StartFirstGroup and TogglePartner branch across neighboring headers into shared bodies. ResourceDirectory includes all 36 descriptors. See uncertainties.md for coverage limits.

Final commentary verify rebuilt byte-identically with ROM SHA-256 d1ac260d9b0084469da292a42f06a49ec9042f80be85ad6d8909daa15828aaaa and game.asm SHA-256 c87e52bbd7581ce42466e3f03285db665d2d00aa181c1e4c10c2dc8499f2b3b3. Refreshed reading-after.asm. Editorial audit remains pending. No lead IDs assigned.
