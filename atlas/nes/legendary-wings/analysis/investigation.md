# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly • pass-001 • incomplete

ROM classification: 87.77% (115055 / 131088 bytes classified; 16033 bytes unknown).

Code 16531, other classified 98524. Header 16/0. PRG physical 8 KiB banks classified/unknown in order, decimal counts.

0=8192/0 1=8192/0 2=8192/0 3=8192/0 4=8192/0 5=8192/0 6=7898/294 7=7396/796 8=8192/0 9=8192/0 10=7610/582 11=8192/0 12=3284/4908 13=3637/4555 14=6668/1524 15=4818/3374

[Exact unknown gaps](gaps1.json) use half-open decimal file offsets. [Scenarios](scenarios.json) and [research](gameplay.md) document routes. No incoming leads. Verified raw baseline once, then map.validate OK, state saved and current exported. [Checkpoint verification](pass-001-verification.json) byte-identical SHA256 73c05c708e699875178a8944cb3446087939e9b12e17cd867d4150fe8680a857, map SHA256 750edb6b36786fc827adf2600414967056ab8326c324fc70c048b1040dd787eb. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

High confidence accepted opcode contexts in named JSON aggregates, zero aggregate drops. Detail capacity zero by design. Initial 200-frame traced trial timed out at 30s, discarded and restarted. Natural title/start and movement traced selectively, then alternate input and artificial visits (stage 5, dragon, Danger/Lucky horizontal, high score and victory). Cumulative distinct opcode starts used by class1.py rose from 1011 normal to 1103 with Select, 1548 with stage 5, 1694 with Danger, 2192 with dragon, 3074 in horizontal play and 3245 including ending. No new starts in matching Lucky slices. No inference of natural reachability from edits. Use r1.py, natural.py, branches.py, extend.py, finish.py, ending.py, roll.py in order for exact timing. E(n) means neutral 3+n, right B 4, up A B 90. All durations frames, hex patch pairs, buttons fully reasserted each step, 100M tick/30s per step. Saved branches in evidence1/ can substitute for scratch paths. First and title effective slots [12,13,14,15], later switches in context JSON and evidence1 logs.

Static review in class1.py and map1.py. Vector discovery (3000 budget, static only, 51 candidates) plus physical decoder traversal from validated fetches, explicit bank calls, five stage loaders, player-state words and 24 identical JSR/JMP trampolines. Fixed slots 14/15 only assumed for fixed static paths. Switchable roots use UxROM pairs, C34C updates latch, C379 saves/restores it, C26x selects pair 10/11 for audio, C81E region calls pair 12/13 and sprite wrappers pair 6/7. Return-consuming C40E, bank 3 $84B8 and bank 5 $9556 are barriers after overlap/illegal-opcode checks. $8EEE BNE loops within HUD coordinate update before data at $8EF0. No remaining decode overlaps in accepted set. Structural inference only outside fetches. Generic data checked against code and neighboring consumer references, repeated layouts, opcode motifs and uniform tails. Strongest evidence includes PPUDATA page copy and tile regularity, stage grid and audio repetitions, palette stride, paired periodic arrays and ending script. Subformats and individual use remain partial.

Redirect next inspect untraced bank 6 player and enemy dispatch tables, bank 3 horizontal control gaps and fixed bank mixed records. Validate index domains and stack contracts around inline tables before expanding. In particular $915D onward player transitions and $9556 sound dispatch require discriminating table words from routine starts. Avoid retrying direct $10 writes alone for ending, since $C800 bypasses $C80F. Continue with commentary on generated/pass-001.

## Redirect r1-dispatch on pass-001

[Methods, outcomes and residual reasoning](redirect/r1-dispatch/notes.md). [76 gaps](redirect/r1-dispatch/ledger.json) split into 16031 proposed bytes and two isolated unresolved bytes. [Four new leads](leads.json) include spawn correction. No map changes. No gameplay replay or failed retry.

## Round 2 disassembly • pass-002 • incomplete

ROM classification: 100.00% (131087 / 131088 bytes classified; 1 bytes unknown).

26057 code, 105030 other classified including 16 header bytes. All 785 regions have evidence. Physical PRG banks in code/data/unknown order

0=0/8192/0 1=0/8192/0 2=0/8192/0 3=0/8192/0 4=0/8192/0 5=0/8192/0 6=1567/6625/0 7=2921/5271/0 8=0/8192/0 9=0/8192/0 10=2387/5805/0 11=0/8192/0 12=4478/3713/1 13=5129/3063/0 14=4888/3304/0 15=4687/3505/0

