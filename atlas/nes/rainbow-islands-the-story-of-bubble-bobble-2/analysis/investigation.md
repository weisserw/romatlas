# Investigation ledger

Final checkpoint pass-002 retains three unresolved bytes. See the [rejection review](redirect/r2-layout/review.md).

## Round 1 disassembly, pass-001, incomplete

ROM classification: 99.99% (131077 / 131088 bytes classified; 11 bytes unknown).

Header 16 bytes of data. Whole ROM 32,211 code and 98,866 data. All 1,437 regions have evidence. The 4,539 distinct instruction starts cover 9,260 code bytes in the sampled runs, including 5,651 from unmodified inputs and 3,609 additional bytes from edited scenarios. Other code is Static. Source commentary and editorial review remain pending.

8K bank | Code | Data | Classified | Unknown | Observed code
---|---:|---:|---:|---:|---:
0 | 815 | 7377 | 8192 | 0 | 588
1 | 149 | 8043 | 8192 | 0 | 48
2 | 83 | 8109 | 8192 | 0 | 45
3 | 0 | 8192 | 8192 | 0 | 0
4 | 58 | 8134 | 8192 | 0 | 27
5 | 231 | 7961 | 8192 | 0 | 107
6 | 52 | 8140 | 8192 | 0 | 52
7 | 0 | 8192 | 8192 | 0 | 0
8 | 100 | 8092 | 8192 | 0 | 49
9 | 234 | 7958 | 8192 | 0 | 0
10 | 6198 | 1993 | 8191 | 1 | 654
11 | 1327 | 6865 | 8192 | 0 | 271
12 | 6735 | 1457 | 8192 | 0 | 1302
13 | 4258 | 3934 | 8192 | 0 | 443
14 | 7010 | 1172 | 8182 | 10 | 2760
15 | 4961 | 3231 | 8192 | 0 | 2914

[Baseline](baseline-verification.json) and [checkpoint](pass-001-verification.json) byte-identical, internal map.validate OK. Saved [state](state.json), exported [current](../maps/current.json), verified [pass-001 map](../maps/pass-001.json) SHA-256 6e4f210277700c6dd0daecaa404a0fd607af7c89c742cade511f63e2993cc4df. [Generated source](../generated/pass-001/game.asm) reassembled to f74dc7470d4090b40707dc40d353a89f5162c0001e4342694ad5d194bd836fce. No incoming leads or previous classifications. [Toolkit findings](toolkit-issues.md) — no toolkit issues found.

[Scenarios](scenarios.json) record trace windows, gains, captures and snapshot branches including title world select, play and attack, World 5, World 8 boss, ghost, dialogue alternatives, rescue, sinking island, beach, credits and return. See [gameplay](gameplay.md). First World 8 shortcut left stale art at the top row. Follow with transition 05 to configure the boss. Reuse arena.sav or story.sav. Further broad repetition has little prospect for the four unresolved spans.

Residual physical offsets including header are $1476F ($875F under [10,11,14,15]), $1C011–$1C018 ($C001–$C008), $1C0EC ($C0DC) and $1C656 ($C646), last three fixed [*,*,14,15]. Investigate caller or embedded table structure before interpreting these. Do not infer a return from opcode alone. See [investigation](investigation.md).

### Reproduction and static evidence

Use [r1/graph.py](r1/graph.py), [roots](r1/roots.py), [classification decisions](r1/classify.py), [report](r1/report.py) and .obs windows listed in scenarios. Run graph or report against pass-001. The annotation script guards against writing over a populated map. Its offsets include the header. Helper bank numbers b count 16 KiB UxROM units, mapping [2b,2b+1,14,15] in lower slots. The fixed view leaves the lower pair unspecified. For exact sampled lower pairs see .obs. Commands ran through run.py serve with a fresh empty internal map loaded. [Reset](r1/de59.json), [NMI](r1/e74c.json) and [IRQ](r1/e796.json) are static discover_context samples from vector words at physical $2000A with initial [0,1,14,15], 500 instructions each, use_observed false. All candidates confirmed in the final graph.

