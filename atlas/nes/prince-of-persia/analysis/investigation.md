# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly — pass-001, incomplete

ROM classification: 100.00% (131087 / 131088 bytes classified; 1 bytes unknown).

Counts from internal state. Code 31106 including 11127 bytes of observed instructions (4918 distinct fetched opcode locations across both natural and artificial scenarios), data including text and iNES header 99981. Structural evidence present for 851/851 regions. Editorial commentary pending. Header 16 data bytes separate from physical PRG banks.

|8 KiB PRG|code|data|unknown|observed bytes|
|---|---:|---:|---:|---:|
|0|0|8192|0|0|
|1|0|8192|0|0|
|2|0|8192|0|0|
|3|0|8192|0|0|
|4|1035|7157|0|474|
|5|5444|2748|0|1282|
|6|0|8192|0|0|
|7|0|8192|0|0|
|8|0|8192|0|0|
|9|5564|2628|0|3186|
|10|2658|5533|1|1224|
|11|0|8192|0|0|
|12|0|8192|0|0|
|13|1388|6804|0|1014|
|14|8174|18|0|2276|
|15|6843|1349|0|1671|

No incoming leads. Fresh [baseline](baseline-verification.json) and [pass verification](pass-001-verification.json) byte-identical, internal map.validate OK and exported [pass map](../maps/pass-001.json) checked by checkpoint. Map SHA256 ec3b11c1300876c1391654cb3e829e254e510757824f439b02883364163af3d1. [Local source](../generated/pass-001/game.asm). [Toolkit issues](toolkit-issues.md) NES-001 confirmed input interface/documentation mismatch, workaround successful, no blocker.

[Scenarios](scenarios.json) describe unpatched Level 1, artificial Levels 6/13/14 and win sequence. Gains by trace deduplication order in [graph summary](pass1/result), detailed physical hits in linked scenario aggregates. First 3291 distinct fetch locations unpatched, remaining 1627 unique additions artificial. Jaffar combat unresolved, no further general playback expected to discriminate the isolated residual. No exhaustion claim.

Only residual [0x1471F,0x14720) bank slots [10,11,14,15] CPU $870F. RTS immediately after unconditional JMP CB1D and before independently called 8710. No fallthrough or direct edge found. Redirect should inspect indirect or split target consumers, analogous exit handlers and possible boundary residue. An isolated valid opcode alone does not establish code. Commentary should also review inferred boundaries, especially bank 2 AF07 and 9240. See [investigation](investigation.md).

### Pass 1 graph and bank contracts

[Instruction listing](pass1/list) gives file offset, PC, assembly, first predecessor PC (0000 for seeds). [Traversal](pass1/cfg.py), [extra seeds](pass1/extra), [helpers](pass1/static.py) and [transport](pass1/play.py) are local investigative records, originally run in scratch against empty internal state. Final manual additions are in pass-001 map. Analysis.discover_context on FF13/C008/FFEF with [null,null,14,15] static budget 40000 returned 35 candidates with no diagnostic or truncation, including reset SEI, PPU waits and interrupt save. Extended via bounded analysis.decode worklist up to 30000 instructions across returns, conditional paths and observed roots after mapper stops. No conflicting instructions or unmatched observed roots. Unresolved low-window edges in summary refer to paths without a propagated binding, many independently confirmed through other roots. Fixed slots only claimed for fixed-window fetches.

F2D3 shadows A at 06D1 and writes FFF0,Y against matching bytes. CB00, D8FC, D010 and E0E1 choose 16 KiB banks 2,4,5,6, D4A2 uses E0E1. NMI D141 and direct FFF4..6 writes select before low-window calls, EAE3 restores. Low-window in-bank continuation assumes same mapping on return. C0D5/86F8 establish 14 stage pointers per group. $CB42 phase table indexed through 8B04 and $842D fifteen negated F1..FF commands via F173/F1C3 lead to object handlers stepping $21 and fields indexed by $69. Sound ACFA uses split ADxx vectors with matching indexed duration and stream updates. Static contracts in extra do not require natural callers.

