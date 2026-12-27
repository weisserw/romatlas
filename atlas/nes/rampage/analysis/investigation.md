# Investigation ledger

Round 3 records the one-byte Manual Data exception. The preceding rounds retain the evidence and unresolved interpretations.

## Round 1 • pass-001 disassembly

Empty incoming lead queue. No previous investigation to reopen. Local artifacts under [pass1](pass1/) and [scenarios](scenarios.json).

- D1-boot verified. Header identifies mapper 4 and physical offsets. Vectors at $2000A point to $DA41, $FC99, $DAC6. Initial slots [0,1,14,15]. Reset disables interrupts, initializes PPU/MMC3, clears RAM, calls audio then reaches $C080. Matching interrupt prologues save registers, read PPU status or acknowledge IRQ. Static discover_context (600 instruction budget per vector, use_observed false, candidate counts 15/4/8 NMI/reset/IRQ, no diagnostics or budget stops) conservatively ends at stores/calls. See vector0x*.json. Boot stepped to title. No need to repeat.
- D1-route verified. [Gameplay](gameplay.md) and scenario recipes include artificial branches explicitly. All named steps completed, trace capacity zero intentionally drops all detail while aggregate_dropped=0 for every saved summary. Context pagination, retained bank slots, CPU aliases and artificial tags in each step group's JSON. Individual observed code annotations cite first supporting group, prioritizing unedited runs. Aggregate Instruction starts plus immutable operand lengths, no successor-only promotions. Natural byte increments boot/start/choose/level/action/strike 2181/328/224/214/6112/1840. Artificial additional increments lastInit/lastAction/exit/postInit/film/credits/roll/names 450/834/722/2810/179/253/8/70, mid/impact/weekly/motel/lost/timeout 0/956/2/630/322/298. Only short trace windows, untraced frames used for navigation. Mid and weekly fade timings superseded by later active samples. Day 128 and weekly branches established. No need to replay other cities to resolve isolated skipped bytes.
- D1-flow verified. [walk.py](pass1/walk.py), [add.py](pass1/add.py), [walk.txt](pass1/walk.txt) give physical starts, CPU addresses and decodes. Bounded unique PRG instruction traversal, 29979 starts, no overlaps. Fixed $C000 and $E000 windows stay in banks 14 and 15 because MMC3 selectors here use mode 0. $F840/$F8B0 select low bank by register 6, $F84D/$F8BF select high by 7. Static views leave unneeded switch slots null. $FC05/$FC41/$FC81 load sound bank 12 for the three $8000 jump stubs, with APU writes and saved bank restoration. Main $C874 onward and $D4DA onward load bank vectors, stack high/low of continuation minus one then JMP ($91), justifying synthetic returns. $D508 specifically uses $9000 in bank 7. $C002..43 and $FF00..08 are adjacent jump stubs to matching services.
- D1-tables verified. [targets7](pass1/targets7.json), [8](pass1/targets8.json), [9](pass1/targets9.json), [12](pass1/targets12.json), [13](pass1/targets13.json) are pointer hypotheses. Dispatch code and adjacent independent handler boundaries support the spans. Bank 7 $9447 and 9 $ACA1 double object number minus one and jump via $18 with stacked continuation. Bank 8 $ACAA does likewise via $10 for player state. Tables end where first adjacent handler or independently traversed code begins. Body checks include common $68-indexed $05B7 records, updates and drawing calls, or $7D player-state reads, writes and RTS. Bank 12 $83F3/$84AB normalize stream command from $90, $8631 doubles and dispatches via $EB into stream/voice handlers through $89D2. $8561 BNE follows LDA #$80, so false fallthrough to $8563 rejected, independently indexed by $8515. Bank 13 $A5BE chooses transition handlers ending at common $AF23, scene $18 supported by $A1AF and palette data immediately after vectors. No full selector reachability implied.
- D1-clones verified structurally. [Additional roots](pass1/add.py) checked jointly against surrounding code, not promoted by legal decoding. Bank 2 $B706 supplies signed parameter $0D for $B70A, $B9D1 stores state at player offset 6 then calls $B387. $BC34 compares coordinate bounds like $E6E9 and $BC52 matches shift/add multiply. Banks 2/10/11/13 duplicate $F812..F930 mapper library including 8-byte selector table, address-adjusted internal calls and RTS boundaries. Banks 7/9/11 share gated increment/decrement helpers on $10:$11 or $00 using $01 direction, carry and $A3/$A4 phase, plus object slot handling and range tests. Some decrement arms are skipped by backward branches but retain complete matching low/high subtraction and shared return. Bank 10 $A459 compares two lookup results through carry, $B290/$B2BA form PPU addresses, $B364 matches $EA32 divide and $B3A6 resets display flags. Bank 11 $A9F6 tests active state and triggers sound, $B8E3 multiplies. Bank 13 $A40B assigns the neighboring case value with common join. Fixed $D054 operates on $7B state, $D0E0 stores paired flags, $D713/$D84F construct PPU queue updates, $E745/$E83B/$E8B0 select layout banks and restore temporaries or return attributes. $FAF4 uses controller bit tests, $FB46 combines three digit positions into $B4. No natural execution inferred.
- D1-data verified. [apply.py](pass1/apply.py) contains interval-specific evidence. Header-defined PPU CHR and 16 PRG banks split by physical boundaries. Indexed references, layout runs, table endpoints, structured tile and attribute patterns, sprite groups, command streams, recurring strings, ordered directories and $FF tails inspected against candidate control flow. Broad data labels describe contents, not exclusive schemas or claims every cell is read. Compact index sets without firmly recovered semantics use generic data. $8000 headers with $FFFF precede repeated low-bank directories. No RAM execution mapped to ROM.