Graph roots combine those vector entries, accepted physical fetches and individually reviewed contracts. Opcode lengths come from analysis.decode. Follow branch, jump and call edges, stop at returns and indirect jumps. No collisions between instruction bodies, tables or inline words. Only absolute cartridge stores in this graph are fixed $E423, $F1A1 and $F215. Never infer a lower call from a fixed PC alone. $E20F/$E22D use sound bank 0. $EAD3 chooses graphics bank 1 or 2 by arena flag, $E86F selects level bank 3 or 5 via $EAB0, $EACD/$EAFC use 4. $D7BC accesses the selected boss bank 5 after arena setup, $D7E5 and $E3EA select actors in 6. $EF01 dispatches the final scenes via 6 then 2 or 5. Compact JMP entries agree with those call contracts. Inline operands follow JSR $E10F/$E181/$E190 via $E09F or channel setup at bank 0 $81DA/$81E1/$81E8/$81EF via $E389. Both read and advance a caller's stacked return by two. Exclude those words from ordinary flow.

The paired PHA/RTS tables in roots.py encode entry minus one. $E80A builds six task stacks at $20 stride using $E855. $E83E saves registers and reroutes to the scheduler, which restores those frames. Bank 0 $8006 bounds 41 sound slots, including a no-op slot $8BC3 bracketed by the preceding handler's own return and a referenced stream. Graphics banks 1/2/4 use eight world selectors and equal six-byte upload handlers, bank 5 compares against eight and dispatches to separate boss systems. Other slices use selector guards, aligned repeating bodies, convergent update/exit paths and sharp breaks at the following routine. In bank 6 $8B61 only nine coherent words are claimed. The next pair is the INC instruction of a handler, even though $8B4B alone would allow one more selector. $8F4A supports eleven words up to the first following handler despite the wider mask. No natural production of each index is asserted.

Additional static routines have local behavioral contracts. Bank 0 $84E3 mirrors sound setup and has its own inline streams. Bank 5 $8842 repeats the exact $881D loop edge with the same timed decrement and return contract. $99F1/$99F8 set and clear the second bit through the shared store. $9B7B/$9EE4 are duplicate queue wrappers with separate palette sources. Bank 6 $8BDA, $8C21 and $90F8 converge on existing status or actor handlers. $ADA5 repeats the preceding dialogue pointer setup and $BAB5 queues a palette. Resident $C009 loads player base $22 and clears three fields also operated on by the following player task. $C663 implements the paired-sprite variant using the $C6F7 table. $D3AF parallels $E443 palette stepping. $DF9E/$DFBA repeat controller reads with the same latch and compare contract. $E025/$E02B update background enable through $E00C. $E257 disables APU channels. $E30B clears a bounded zero-page interval.

Before generic data assignment, checked references, inline pointers, code signatures and both boundaries of gaps ([probe](r1/probe.py), [gaps](r1/gaps.py)). Bank 0 channel streams have recurrent headers and packed values with direct source pointers. Pattern sources show eight-row bitplanes and $E10F uploads with variable, sometimes overlapping transfer lengths. World records copy sixteen bytes to $3D..$4C before $E8AF indexes the selected stream. $F439 distinguishes glyphs from $3D–$3F control codes. Remaining mixed display and actor records have indexed or PPU source references, repeated fields or masks and clear boundaries. Static gross role only where fine record boundaries remain uncertain. Adjacent FF runs are data without a claim of unused status.

### Handoff to commentary and redirect

Three single-byte $60 candidates have no demonstrated entry. $875F is between the $87B5 tail jump and a mirror motion check, $C0DC between a $C38B jump and indexed player logic, $C646 between a return and $C647. A routine stub and a separator are both plausible. No matching direct edge, coherent RTS dispatch or trace. An incidental $C0DC word at bank 4 $8ACE lies in pattern data. Check for computed short branches or a repeated tail convention rather than forcing the PC. The first fixed task calls $C000, a fetched RTS. Next bytes $C001..$C008 are 60 00 01 60 60 02 01 68. Two four-byte records starting at $C000 would share the known return byte. Their repeated motif merits testing as a narrower data claim. The final PLA might be a stack adapter to the independent $C009 reset or an adjacent datum. No conventional call to PLA works without a stack precondition. Look for indexed or split references, related records and routine preconditions before deciding these cases. This is an easy-gain handoff, not terminal rejection.

