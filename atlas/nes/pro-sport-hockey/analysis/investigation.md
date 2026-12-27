# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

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

### Evidence and handoff
- dis1.py checks each contextual root against physical PRG mapping, excluding deliberately invalid early edits. Reset $FD14 [0,1,14,15], NMI $F887 and IRQ $FA84 fixed last bank. All begin with interrupt masking and initialization or context saves. Vector-only discover_context returned 52 candidates, no diagnostics. walk1.py expands directly with analysis.decode, maintaining the game's paired window contract and stopping ordinary paths at indirect transfers. $E098 reads the old pair tag and uses MMC3 6/7 to install $64 and its successor, indexing the new bank header via $63 then JSR $E0FE / JMP ($63), restoring the old pair. $69 high bit adjusts CHR mode, not PRG mode. Fixed code views leave lower slots unspecified unless observed. Table entries validated against downstream implementations and neighboring entry bounds, not evidence of selection. No invalid opcode rejects after excluding bad edits. $E000 and $E017 pull the caller address off stack and use twice A plus one as the offset into inline LE words. Thus no normal fallthrough. $F978, $F9AA, $F9D0 and $800B/$8071/$80C0 in 12/13 give three main lists and three parallel 37-entry lists bounded by following routine starts. $E313 queues X/A as scene/subscene. $60 high bit causes reentry at $F7D0. RAM execution excluded.
- apply1.py maps only accepted instruction boundaries, using one exact representative view per observed span with alternate banks retained in obs1. Replay captures are [frame count, intended buttons, state, summary, contextual roots]. Zero detail capacity drops Frame detail by design, zero aggregate drops. Initial 120-frame full-trace probe timed out at 89, long 1097-frame untraced step exceeded 30M ticks. Split routes in scenarios.json supersede both. Snapshot files same-build local only. p1.py uses buttons array. Original exploratory play1.py and hock1.py predate this change. Natural mode select, training and match expose overlapping systems, artificial terminal route adds trophy presentation. No evidence of further major different levels. $8392 in 8/9 borrows 59 seconds, tests $56–58 then flags $4EC. $85B0 in 10/11 advances $A9, compares $611 and scores. $9772 in 12/13 checks $4F2 against 7 and winner to send $1F. Additional uninitialized scene edits have lower evidentiary value.
- Data inspection used immediate code neighbors, walk1 references and conflicts, samples across each block and recurring graphics rows, compact values and uniform tails. No immediate LDA/STA pairs within large generic spans. $C59B file roster base + $180 per team, 288 FF-terminated 32-byte records. Unresolved semantics for compact streams and mask patterns. Title exact ASCII only, following duplicate Y outside. CHR role based on board and physical layout, no claim every tile rendered.
- Next redirect should bound remaining $E000/$E017 inline arrays (see walk1.py final print, especially $1404D, $10119, $161BB file offsets), inspect index producers and handler contracts before propagating. Remaining mixed handlers and tables lack obvious fixed counts like scene lists. Inspect bank 14 $CACE file $1CADE onward for pointer/stream and graphics separation, and $A6D7 file for paired RAM swap routines flanked by words. Review $1FFED JMP reset before title for independent origin support. No generic rejection of these ranges. No ready leads supplied.

## Redirect 1

Pass-001a commentary complete. [Redirect findings](redirect/r1/findings.md) cover inline and interrupt dispatch, additional routines, non-code checks, bracket exclusion and six deferred bytes. [Walk](redirect/r1/walk.py) and [partition](redirect/r1/proposal.json) are proposals only. Two ready IDs in leads.json. No conflict with prior byte ownership found. Review this combined batch before further research.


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

## Round 2 redirect on pass-002

Incomplete. [Exact ledger](redirect/r2/audit.txt) and [rejection review](redirect/r2/review.md). R1-HOLD updated in [leads](leads.json). No ready leads, zero proposed or accepted. Matched strip arms, independent panel slots, caption extents, stack and alignment checks leave 102AB, 1A458, 1B090, 1E34E, 1E46A–B unresolved. No new execution, map or source changes. [Verification](pass-002-verification.json) unchanged. No toolkit issues found, see [report](toolkit-issues.md).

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

## Round 3 redirect closure

Verified continuous pass-003 coverage from file offset zero through the image end. All 1,160 prior records match pass-002. The five Manual Data regions match [R1-HOLD](leads.json) exactly. The [reading copy](../commentary/reading-after.asm) at lines 7355, 24022, 25253, 28870 and 29096 preserves the [prior review](redirect/r2/review.md). Adjacent returns, selector domains, caption extents and scroll entries constrain the boundaries but leave the four possible returns and two possible timing instructions ambiguous. The waiver assigns generic data of unknown meaning without establishing structure or reachability. No new entry, slot or fill evidence, uncovered intervals or actionable leads. No experiments repeated.
