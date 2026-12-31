# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Input is the initialized workspace, no checkpoint or incoming leads. Baseline pending.
## Pass 1 baseline
Verified raw baseline d51b0285… after inspect, 262160 bytes. Mapper 4, reset $E7B0, IRQ/NMI trampoline pair $E000/3 in physical bank 15.

### Pass 1 discovery and progression
Confirmed fixed bank pair 14/15 after $E7D7, $FB97 and $FBA8 switch A000/C000. [Discovery](pass1/vectors.json) stopped at mapper context and the two RAM vector jumps. [Trace extracts](pass1/) and the dispatchers $804A, $8B24 and $8ED4 extend static closure. $0300 before $8028 bypasses early progression. Reached award ceremony and [THE END](pass1/theEnd.png) after clearing $0779 in the music wait. Artificial routes prove no ordinary reachability. Mapping batch pending. [Toolkit report](toolkit-issues.md) records NES-01.

## Pass 001 disassembly handoff — incomplete

[Pass verification](pass-001-verification.json) confirms a byte-identical rebuild. Internal map.validate, map.save and map.export succeeded, then checkpoint validation, generation and verification. Artifact SHA-256 values are in the report. [Frozen map](../maps/pass-001.json), [source](../generated/pass-001/game.asm), [evidence and unresolved questions](investigation.md), [scenarios](scenarios.json), [research](gameplay.md). No incoming leads. No toolkit edits. [NES-01](toolkit-issues.md) is one confirmed documentation/API mismatch, worked around with full controller button arrays. No blockers.

All 1,102 regions have structural evidence. Observed ROM starts total 7,132, covering 15,600 bytes, including 7,571 ordinary and 8,029 additional artificial-route bytes. PRG RAM excluded. The other 22,425 code bytes use static contracts and control flow. Startup, pause, character selection, cave, interiors, multiple flights, hangar, compactor, trench, ceremony and final screen sampled. No natural late-game reachability claim. Full source commentary and editorial review pending. Thirteen isolated possible returns remain unresolved despite rounded percentage. Redirect should investigate indirect contracts, alternate views and data boundaries after commentary.

ROM classification: 100.00% (262147 / 262160 bytes classified; 13 bytes unknown).

| Physical region | Code | Data incl. image, text, padding | Classified | Unknown | Fetched instruction bytes |
|---|---:|---:|---:|---:|---:|
| iNES | 0 | 16 | 16 | 0 | 0 |
| PRG 0 | 3881 | 4310 | 8191 | 1 | 339 |
| PRG 1 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 2 | 3875 | 4317 | 8192 | 0 | 1547 |
| PRG 3 | 2319 | 5872 | 8191 | 1 | 712 |
| PRG 4 | 459 | 7733 | 8192 | 0 | 344 |
| PRG 5 | 506 | 7686 | 8192 | 0 | 484 |
| PRG 6 | 81 | 8111 | 8192 | 0 | 0 |
| PRG 7 | 3649 | 4542 | 8191 | 1 | 1910 |
| PRG 8 | 802 | 7390 | 8192 | 0 | 772 |
| PRG 9 | 5627 | 2565 | 8192 | 0 | 1536 |
| PRG 10 | 968 | 7221 | 8189 | 3 | 784 |
| PRG 11 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 12 | 56 | 8136 | 8192 | 0 | 0 |
| PRG 13 | 817 | 7375 | 8192 | 0 | 224 |
| PRG 14 | 7422 | 767 | 8189 | 3 | 3329 |
| PRG 15 | 7563 | 625 | 8188 | 4 | 3619 |
| CHR 0 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 1 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 2 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 3 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 4 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 5 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 6 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 7 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 8 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 9 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 10 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 11 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 12 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 13 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 14 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 15 | 0 | 8192 | 8192 | 0 | 0 |
| Total | 38025 | 224122 | 262147 | 13 | 15600 |

Unclassified single bytes, hexadecimal file offset (bank, CPU view)

- `019C5` (0, $B9B5)
- `0754E` (3, $B53E)
- `0F16D` (7, $D15D)
- `144CB` (10, $A4BB)
- `148D4` (10, $A8C4)
- `14995` (10, $A985)
- `1CA0F` (14, $89FF)
- `1DBBD` (14, $9BAD)
- `1DD61` (14, $9D51)
- `1E43A` (15, $E42A)
- `1E4EF` (15, $E4DF)
- `1ED4B` (15, $ED3B)
- `1FD16` (15, $FD06)