## Round 2 disassembly, pass-002, incomplete

ROM classification: 100.00% (131085 / 131088 bytes classified; 3 bytes unknown).

Rounding conceals three gaps. The [internal map](state.json) has 32,211 code bytes and 98,874 data bytes including the 16-byte header. All 1,438 regions have evidence. Checked unique byte membership and exact equality of all prior regions against [pass-001](../maps/pass-001.json). Sampled execution unchanged at 4,539 instruction starts covering 9,260 bytes, including 5,651 from unmodified routes and 3,609 additional from edited scenarios.

8K bank | Code | Data | Classified | Unknown | Observed code
---|---:|---:|---:|---:|---:
0 | 815 | 7377 | 8192 | 0 | 588
1 | 149 | 8043 | 8192 | 0 | 48
2 | 83 | 8109 | 8192 | 0 | 45
3 | 0 | 8192 | 8192 | 0 | 0
4 | 58 | 8134 | 8192 | 0 | 27
5 | 231 | 7961 | 8192 | 0 | 107
6 | 52 | 8140 | 8192 | 0 | 52
7 | 0 | 8192 | 8192 | 0 | 0
8 | 100 | 8092 | 8192 | 0 | 49
9 | 234 | 7958 | 8192 | 0 | 0
10 | 6198 | 1993 | 8191 | 1 | 654
11 | 1327 | 6865 | 8192 | 0 | 271
12 | 6735 | 1457 | 8192 | 0 | 1302
13 | 4258 | 3934 | 8192 | 0 | 443
14 | 7010 | 1180 | 8190 | 2 | 2760
15 | 4961 | 3231 | 8192 | 0 | 2914

[R1-PAIR](leads.json) verified. [Independent review](r2/accept.py) added only region 1438, PlayerSpritePair, Static Data at physical $1C011–$1C018, CPU $C001–$C008 [*,*,14,15]. Reproduced the [redirect check](redirect/r1-pairs/check.py) exactly against [saved results](redirect/r1-pairs/results.txt). Verified both indexed copy loops from the ROM. $D17D uses X=8..1 from $D188+X to $03FF+X. $DAE6 uses Y=0..31 from $DBF6+Y to $0400+Y. The first two records of each therefore occupy the same sprite slots. The proposed pair has the same pose tiles as $C6F7, matching flags, equal row and X step 8. The second X accounts for $68 without an unexplained PLA before the self-initializing $C009. The [start trace](r1/start.obs) fetched the preceding RTS twice. [Arena](r1/arena.obs) and [late initialization](r1/lateinit.obs) each show two $D17D and sixteen $D17F fetches under [12,13,14,15] in edited runs. No known reader or reachability claim for the new pair. Reopen only for contrary entry evidence or new usage information.

Reused [gameplay](gameplay.md) and [scenarios](scenarios.json) including later worlds, corrected boss transition, ghost, both choices, rescue, credits and restart. No new gameplay or edits. The [three separate $60 cases](redirect/r1-pairs/review.md) have no supported alternate entry or repeated non-code pattern. At $1476F ($875F [10,11,14,15]) the opposite motion branches share the helper exit. At $1C0EC ($C0DC [*,*,14,15]) landing already returns or transfers onward. At $1C656 ($C646 [*,*,14,15]) the loss return immediately precedes a second possible return and tile changes enter at $C647. The accepted sprite pair demonstrates a data $60 beside RTS while sound slot 6 demonstrates a code $60 beside RTS. Neither adjacency suffices. Replaying movement or forcing an RTS does not distinguish a stub from a separator. No ready leads left. Carry the new pair into commentary and review remaining gaps in redirect if independent evidence for a return or alignment convention emerges.