### D1-residual • blocked for this pass, hand off to redirect

File offsets inclusive. No observed or ordinary direct edge into these intervals in [walk](pass1/walk.txt). No input lead IDs. The questions concern structural role, not proof of execution.

- $14466..68 (bank 10 at $A456, $A000 slot) JMP $A497. The preceding $A455 RTS terminates an unrelated flag setter. Target is the common return of the following $A459 comparison. Test whether surrounding code-generation patterns independently support a skipped tail jump, or just a plausible three-byte decode.
- $184C3 (bank 12 $84B3, $8000 slot) single zero between JMP $849F and entry $84B4. Neither BRK nor a one-byte constant has a demonstrated contract. Look for local sound engine alignment, marker or indexed access evidence before classifying.
- $1C20E (bank 14 $C1FE), $1D914 (bank 14 $D904) isolated RTS after JMP $C0F1 and JMP $D8A8 respectively. Test enclosing procedure epilogues against analogous branch joins. The first is the main loop, the second a queue-update tail. Valid RTS alone insufficient.
- $1CE1D..1F (bank 14 $CE0D) JMP $CCA5 after terminal JMP $CE9A and before BEQ target $CE10. $CCA5 uses current $7B object and is a known internal branch target. Compare longer object dispatch and redundant jump sequences for independent loop/stack constraints.
- $1EE46..48 (bank 15 $EE36) three $EA bytes skipped by both $EE31/$EE33 before $EE39. Repeated NOPs favor a deliberate reservation but may be code or non-executable fill. Compare skipped triplets, other timing NOPs and related loaders. No general rationale for other gameplay pressing these paths, do not repeat existing routes just to reach their destinations.

### Verified pass-001 counts
ROM classification: 99.99% (196612 / 196624 bytes classified; 12 bytes unknown).

| Storage | Code | Data incl. padding | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 0 | 0 | 8192 | 0 |
| PRG 1 | 0 | 8192 | 0 |
| PRG 2 | 7038 | 1154 | 0 |
| PRG 3 | 0 | 8192 | 0 |
| PRG 4 | 0 | 8192 | 0 |
| PRG 5 | 0 | 8192 | 0 |
| PRG 6 | 0 | 8192 | 0 |
| PRG 7 | 3148 | 5044 | 0 |
| PRG 8 | 8028 | 164 | 0 |
| PRG 9 | 8044 | 148 | 0 |
| PRG 10 | 7840 | 349 | 3 |
| PRG 11 | 7016 | 1176 | 0 |
| PRG 12 | 2200 | 5991 | 1 |
| PRG 13 | 4195 | 3997 | 0 |
| PRG 14 | 8079 | 108 | 5 |
| PRG 15 | 7764 | 425 | 3 |
| CHR 0 | 0 | 8192 | 0 |
| CHR 1 | 0 | 8192 | 0 |
| CHR 2 | 0 | 8192 | 0 |
| CHR 3 | 0 | 8192 | 0 |
| CHR 4 | 0 | 8192 | 0 |
| CHR 5 | 0 | 8192 | 0 |
| CHR 6 | 0 | 8192 | 0 |
| CHR 7 | 0 | 8192 | 0 |
| Total | 63352 | 133260 | 12 |