[Independent check](check2.py) and [results](check2.log) from pass-001. All four [leads](leads.json) verified Static. spawn-01 corrects ten bytes at file $19115 to Y,X pairs. Doubled stage index, nonzero X branch and two init entries at $910F exclude fallthrough. dispatch-01 adds 640 bytes, 30 LE tables. Verified both PLAs and doubled selectors through indirect jumps, including Y preservation at $84B8 and X at $9556. Three separate indexed dispatches at $85AD, $DC9E, $EC5C. All 320 words resolve to instruction starts. flow-01 adds 9536 code bytes, 4306 starts. Checked direct targets, table barriers and 13 remaining roots against [contracts](redirect/r1-dispatch/notes.md), including $AC03/6 via fixed horizontal callers, matched Select and clipping helpers and color loops. Only conditional fallthrough exceptions at $8EEE (HUD loop) and $9103. records-01 adds 5855 data bytes. Operand sites checked against decode, paired and repeated fields bounded by code, biased $85C6 replacement lookup and WINGS trailer exceptions. Detailed subformats and selector reachability remain partial. Revisit if contradicting evidence appears.

Additional Static data at file $1DC12, fixed $DC02. Prior six valid triples stand. Scene type 2 separately takes LeaveSideScene and skips darkening but still calls $FF2A to $D9B3. $D99A returns 6, $D9CD reads $DBF0+18 and following two bytes. [Exit trial](exit2.log) confirms $06FD–FF changes to 60 29 1F with [accepted copy loop](side65exit.json), versus 16 11 38 for scene 1 in [control](side2.log). The first byte has a demonstrated data use and no code edge, unlike the next two with independent DimSlow entry at $DC03. This may be an overread. No intended seventh palette or natural use asserted.

[Scenarios](scenarios.json) retain prior coverage including stage 5, dragon and victory. Correction to pass-001 — saved dangerb and luckyb both have route 5 and type 0 at $47/48. New artificial [side2.py](side2.py) uses $CB1A display and bank setup from first.snap with SP FD, stops inside scene before any caller return. [exit2.py](exit2.py) shifts tracing to catch the earlier copy on type 2. Initial slots [12,13,14,15], scene [6,7,14,15], trace contexts capture switches. Reassert buttons per step, one operation 100k ticks then 100M ticks per step, 30s each. Distinct captures [type 2](side65.ppm) and [type 1](side129.ppm). 1050 distinct accepted physical starts across three slices with zero aggregate drops, no new flow-01 starts. Existing 6452 Observed map bytes unchanged. No evidence more stage play discriminates remaining choice-loop byte.

Sole gap file $182CF, pair [12,13,14,15], CPU $82BF. WaitFrame then JMP $8280 followed by 60 resembles $8982 but Start targets $82C0. All four other JMP then RTS sites and four data-adjacent RTS examples have incoming edges. No matching direct or minus-one word in inspected program banks. Vestigial return versus literal unresolved. Review possible independent return conventions in commentary and redirect. Forcing PC there would not distinguish.

[Map edits](map2.py) restored pass-001, split region 298, validated and saved. State, current and [checkpoint](pass-002-verification.json) map SHA256 93a0d25296264326889eaa487acdf2f5274d5b2dcfce73949f189a404dfbf96a, byte-identical rebuild 73c05c708e699875178a8944cb3446087939e9b12e17cd867d4150fe8680a857. Next full commentary on generated/pass-002. [Toolkit](toolkit-issues.md) — no toolkit issues found.

## Round 3 disassembly • pass-003 • complete under the user exception

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Loaded and validated pass-002. The sole physical gap matched [[99023,1]] before editing. User authorized generic Data without structural proof for that byte only. Manual region 787 at file $182CF, PRG 12, CPU $82BF [12,13,14,15] retains unknown meaning. [Previous review](redirect/r2-choice/review.md) found no decisive entry or consumer to distinguish vestigial RTS from literal. No reachability claim. All 785 prior regions unchanged. Four [leads](leads.json) remain verified, none pending. Reused prior scenarios without replay or new research.

26057 code, 105031 other classified including 16 header bytes. Physical PRG banks in code/data/unknown order

0=0/8192/0 1=0/8192/0 2=0/8192/0 3=0/8192/0 4=0/8192/0 5=0/8192/0 6=1567/6625/0 7=2921/5271/0 8=0/8192/0 9=0/8192/0 10=2387/5805/0 11=0/8192/0 12=4478/3714/0 13=5129/3063/0 14=4888/3304/0 15=4687/3505/0

Validated, saved and exported. [Checkpoint](pass-003-verification.json) rebuilt byte-identically against input SHA256 73c05c708e699875178a8944cb3446087939e9b12e17cd867d4150fe8680a857. State, current and checkpoint map SHA256 f44f2af7d4fb6024c2147d361f2060cb55e3b93ba96232cc628ab556801defc4. Next commentary on generated/pass-003 should retain the exception and uncertainty. [Toolkit](toolkit-issues.md) — no toolkit issues found.
