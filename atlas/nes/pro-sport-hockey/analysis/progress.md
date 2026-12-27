# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 disassembly, incomplete

ROM classification: 88.79% (232776 / 262160 bytes classified; 29384 bytes unknown).

37881 code, 194895 non-code. 918 regions with evidence. 5407 accepted ROM instruction starts covering 11249 bytes including artificial scenarios. Full editorial review pending. Header 16 data, CHR 0–15 each 8192 Image, both fully classified. PRG 8 KiB banks below.

Bank | Code | Data | Classified | Unknown
---|---|---|---|---
0 | 1153 | 6802 | 7955 | 237
1 | 0 | 8192 | 8192 | 0
2 | 177 | 8015 | 8192 | 0
3 | 0 | 8192 | 8192 | 0
4 | 1197 | 6995 | 8192 | 0
5 | 719 | 7271 | 7990 | 202
6 | 1215 | 6858 | 8073 | 119
7 | 3023 | 3435 | 6458 | 1734
8 | 2671 | 7 | 2678 | 5514
9 | 357 | 7263 | 7620 | 572
10 | 4510 | 5 | 4515 | 3677
11 | 4712 | 0 | 4712 | 3480
12 | 6816 | 233 | 7049 | 1143
13 | 3877 | 81 | 3958 | 4234
14 | 1482 | 0 | 1482 | 6710
15 | 5972 | 458 | 6430 | 1762

Verified inspect and baseline once. An early pass-001 checkpoint captured only the initialized empty map before annotation finished. Superseded by map.validate, state.json save, maps/current.json export and [pass-001a verification](pass-001a-verification.json), byte-identical, map SHA256 4f2faed29c63439f148fc30f88f0a14703b4c1659a2808e80c8b19fc7b087fd2. Use generated/pass-001a/game.asm. No incoming leads. See [scenarios](scenarios.json), [investigation](investigation.md) and [exact half-open gaps](pass1-gaps.json). Evidence covers fixed vectors, PRG pair and scene dispatch, natural Super Cup and training, artificial period/result/ending, repeated graphics, audio and roster structures. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

Round 1 commentary started from pass-001a. No lead IDs consumed or produced in disassembly.

## Round 1 commentary, pass-001a

Current-source readability complete. All 232,776 classified bytes covered by reviewed units. All 152 unknown ranges explained without changing classification. Fresh rebuild byte-identical and reading-after.asm refreshed. Final editorial audit pending. See [review scope](../commentary/progress.md), [reading copy](../commentary/reading-after.asm), [verification](../commentary/verification.json) and [redirect questions](commentary1.md).

Round 1 redirect begins from pass-001a, no lead IDs yet. See commentary1.md.

## Round 1 redirect from pass-001a

Accepted counts unchanged at 232776 / 262160. No map edits, verification inherited from commentary. R1-CODE (9096 bytes) and R1-DATA (20282) ready for independent static review together. R1-HOLD six unresolved bytes. See [lead list](leads.json), [methods and handoff](redirect/r1/findings.md), [gap ledger](redirect/r1/proposal.json) and [instruction origins](redirect/r1/flow.txt). No new execution claims. No toolkit issues found.

Round 2 disassembly begins at pass-001a with R1-CODE and R1-DATA ready, R1-HOLD unresolved.


## Round 2 disassembly, pass-002 incomplete

ROM classification: 100.00% (262154 / 262160 bytes classified; 6 bytes unknown).

46,977 code and 215,177 non-code bytes across 1,160 regions with evidence. Header 16 data. CHR banks 0 through 15 each 8192 Image with zero unknown. PRG physical 8 KiB banks below. Rounding hides five unresolved intervals. Current commentary and final audit pending.