## Round 1 — commentary active

Input pass-001 verified byte-identical. No incoming redirect leads. Coordinator reported the rounded percentage and 13 unresolved bytes before commentary.

## Round 1 — commentary handoff

[Current-source review and reading checks](../commentary/progress.md) cover all 1,115 entries from pass-001, including the 13 unresolved single-byte boundaries. [Fresh verification](../commentary/verification.json) was byte-identical and [reading copy](../commentary/reading-after.asm) refreshed. See [remaining questions](../commentary/uncertainties.md). No new toolkit issue or blocker. [NES-01](toolkit-issues.md) remains documented. Classification and reachability unchanged. Final editorial acceptance pending.

Coordinator checked TickVoice pattern flags, ScanSpawnCells bucket iteration, ScaleSigned parity and UnpackStream addressing, run length and PPU buffering in the reading copy. Probe-count and zero-width clarifications incorporated. Current readability accepted.

## Round 1 — redirect active

Input pass-001 and reviewed commentary 28e904c1. No prior redirect IDs. Investigate isolated returns and related open questions.

## Round 1 redirect handoff — incomplete

Pass-001, reviewed source 28e904c1. [Review and exact ledger](redirect/r1-entry/review.md), [lead history](leads.json). Tested physical aliases, dispatch and stack paths, expanded overlay, independent bounds, type 63 and repeated RTS placement. Five blocked lead groups, none ready. 262,147 of 262,160 classified and 13 unknown. Zero proposed, zero newly accepted. Prior counts and verification unchanged. [NES-01](toolkit-issues.md) remains one confirmed documentation/API issue with workaround, no blocker. Coordinator rejection review pending.

## Round 1 — coordinator rejection review

I inspected [the rejection review](redirect/r1-entry/review.md), [ledger and controls](redirect/r1-entry/closure.txt), audit logic and relevant readers in the assembly. R1-transfer and R1-return remain ambiguous. The branches skip the gaps or lead elsewhere, and the supported paired returns at file $146EB/C have distinct branch destinations. The clustering of $60 between code spans supports intentional placement but cannot distinguish a safe separator from a callable return. The negative alias and stack results apply to the inspected contracts only. No proof of natural invocation is required.

R1-stage ends at an exact bit boundary with no extra refill. R1-types cannot extend either array just because animation directories allow type 63. The contact pointer would read in bank 3 and the replacement would consume the first ScrollFrame instructions, unlike both established record forms. R1-shadow would require an index beyond the shifted tile domain. None of those individual exclusions proves an isolated byte is code or data. These cases differ from contiguous generic data runs and from unobserved routines with independent state and continuation evidence. No useful revised test survives. The progression checklist includes the ceremony and exit. Accept terminal incomplete classification from pass-001. Final editorial acceptance pending.

## Pass 001 final editorial acceptance

[Editorial review](../commentary/editorial-audit.md) and [configured audit](../commentary/audit.json) passed for 1,115 regions and 1,338 units. [Verification](../commentary/verification.json) byte-identical and [reading copy](../commentary/reading-after.asm) refreshed. Classification remains incomplete with 13 unknown bytes. No new toolkit findings. [NES-01](toolkit-issues.md) retains its workaround.

## Round 1 terminal handoff — incomplete ROM classification

ROM classification: 100.00% (262147 / 262160 bytes classified; 13 bytes unknown).

The percentage rounds up. Final checkpoint [pass-001](pass-001-verification.json) has 38,025 code and 224,122 non-code bytes. The 13 file offsets above exactly equal the unclassified complement and the [lead ranges](leads.json). No ready lead remains from R1-transfer, R1-return, R1-stage, R1-types or R1-shadow. The [rejection review](redirect/r1-entry/review.md) gives the evidence and alternatives for each. No orchestration blocker. Reopen only on a changed premise or new evidence.

Both configured store and map validation passed. The current state, portable map, pass-001 map and frozen commentary inputs match SHA-256 a55fb19db933d9e7503afd97ff84d05f7c70833ac1dae00b26d2d99f04e42631. The [audited source](../commentary/editorial-audit.md) matches the refreshed reading copy and verification digest. Observed coverage remains 15,600 bytes, including artificial routes. [NES-01](toolkit-issues.md) has a workaround.

[Archive options](../archive-options.json) select the redirect plan and review. The omitted counts worksheet is reproduced verbatim in this record and the investigation ledger. All additional Markdown accounted for. No archive, publication or cleanup performed.
