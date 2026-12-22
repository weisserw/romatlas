# Pass-001 redirect · room resources

Fixed PRG [0,1,2,3]. File = CPU minus $7FF0. CHR 2 offsets below are relative to file $C010. [Check](check.py) verifies the families by following pointers from all directory entries, comparing computed lengths to adjacent origins and inspecting the decoded instruction graph. Ranges are half open. [Source](../../../commentary/source/game.asm) symbols identify consumers.

LoadStageRecords reduces stage modulo 32 and computes 22*n. SaveStageForRoom instead uses the current roomKind (all values 0 through 5 represented) to select $2C0 + 26*k. FetchRoomResources reads **26** bytes to $40 either way. For ordinary fields the last four alias the next entry's beginning. Only side rooms use these bytes as schedule pointer, seconds and divider. ReadDirectoryBlock consumes seven LE offsets and copies fixed windows of 26,16,16,4,32,33,16 bytes respectively to $0500, $051A, $052A, $053A, $053E, $055E and $0080. Windows can continue into neighboring records. RamAddressList replaces the first six pairs and biases the first pointer by -4.

| CHR 2 offset | Layout and decisive consumer |
|---|---|
| 0000–02C0 | 32 ordinary descriptors |
| 02C0–035C | Six side descriptors. Entry 3 loads kind 0, the warp. Others load 4, the timed mode |
| 035C–0634 | 28 distinct field directories of 13 PRG row pointers. BuildFieldRow starts at 4, GetFieldRowPointer uses $04FC,Y, ends at 30 |
| 0634–07E4 | 27 background palettes, 16 bytes each |
| 07E4–0864 | Eight sprite palettes, 16 each, both sets used by LoadRoomPalettes |
| 0864–0898 | 13 four-byte endpoint sets for TryPairedCell |
| 0898–097D | 32 spawn records. VariantIndices selects bytes 0–4. At $0543 the kind follows. Nonzero adds a count and that many cells for MatchRoomSequence |
| 097D–0A63 | 18 distinct actor lists. Count plus four bytes per slot/type/state/cell tuple. See InitListedActors and LoadListedActor |
| 0A63–0B41 | 28 reward lists. Default, payload byte length, type/cell pairs searched backwards by FindCellReward |
| 0B41–0B55 | Alternative 16-byte background and four endpoint bytes |
| 0B55–0B67 | Three four-byte PollScriptedActor tuples ending at $B61 sentinel FF. $B62 empty actor list and $B63 default with one reward pair |

All ordinary variable-length records above end exactly at the next distinct origin. The $B67 end is a logical boundary only. Copies reach through $B82. No inference about remaining graphics tile divisions from these windows. ReadResourcePage selects $1800, $1900 and $1A00 for 255 bytes each. EndingPage's incbin tail after $1AFE has no demonstrated ending command role.

The row pointers cover exactly **94** aligned PRG starts at CPU $9230 through $9800. ExpandFieldRow reads sixteen columns per start. Label file $1240–$1820 as field metatile rows inside DefaultEffectTokens' current incbin. Next file $1820–$1880 is six 16-byte phase records. The directory phaseList points to CPU $9810/$9820/$9830 and AdvancePhase adds 0/16/32/48, with fields including +5 and +11 used by ResetPhaseCounters. At file $1880, $188A, $189E are PollRoomSpawn schedule bases (CPU $9870/$987A/$988E). Zero reads a replacement index, so avoid claiming all 32 masked positions as independent entries. Labels are editorial refinements within accepted data. No structural change required.

## Control flow and limits

[Check output](check.log) compares accepted code byte sets with disassembly's analysis/scratch/cfg (reconstructible by cfg1.py), then checks decoded successor exceptions. Only B368 and E740 jump indirectly. Existing DispatchObject and DispatchInline contracts still account for both, including the five inline lists. C01B and D5A4 follow opposite conditions on unchanged flags. B346 branches to B34A only on an X mismatch. B33F saves X at $DB and B344 compares it upon return. The ordinary $B349 load requires its $00 low operand. Replacing that operand at file $335A with a standalone BRK would break its accepted decoding. Both natural.json and this run reach B346 without a sampled mismatch. No proof that a mismatch is impossible.

For isolated jumps at B6CE, B7F0, B913, D61B, each fits exactly between independent actor continuations and shares the normal CB14 slot contract. B49D similarly shares D10B. A700 sets PPU and stack then enters startup. D9BF tests the D3D0 result and rejoins actor flow. E2DF reuses E2DC/E2DE stack exits and E462 enters E464's compare-dependent unwind. No conflicting incoming data reference or new selector surfaced. None fetched in these samples. Conversely, 06 at CFDB and E1 at DCA4 would consume independently entered instructions. ED70 and A57D jump stubs reproduce the corresponding comparison and target operand context. BFDF/BFF6/C00A fragments follow unconditional jumps and their apparent relative targets are inside operands. Keep these skipped bytes as data. Original patch history is unproven.

CheckSpecialAttack permits states $A–C after overlap and sets $04D3,Y to 1. TrySpecialChain can set 2 and reach FinishChainHit on a third count. D36B's unofficial NOP and indirect comparison preserve A, so D36E stores the pending value into $04D2,Y before CreditChain increments values below 3. The comparison can read memory, so it is unsafe to erase it. Neither D364 nor D36B was sampled. Forcing a flag would not resolve the outstanding natural timing. No new attacker path requires a different boundary.

The FFFF prefix at file $10 precedes the explicit $8002 base. The ten mixed bytes at file $8000 lie between title and vectors. No supported transfer into either, or new reader constraining field names. Audio streams, graphics past copy bounds and individual action effects lack independent constraints for further partitions or visible names. No unresolved structural interval. Ending mode 18 calls AnimateEnding then AnimateDisplayPlayer, whose timeout advances to 19 RestartField. No separate credits path evident. The prior ending visit, later stages and new bonus/warp samples suffice for representative coverage. Further controller variants, continue, ordinary door/keys and alternate warps would primarily establish natural routes or repeat shared dispatch.

## Runtime record

[return.py](return.py) and [log](return.log) retain two fresh branches of the [initial experiment](probe.py) extended through return to play. Room0 and room1 frames from the first run show the countdown and WARP. In mode 33 exit 134 already selected stage 4 before the planned exit patch, so the two subsequent writes simply reasserted the same values. The test demonstrates movement selecting the warp within an artificial entry. No assertion of ordinary access. See ../../scenarios.json. All 2,373 distinct sampled starts are accepted, zero aggregate drops, zero-capacity detail discarded intentionally. Each named JSON contains trace summary and coverage. Award trace is timed after payout, during restoration. All changes local to research. No new mapping proposal.