map.validate passed, saved state and [current map](../maps/current.json) identical to [pass-002](../maps/pass-002.json), SHA-256 bd07e1feedbf961485f04068b7f7fb7f7d20095c9d71c3d10678656ac18238b6. [Generated assembly](../generated/pass-002/game.asm) passed [byte-identical verification](pass-002-verification.json) against f74dc7470d4090b40707dc40d353a89f5162c0001e4342694ad5d194bd836fce. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Commentary remains at pass-001 for the next phase.

## Round 2 redirect, pass-002

[Layout comparison and rejection review](redirect/r2-layout/review.md) combined the exact complement, isolated data sizes, first and second boss exit patterns, surviving call/return pairs and stack consumers. Only $1476F, $1C0EC and $1C656 remain, each $60. All three could be retained return code or separators. No independent slot, reader or repeated non-code structure distinguishes them. No new lead or gameplay trial.

## Round 3 disassembly handoff, pass-003

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Complete under the user-authorized batch exception. The [saved state](state.json) and [current map](../maps/current.json) initially matched [pass-002](../maps/pass-002.json) exactly. Physical byte accounting in each found only `[[83823,1],[114924,1],[116310,1]]` (decimal offset and length including header). The user waived structural proof for those three bytes only. Each received an unlabeled generic Data region via map.annotate with Manual provenance and zero confidence in its role. Meaning unknown. The [prior review](redirect/r2-layout/review.md) could not distinguish spare RTS instructions from separators.

Region | Physical inclusive | CPU and effective banks | Prior ambiguity
---|---|---|---
1439 | $1476F–$1476F | $875F [10,11,14,15] | Opposing movement paths already share a helper exit.
1440 | $1C0EC–$1C0EC | $C0DC [*,*,14,15] | Landing already transfers control or returns.
1441 | $1C656–$1C656 | $C646 [*,*,14,15] | Loss path already returns and tile changes enter at $C647.

All 1,438 prior regions remain identical, covering 131,085 structurally supported bytes (32,211 code and 98,874 data). Three Manual fallback bytes bring data to 98,877 including header, images and text. All 1,441 regions have evidence or an explicit exception rationale. Each physical byte belongs to exactly one region. The fallback column is included in data.

8 KiB bank | Code | Data | Manual fallback | Classified | Unknown
---|---:|---:|---:|---:|---:
Header | 0 | 16 | 0 | 16 | 0
0 | 815 | 7377 | 0 | 8192 | 0
1 | 149 | 8043 | 0 | 8192 | 0
2 | 83 | 8109 | 0 | 8192 | 0
3 | 0 | 8192 | 0 | 8192 | 0
4 | 58 | 8134 | 0 | 8192 | 0
5 | 231 | 7961 | 0 | 8192 | 0
6 | 52 | 8140 | 0 | 8192 | 0
7 | 0 | 8192 | 0 | 8192 | 0
8 | 100 | 8092 | 0 | 8192 | 0
9 | 234 | 7958 | 0 | 8192 | 0
10 | 6198 | 1994 | 1 | 8192 | 0
11 | 1327 | 6865 | 0 | 8192 | 0
12 | 6735 | 1457 | 0 | 8192 | 0
13 | 4258 | 3934 | 0 | 8192 | 0
14 | 7010 | 1182 | 2 | 8192 | 0
15 | 4961 | 3231 | 0 | 8192 | 0

No new research, gameplay or lead attempts. [R1-PAIR](leads.json) remains verified, with no ready IDs. [Sampled execution](scenarios.json) remains 4,539 starts and 9,260 bytes including 3,609 additional assisted bytes. No execution or reachability inferred from the exception.

Internal and portable map validation passed. State, export and [pass-003](../maps/pass-003.json) match exactly. [Fresh rebuild](pass-003-verification.json) returned ok=true and byte_identical=true for unchanged ROM SHA-256 `f74dc7470d4090b40707dc40d353a89f5162c0001e4342694ad5d194bd836fce`. [Toolkit report](toolkit-issues.md) — no toolkit issues found. No blockers. Next phase is commentary for pass-003, retaining the uncertainty at each fallback.