Bank | Code | Data | Classified | Unknown
---|---|---|---|---
0 | 1362 | 6830 | 8192 | 0
1 | 0 | 8192 | 8192 | 0
2 | 177 | 8015 | 8192 | 0
3 | 0 | 8192 | 8192 | 0
4 | 1197 | 6995 | 8192 | 0
5 | 769 | 7423 | 8192 | 0
6 | 1215 | 6977 | 8192 | 0
7 | 4085 | 4107 | 8192 | 0
8 | 2951 | 5240 | 8191 | 1
9 | 909 | 7283 | 8192 | 0
10 | 7261 | 931 | 8192 | 0
11 | 6205 | 1987 | 8192 | 0
12 | 7070 | 1122 | 8192 | 0
13 | 5065 | 3125 | 8190 | 2
14 | 1758 | 6434 | 8192 | 0
15 | 6953 | 1236 | 8189 | 3

[pass-002 verification](pass-002-verification.json) byte-identical, [checkpoint](../maps/pass-002.json) SHA256 fcf9c79c19fcb7b39580043bf34975778e46fa21c5e8f599325ad262a934c214. Internal state restored, map.validate OK, saved and exported. [Generated source](../generated/pass-002/game.asm). [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Leads](leads.json) reviewed against [physical partition](redirect/r1/proposal.json), [origins](redirect/r1/flow.txt), [contracts](redirect/r1/findings.md) and [independent checks](check2.py). [Annotations](apply2.py) are Static with 0.98 confidence except reset jump 0.85. No new natural reachability claim.

- R1-CODE verified +9096. Decoded every proposed start in its paired or fixed view, matching the flow ledger. All resolvable ordinary successors across 22544 old and new starts land on instruction boundaries after honoring the inline dispatch barriers. Verified 28 address groups against instruction starts. Checked manual seeds against contracts and neighboring routines, including 1F995 whose explicit F985 word contrasts with the isolated returns below. File 1FFED is bounded exactly by zero run and title. JMP absolute to the independently known reset vector works with no incoming register state, in fixed PRG. Stronger than a matching word or legal decoding alone. No caller assumed.
- R1-DATA verified +20282. Rechecked absolute references and nearby barriers. File 1C010 is 0E, completing pair identifiers 0,2,...14 at every 16 KiB start. Ledger references there are mapper writes, excluded as read evidence. Tested 64 offsets, both eleven-pointer strides and password bit totals. 16 list pointers at 1CADE independently tiled 1CAFE..1CF3E with four-byte records and single 80 terminators. Used generic data for visibly repeated structures with uncertain splits, including 10A48 sprite patterns and 17A80 bank tail. No retries for either verified lead absent contradiction.
- R1-HOLD blocked. File [102AB,102AC) CPU 829B pair 8/9, [1A458,1A459) A448 and [1B090,1B091) B080 pair 12/13, fixed [1E34E,1E34F) E33E and [1E46A,1E46C) E45A. The first four 60 bytes immediately follow returns. A448 sits between independently selected returns but neither carries flow through it. B080 precedes glyphs beginning one byte later. EA EA could delay a fallthrough into PPU work but the preceding RTS breaks that path. Padding, spare entry and removed-code remnants are locally indistinguishable. No direct successor or inline word supports entry. Revisit only with a distinct entry contract, independent alignment or fill evidence, or other discriminating inference. No reason to force PC.

[Scenarios](scenarios.json) and obs2 extend the artificial postseason. Aggregate drops zero, Frame details deliberately disabled. Across accepted traces 5441 distinct ROM starts covering 11313 bytes including artificial execution, compared with 5407 starts and 11249 bytes before. No previously unclassified fetch outside the supported batch.

[Ending replay](end2.py) saw champion persist, +23 ROM starts. A further 180-frame trace timed out and was excluded. [Timer shortcut](terminal2.py) used RAM $AD=10 decimal at scenes 35 and 36 after snapshotting each, +11 starts. Observed [congratulations](obs2/term2_0.png) and [return to 32](obs2/term2_1.png), matching update words A652 and A65F in banks 12/13 calling A68F. No distinct credits established. No concrete connection between other modes and the residual islands. Next review pass-002 source and the five intervals in R1-HOLD.

Round 2 commentary begins from pass-002 with six unknown bytes.

Round 2 commentary complete on pass-002. [Handoff](commentary2.md), [fresh verification](../commentary/verification.json) and [reading copy](../commentary/reading-after.asm). All 1,165 source regions reviewed with six bytes still unclassified. Final editorial audit pending. No toolkit issues found.