Internal map.validate and exported map validation passed. [Verification](pass-001-verification.json) byte-identical. [Map](../maps/pass-001.json), [source](../generated/pass-001/game.asm). No input change. 9105 unique observed instruction starts covering 18433 code bytes. Editorial work pending.

### Pass-002 disassembly handoff • incomplete

ROM classification: 100.00% (196623 / 196624 bytes classified; 1 bytes unknown).

| Storage | Code | Data incl. padding | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 0 | 0 | 8192 | 0 |
| PRG 1 | 0 | 8192 | 0 |
| PRG 2 | 7038 | 1154 | 0 |
| PRG 3 | 0 | 8192 | 0 |
| PRG 4 | 0 | 8192 | 0 |
| PRG 5 | 0 | 8192 | 0 |
| PRG 6 | 0 | 8192 | 0 |
| PRG 7 | 3148 | 5044 | 0 |
| PRG 8 | 8028 | 164 | 0 |
| PRG 9 | 8044 | 148 | 0 |
| PRG 10 | 7843 | 349 | 0 |
| PRG 11 | 7016 | 1176 | 0 |
| PRG 12 | 2200 | 5992 | 0 |
| PRG 13 | 4195 | 3997 | 0 |
| PRG 14 | 8083 | 108 | 1 |
| PRG 15 | 7767 | 425 | 0 |
| CHR 0 | 0 | 8192 | 0 |
| CHR 1 | 0 | 8192 | 0 |
| CHR 2 | 0 | 8192 | 0 |
| CHR 3 | 0 | 8192 | 0 |
| CHR 4 | 0 | 8192 | 0 |
| CHR 5 | 0 | 8192 | 0 |
| CHR 6 | 0 | 8192 | 0 |
| CHR 7 | 0 | 8192 | 0 |
| Total | 63362 | 133261 | 1 |

Rounded percentage only. The single gap remains file $1C20E, PRG 14 CPU $C1FE, effective slots [–,–,14,15]. R1-day remains blocked. $C081 calls $C1FF separately. Main dispatch loops via $C1FB to $C0F1, reset enters by JMP and the $C17F/$C1C8 synthetic frames return to $C182/$C1CB. No enclosing return frame or independently matching body as at $D904. A spare RTS and separator remain competing roles. Carry [R1-day review](redirect/r1-contracts/review.md) to full current-source commentary and redirect. Look for independent evidence distinguishing procedure-ending conventions from data separation. No replay of unchanged calendar routes warranted.

Verified [five leads](leads.json) as Static via [banked decode and annotations](pass2/accept.py), using [walk](pass1/walk.txt) and [redirect comparisons](redirect/r1-contracts/check.txt). No new edge or natural entry asserted. All connected destinations already classified. Revisit only on new conflicting use or entry evidence.

- R1-bypass $14466–68 [–,10,14,15] at $A456 matches $A48D exactly. Both mismatches set carry and equality preserves clear into $A497 RTS. This stub preserves incoming carry under an ordinary return frame.
- R1-zero $184C3 [12,–,14,15] at $84B3 is generic data. $84B0 loops and $821F calls $84B4. BRK resumes after $DAC6–DB05 at $84B5, skipping event setup and consuming one INX as STY operand, changing X modulo four for $8502. No command or descriptor evidence for a specific role.
- R1-player $1CE1D–1F [–,–,14,15] at $CE0D is the second JMP in a pair like $CEDA/$CEDD. It targets precisely $CC56's first-player branch destination $CCA5 reading the same energy field as $CDEB. Requires $0100 and the saved pointer above the return frame. Reject warning fallthrough because $CE0A jumps away and $CC3F's nested return conflicts with $CDA5's pulls.
- R1-strip $1D914 [–,–,14,15] at $D904 matches the $D9D9 RTS after matching 88-byte bodies, except immediate coordinates $D8E8 ($10 vs $14) and $D8EC ($03 vs $02) and inserted JMP to equivalent $D8A8 RTS. $D6CB and $D696 separately call $D8A9 and $D905.
- R1-nops $1EE46–48 [5,–,14,15] at $EE36 preserves both resource pointers and Y before $EE39. Five matching NOP triples including $EE64 after palette work, no EA bank fill. Both $EE31 and $EE33 bypass it. No timing claim.

[Report](pass2/report.py) confirms unchanged 1366 prior regions and evidence on all 1371 regions. 44929 Static code bytes. [Scenarios](scenarios.json) reused without reruns or edits, including bonus, Continue, final city and staff roll. Execution unchanged at 9105 observed instruction starts covering 18433 bytes (10899 controller, 7534 additional artificial). Current-source editorial review pending.

