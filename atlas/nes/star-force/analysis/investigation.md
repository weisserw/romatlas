# Investigation ledger

Initial investigation brief. Follow workflow.md's completion and investigation contract.

### Round 1 disassembly result, pass-001

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

|Storage and physical start|Code|Other classified|Unknown|
|---|---:|---:|---:|
|Header 0000|0|16|0|
|PRG 0 0010|7326|866|0|
|PRG 1 2010|6767|1425|0|
|PRG 2 4010|125|8067|0|
|PRG 3 6010|869|7323|0|
|CHR 0 8010|0|8192|0|
|CHR 1 A010|0|8192|0|
|CHR 2 C010|0|8192|0|
|CHR 3 E010|0|8192|0|
|Total|15087|50465|0|

All 429 [internal regions](state.json) carry Static structural evidence at 0.98 confidence. CNROM CPU $8000-$FFFF maps to physical offset CPU minus $7FF0 in slots [0,1,2,3]. Other includes 32768 CHR image bytes. No input leads, no unknown complement. No claim of complete editorial work or exhaustive execution. [Scenarios](scenarios.json) report 1305 unique naturally sampled starts (2550 instruction bytes) and 1671 combined starts (3298 instruction bytes including edited branches), out of 7391 mapped instructions. Initial 90-frame traced probe timed out at 20 s and was discarded. Fresh replay sampled one frame per milestone, zero detail retention by design, no aggregate drops. The ending, boss and Game Over evidence uses edited RAM.

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) byte-identical. map.validate, save, export, checkpoint validation and regeneration succeeded. [Checkpoint map](../maps/pass-001.json) SHA-256 878f853d14263ba5621faeb7935fca406aab2ab1d50adf130acb82b23aa4f6c6. [Generated source](../generated/pass-001) rebuilt SHA-256 25658bb31bcb41ca5d4472f7d5443bca135596b8b74347253f13f5c06367522e. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

#### Structural checks and limits

[Discovery and contract walker](r1/static.py) plus [region construction](r1/build.py) document the exact scan. Construction expects the initial empty store and should not be rerun against the saved map. [Checks](r1/check.py) inspect static decoding. Vector-only discovery returned 2990 proposals. Replaced naive JSR fallthrough where $BC1A advances an inline cursor. $BDFA pushes a target-minus-one and saves its caller in task storage, $BE1B restores that caller, $B939 saves a suspended return and resets SP, $B901 resumes through RTS. $B2EF suspends with zero delay count, which disables the slot. No fallthrough into slot tables. $BD53 consumes triples until a zero duration. The 166 inline regions are excluded from code. Observed starts were additional roots. All final instructions are official and disjoint. Indirect jumps at $BE54 and $F252 have explicit stack and stream contracts.

$B635 multiplies type by four into $C759. Checked the 38 consecutive return words plus descriptor addresses against task bodies and property records before uniform FF. Handler starts include $B199 installing $B214 into offsets 7/8, so $B215 sets the clear flag. Additional static roots are not reachability claims. $A41B saves a replacement callback before stacked transfer, $A437 requests a bonus, $AD23 follows the saved $AD22 and $AE09/$AE32/$AE5B install successive callbacks. Actor handlers share indexed slot fields, yield points and retirement or explosion paths. $871D hides two groups through $8728, $97E5 prepares alternating rows with two task delays, $BFE9 packs the direction routine's return through $16. $BC25 backs up the stream cursor, $BC2E uses synthetic returns into the eight-handler table, $BC53/$BCE0/$BD35 wrap script processors by extracting and replacing the return PC. Static contracts support these routines even without a known caller. The ten contiguous $F255 handlers operate on common sound state and stream cursor before indexed period data. No assumption that every selector is valid.

Inspected absolute and indexed references, gaps, neighboring exits, repeated record fields and conflicts with samples. $96E2-$96E5 is a weak semantic case but the 00 00 08 FF literal fragment between an RTS and a referenced entry has no coherent competing path. Generic mixed regions preserve uncertainty about separators and table lengths. $9F56 points into packed terrain consumed through $86 by $939F, $88D8 loads enemy waves from $E000, $8AF2 takes screens, and $F527 indexes audio streams. Repeated patterns and adjacent starts, not absence of fetches, support the intervening non-code. Check [gameplay](gameplay.md) for route evidence. Next phase should review all source for readability, especially task-stack ownership, inline records, collision callbacks and audio dispatch. No ready leads were supplied or rejected.

### Round 1 commentary evidence