Round 2 redirect begins from pass-002. Review R1-HOLD against the new source.

## Round 2 redirect on pass-002

Incomplete. [Exact ledger](redirect/r2/audit.txt) and [rejection review](redirect/r2/review.md). R1-HOLD updated in [leads](leads.json). No ready leads, zero proposed or accepted. Matched strip arms, independent panel slots, caption extents, stack and alignment checks leave 102AB, 1A458, 1B090, 1E34E, 1E46A–B unresolved. No new execution, map or source changes. [Verification](pass-002-verification.json) unchanged. No toolkit issues found, see [report](toolkit-issues.md).

### Coordinator rejection decision on pass-002

I accept [the rejection review](redirect/r2/review.md) as terminal incomplete after reproducing its ledger and inspecting the source and actual slot words. The nested table ends at A447 as a target and the separate panel draw list uses A449. Neither describes a missing slot at A448. The 86-byte strip bodies differ at only three operands and each returns within its own extent. B081 begins independently addressed text, and CommitScene already branches to E33D. None of those exclusions proves that the next or intervening return byte is data. Other repeated returns occur in both code and data. The display callers enter E45C directly. The preceding two bytes could independently be timing instructions or spacers, with no comparable alignment pattern. Unlike the fixed reset jump, decoding does not establish a distinct destination or contract here. No additional test with a discriminating result is apparent. R1-HOLD remains unresolved, with no actionable lead. Final editorial acceptance follows on unchanged pass-002.

### Final editorial acceptance on pass-002

[Audit](../commentary/audit.json) passed for 1,165 regions and 1,510 unit slices. [Verification](../commentary/verification.json) identical to input, [reading copy](../commentary/reading-after.asm) refreshed. [Editorial notes](../commentary/progress.md) cover the revised status bar mechanics and symbols. The six bytes in the [terminal review](redirect/r2/review.md) remain unknown. No toolkit issues found.

## Terminal handoff, round 2, pass-002, classification incomplete

ROM classification: 100.00% (262154 / 262160 bytes classified; 6 bytes unknown).

46,977 code and 215,177 non-code. R1-CODE and R1-DATA accepted. R1-HOLD remains unresolved after [rejection review](redirect/r2/review.md). No productive next method identified. Final store and portable map validation passed. Both match pass-002 and the frozen commentary inputs. Checked the final reading copy against expanded source, verification and audit against source and input hashes, and all five residual intervals against the physical complement. [Archive selection](../archive-options.json) preserves seven additional results and handoffs. Only three superseded round-one instruction copies are omitted. No archive or publication performed. No toolkit issues found. Disk available 21 GiB, no scratch directory found.

## Round 3 disassembly, pass-003

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The user authorized a structural proof exception solely for the six remaining bytes. The map is complete under this exception. Evidence supports 262,154 bytes (46,977 code and 215,177 non-code). Six additional Manual Data bytes bring mapped non-code to 215,183. Their meaning and code versus data status remain unresolved. Confidence 0 records the lack of structural proof.

Before editing, the internal store matched pass-002. Its entire physical complement in decimal [offset, length] pairs was [[66219,1],[107608,1],[110736,1],[123726,1],[124010,2]]. The [R1-HOLD review](redirect/r2/review.md) remains valid. Four possible returns and two possible timing instructions could also be spacers. R1-HOLD remains blocked as an inference. R1-CODE and R1-DATA remain verified. No new investigation or gameplay. Execution remains 5,441 starts covering 11,313 bytes including artificial runs.

PRG counts use 8 KiB physical banks. Header 16/16 and each CHR bank 0–15 8192/8192 are evidence-backed, zero unknown.