Pattern review compared adjacent code, indexed references and repeated layouts, including scanning possible pairs of JSR/JMP within large gaps. Apparent calls within masks repeated on plane boundaries, while those at 10370 repeat as FF-ended records and in bank 6 as 20 E0 E0 level runs. No coherent competing flow found. AF07 accessed at ACB4 overlaps apparent AEF9 branch destination, but taken decoding rapidly stacks PHP and enters calls outside mapped code. Retain as data absent evidence for such execution. File 9250..9257 exactly mirrors 1D250..1D257 at the same bank displacement but last JSR would take operands from independently observed screen code resulting in $25A2. This supports a partial non-executable copy. D798 mirrors adjacent D7DC fallback immediately after equivalent D6D8 tail transfers. Bank 2 A4EE jumps precisely to A4FF RTS across another tail path. These have stronger contextual evidence than the sole remaining isolated byte. Review if contradicted.

Level shortcut entered CB2B under clean game state. Victory gate A3DD checks stage 13, room 4, 0610 zero and 060F below 9D. Wrap 04D8 to reach A415 and again for A437. See [victory](pass1/couple.png), [terminal](pass1/story.png) and [trace](endrun.json). Natural execution and all level-specific interactions remain unproven by these edits.

## Round 2 disassembly — pass-002, manual exception

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

This counts the user-authorized batch exception. The original evidence standard supports 131087 bytes across 851 regions. The remaining byte has a manual decision record only. All 851 prior regions match pass-001 unchanged.

**Prior evidence.** The physical complement of the saved regions including the header was exactly `[[83743, 1]]` (decimal offset and length), [0x1471F,0x14720), PRG bank 10, CPU $870F in [10,11,14,15]. The $60 follows JMP $CB1D and precedes the separate $8710 entry. [Reference and pattern checks](redirect/r1/checked.txt) and [redirect review](redirect/r1/results.md) leave isolated RTS versus residue unresolved. R1-870F remains blocked as an inference, R1-AF07 remains rejected. No ready leads or new tests.

**Authorization.** The user explicitly waived structural proof for this one byte within the ten-byte batch limit. map.annotate added unlabeled region 853 as generic Data of unknown meaning, Manual provenance and zero structural confidence. No claim of execution, reachability or padding. Revisit if independent evidence appears.

Internal counts are 31106 code and 99982 data including text and 16 header bytes. The observed column counts instruction bytes in the saved map from prior [scenarios](scenarios.json), including artificial runs. No new gameplay, research or trace coverage.

|8 KiB PRG|Code|Data|Unknown|Observed|
|---|---:|---:|---:|---:|
|0|0|8192|0|0|
|1|0|8192|0|0|
|2|0|8192|0|0|
|3|0|8192|0|0|
|4|1035|7157|0|474|
|5|5444|2748|0|1282|
|6|0|8192|0|0|
|7|0|8192|0|0|
|8|0|8192|0|0|
|9|5564|2628|0|3186|
|10|2658|5534|0|1224|
|11|0|8192|0|0|
|12|0|8192|0|0|
|13|1388|6804|0|1014|
|14|8174|18|0|2276|
|15|6843|1349|0|1671|

Internal map.validate passed before and after annotation. Saved state, current export and [validated checkpoint map](../maps/pass-002.json) match SHA-256 afc28c7f3e47266a8cab4857a1af46396c93529af3f45d948ed49fb91db23773. [Generated source](../generated/pass-002/game.asm) rebuilt [byte-identically](pass-002-verification.json). [Toolkit report](toolkit-issues.md) lists one confirmed controller interface discrepancy NES-001 with a workaround, no new findings or blockers. Next review the current commentary against pass-002 and verify editorial fidelity before final acceptance.