The $96E2-$96E5 bytes described above are the score addend for the center streak. $96CC loads the low and high immediates into $6B/$6C, then $B974 consumes 0,0,8 and the $FF terminator. This strengthens the existing data classification. The older static note remains historical. [Source](../commentary/source/game.asm#L4166). No structural gaps.

### Round 1 commentary correction — motion dispatch

The phase-one MotionHandlers evidence saying that $BC2E doubles the opcode is superseded. At $BC37 the bytes 06 00 AA shift memory at $00 then transfer A to X. NextScriptByte returns the stream byte in A. Indexed reads use the unscaled offset, so aligned words at $BC43 occupy offsets 0,2,...,14. Their values plus one remain coherent handler addresses. No adjacent little-endian $BC2E or $BC2D words occur in the 32 KiB fixed PRG. No natural selector or caller is claimed. The sound dispatcher instead shifts A directly. Other memory ASLs operate on the terrain bit register, replacement palette and APU pair mask. Source and reviewed summaries corrected. Frozen phase-one provenance retained.

### Round 2 disassembly result, pass-002

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

|Storage and physical start|Code|Other classified|Unknown|
|---|---:|---:|---:|
|Header 0000|0|16|0|
|PRG 0 0010|7326|866|0|
|PRG 1 2010|6767|1425|0|
|PRG 2 4010|125|8067|0|
|PRG 3 6010|869|7323|0|
|CHR 0 8010|0|8192|0|
|CHR 1 A010|0|8192|0|
|CHR 2 C010|0|8192|0|
|CHR 3 E010|0|8192|0|
|Total|15087|50465|0|


[State](state.json) and [validated checkpoint](../maps/pass-002.json) SHA-256 3d1c7f612060fe2ad61aa062fe87d2e21c17e5b4bd163b042c0b275d028ff889. [Generated source](../generated/pass-002) [rebuilt byte-identically](pass-002-verification.json) to 25658bb31bcb41ca5d4472f7d5443bca135596b8b74347253f13f5c06367522e. Restored pass-001 via map.load and updated 11 existing annotations via [map.annotate](r2/apply.py), adding three labels. All 429 regions retain evidence, Static provenance, 0.98 confidence, boundaries and views. Mapper 3 fixed slots [0,1,2,3], CPU minus $7FF0 for physical PRG. Exact unknown complement [].

[Verified leads](leads.json) against the [prior review](redirect/round1-static/handoff.md), ROM bytes, decoded consumers and [replayed checks](r2/results.txt). No new leads or unresolved structural conflicts.
* motion-offset — ASL $00 leaves A intact for TAX. Even byte offsets select eight biased handler words. No natural selection inferred.
* seed-suffix — $9156 contains the negative destination. $B732 selects $9158 and seven reads populate the projectile context, ending at $915E.
* center-addend — $96CC supplies $96E2 via $6B/$6C. $B974 adds 0,0,8 then stops at $FF.
* wave-overlap — 299 nonzero words select 96 starts. $E381 and $E389 share byte 8 with the next count. $E6F1-$E714 duplicates $B2BA-$B2DD.
* terrain-extents — 32 modeled inputs fit. $1A reuses its first row. Two nominal 320-byte direct sections end before $DD10. $DFA3 rotation supplies the type 9 neighbor at index $A4.
* sound-streams — 19 lists end by $F601. 53 roots cover $F602-$FD2E in the balanced traversal. The prior $FD69 reference is a typo for $FD67 ($FA). No suffix use inferred.
* chr-pages — The three known writes use Y=0,1,0. Physical $C010-$1000F is entirely $FF.

[Scenario history](scenarios.json) reused without new play or edits. [Audit](r2/verify.py) confirmed 7,391 mapped instructions, 1,305 unique natural sampled starts (2,550 bytes) and 1,811 combined starts (3,607 bytes) including artificial boss, late, ending, Infinity, Game Over and both Cleopatra samples. The earlier long natural route returned to Alpha. Probing further collisions offers little structural gain. Prior Cleopatra event probe establishes display only. No claim of a natural trigger or actual score. Next is full commentary review on pass-002 and editorial verification. [Handoff](r2/handoff.md). [Toolkit report](toolkit-issues.md) — no toolkit issues found.

### Round 3 disassembly result, pass-003

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

|Storage and physical start|Code|Other classified|Unknown|
|---|---:|---:|---:|
|Header 0000|0|16|0|
|PRG 0 0010|7326|866|0|
|PRG 1 2010|6767|1425|0|
|PRG 2 4010|125|8067|0|
|PRG 3 6010|869|7323|0|
|CHR 0 8010|0|8192|0|
|CHR 1 A010|0|8192|0|
|CHR 2 C010|0|8192|0|
|CHR 3 E010|0|8192|0|
|Total|15087|50465|0|

Restored pass-002 via map.load. [Updated five annotations](r3/apply.py) and added three labels. All 429 contiguous regions have evidence, Static provenance and 0.98 confidence. No changes to classification or execution views. Exact unknown complement []. Mapper 3 fixed PRG [0,1,2,3], physical offset CPU minus $7FF0. [State](state.json), [export](../maps/current.json) and [checkpoint](../maps/pass-003.json) SHA-256 1b1f9799a13438fac54ab90599b765b914a1328e6b08030eb94d293b8254664b. map.validate and checkpoint validation passed. [Generated assembly](../generated/pass-003) [rebuilt byte-identically](pass-003-verification.json) to 25658bb31bcb41ca5d4472f7d5443bca135596b8b74347253f13f5c06367522e.

[Both leads verified](leads.json) from [replay](r3/results.txt), ROM and [independent checks](r3/checks.txt). No new leads.
* terrain-extents — Two increments select column 20 and source 10. Including families $4F/$50/$54 still yields one type 9 in slot zero and maximum four registrations per row. Nominal awards 100 and 1000000. Maximum family lookup $EF54.
* sound-streams — Independent counted-body products give 60, 240 then 32, and 4 notes for the isolated loops. Stack peak six bytes. No playback or added cue root inferred.

Reused [scenarios](scenarios.json) including ordinary firing and movement and artificial late encounter, clear, ending, Infinity, Game Over and Cleopatra display. No further representative milestone missing or new edits. Natural sample 1,305 starts (2,550 bytes), combined 1,811 (3,607 bytes), 7,391 mapped instructions. No natural Cleopatra timing or payout established. [Handoff](r3/handoff.md) for full commentary and editorial review. [Toolkit report](toolkit-issues.md) — no toolkit issues found. 20 GiB free, no scratch directory.