Bank | Code | Supported non-code | Manual exception | Classified | Unknown
---|---|---|---|---|---
0 | 1362 | 6830 | 0 | 8192 | 0
1 | 0 | 8192 | 0 | 8192 | 0
2 | 177 | 8015 | 0 | 8192 | 0
3 | 0 | 8192 | 0 | 8192 | 0
4 | 1197 | 6995 | 0 | 8192 | 0
5 | 769 | 7423 | 0 | 8192 | 0
6 | 1215 | 6977 | 0 | 8192 | 0
7 | 4085 | 4107 | 0 | 8192 | 0
8 | 2951 | 5240 | 1 | 8192 | 0
9 | 909 | 7283 | 0 | 8192 | 0
10 | 7261 | 931 | 0 | 8192 | 0
11 | 6205 | 1987 | 0 | 8192 | 0
12 | 7070 | 1122 | 0 | 8192 | 0
13 | 5065 | 3125 | 2 | 8192 | 0
14 | 1758 | 6434 | 0 | 8192 | 0
15 | 6953 | 1236 | 3 | 8192 | 0

Used map.load and map.annotate with five unlabeled Data regions, preserving all 1,160 prior regions exactly. map.validate passed before and after. Saved store and exported map both passed separate validation and match [pass-003](../maps/pass-003.json) SHA256 8457910dec9a6e309e178aff124b69ee602682eed50fef0f2998bab123d9316f. [Fresh verification](pass-003-verification.json) confirmed a byte-identical rebuild of [pass-003 source](../generated/pass-003/game.asm). [Toolkit report](toolkit-issues.md) — no toolkit issues found.

Next handoff is full current-source commentary on pass-003. Preserve the manual distinction throughout. Prior editorial acceptance applies to pass-002.

## Round 3 commentary, pass-003

[Current-source readability](../commentary/progress.md) complete across 1,165 regions. Preserved [round two](round-2/commentary/) and reconciled all 1,510 reviewed unit slices. Updated five unlabeled boundaries for the six Manual Data bytes. Their code versus data status remains unresolved per [R1-HOLD](redirect/r2/review.md). No deferred source work or new leads. [Verification](../commentary/verification.json) byte-identical, [reading copy](../commentary/reading-after.asm) refreshed. No toolkit issues found. Final editorial audit pending.

## Round 3 redirect closure

[Pass-003 review](investigation.md#round-3-redirect-closure) found no gaps or ready [leads](leads.json). R1-HOLD remains structurally unresolved. Only the six waived bytes have Manual Data status. Proceed to final editorial acceptance. No toolkit issues found.

## Round 3 final editorial acceptance

[Strict audit](../commentary/audit.json) passed on pass-003 with 1,165 regions and 1,510 reviewed unit slices. Fresh byte-identical rebuild and refreshed [reading copy](../commentary/reading-after.asm). All five Manual Data intervals retain explicit uncertainty. [Editorial notes](../commentary/progress.md) record the context checks. No pending editorial work or toolkit issues.

## Terminal handoff, round 3, pass-003

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The map is complete under the user-authorized exception. Structural evidence supports 262,154 bytes, comprising 46,977 code and 215,177 non-code. The six Manual Data bytes at decimal physical [offset,length] pairs [[66219,1],[107608,1],[110736,1],[123726,1],[124010,2]] remain ambiguous. The [prior rejection review](redirect/r2/review.md) still applies to R1-HOLD. No new leads or reachability claims. See [retained conclusions](investigation.md) and [lead history](leads.json).

The validated [map](../maps/current.json), internal store, frozen commentary inputs and [checkpoint](../maps/pass-003.json) match. The [checkpoint rebuild](pass-003-verification.json) and [commented assembly rebuild](../commentary/verification.json) reproduced the unchanged input. Confirmed [audit](../commentary/audit.json) hashes, all review entries against the map and the [reading copy](../commentary/reading-after.asm) against expanded source. Reviewed units cover every evidence-backed byte. Five separate region reviews describe the manual exceptions.

[Archive options](../archive-options.json) retain the fallback record and verified [game profile](gameplay.md). All 24 Markdown files accounted for under the toolkit selection rules, including nine additional handoffs and findings. Only six superseded instruction copies marked for omission. No archive, cleanup or publication performed. Disk available 21 GiB, no scratch directory found. [No toolkit issues found](toolkit-issues.md).