map.load, map.validate, map.save, map.export and python3 run.py checkpoint pass-002 succeeded. [Internal state](state.json), [export](../maps/current.json) and [checkpoint](../maps/pass-002.json) SHA256 ef60b01dee355f6d40fcbbce043e157bf27745c43fc43de6ecbe6042be0cadbf. [Source](../generated/pass-002/game.asm) [verified](pass-002-verification.json) byte-identical to unchanged af3a6dd82755df81d1be1def17336db953ab50001cd8f2f6654e91db7f8e65ad. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

### Round 2 redirect • r2-loops
[R1-day rejection review](redirect/r2-loops/review.md) and [comparison](redirect/r2-loops/compare.txt). No independent example of a similarly unframed loop ending. The audio singleton and strip return support distinct roles under different constraints. File $1C20E remains ambiguous.

## Round 3 · pass-003 disassembly handoff

ROM classification: 100.00% (196624 / 196624 bytes classified; 0 bytes unknown).

Under the user's one-byte exception, this includes 196,623 evidence-backed bytes and one Manual Data fallback of unknown meaning. [Preflight and annotation](pass3/fallback.py) verified the terminal [pass-002](../maps/pass-002.json) identity, the entire physical complement `[[115214,1]]` (decimal offset and length) and the ten-byte limit. Only file $1C20E, PRG 14 CPU $C1FE [–,–,14,15], changed. All 1,371 prior regions remain identical. New region 1372 has confidence 0, no label and no execution view.

[R1-day](leads.json) remains structurally unresolved. The [prior review](redirect/r2-loops/review.md) found $C1FB loops away and $C081 calls $C1FF directly. Neither a detached RTS nor a separator could be established for $60. The user authorized generic Data for this exact range despite that ambiguity. No new evidence or reachability claim. The other five verified leads and [scenarios](scenarios.json) stand unchanged. No research or replay. Observed code remains 18,433 bytes including 7,534 additional artificial observations.

| Storage | Code | Evidence-backed non-code | Manual Data | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 0 | 0 |
| PRG 0 | 0 | 8192 | 0 | 0 |
| PRG 1 | 0 | 8192 | 0 | 0 |
| PRG 2 | 7038 | 1154 | 0 | 0 |
| PRG 3 | 0 | 8192 | 0 | 0 |
| PRG 4 | 0 | 8192 | 0 | 0 |
| PRG 5 | 0 | 8192 | 0 | 0 |
| PRG 6 | 0 | 8192 | 0 | 0 |
| PRG 7 | 3148 | 5044 | 0 | 0 |
| PRG 8 | 8028 | 164 | 0 | 0 |
| PRG 9 | 8044 | 148 | 0 | 0 |
| PRG 10 | 7843 | 349 | 0 | 0 |
| PRG 11 | 7016 | 1176 | 0 | 0 |
| PRG 12 | 2200 | 5992 | 0 | 0 |
| PRG 13 | 4195 | 3997 | 0 | 0 |
| PRG 14 | 8083 | 108 | 1 | 0 |
| PRG 15 | 7767 | 425 | 0 | 0 |
| CHR 0 | 0 | 8192 | 0 | 0 |
| CHR 1 | 0 | 8192 | 0 | 0 |
| CHR 2 | 0 | 8192 | 0 | 0 |
| CHR 3 | 0 | 8192 | 0 | 0 |
| CHR 4 | 0 | 8192 | 0 | 0 |
| CHR 5 | 0 | 8192 | 0 | 0 |
| CHR 6 | 0 | 8192 | 0 | 0 |
| CHR 7 | 0 | 8192 | 0 | 0 |
| Total | 63362 | 133261 | 1 | 0 |

map.load, map.annotate, map.validate, map.save and map.export succeeded. [State](state.json), [export](../maps/current.json) and [pass-003](../maps/pass-003.json) share SHA256 5e9b73a2d9e2d07f2fb55b1237ddbdba7efd23050e545c2c11eb217b5158df4e. `python3 run.py checkpoint pass-003` [verified](pass-003-verification.json) the new [source](../generated/pass-003/game.asm) byte-identical to unchanged input af3a6dd82755df81d1be1def17336db953ab50001cd8f2f6654e91db7f8e65ad. Carry the exception through current-source review. [Toolkit report](toolkit-issues.md) — no toolkit issues found.
