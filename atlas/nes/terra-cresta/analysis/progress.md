# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly active

Input is the initialized workspace without checkpoints or prior leads. Baseline pending.

## Round 1 · pass-001 disassembly

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Structural pass complete, editorial work and independent review pending. No unknown intervals. [Internal state](state.json) contains 236 non-overlapping Static annotations with evidence, 85 labels. 120 code regions span 25,563 bytes, remaining 105,525 bytes are data including text, graphics and header. All 11,814 instruction starts checked against toolkit decode, with execution views on every code region. [Verified baseline](baseline-verification.json) was raw only. map.validate, save, export and [pass-001 verification](pass-001-verification.json) succeeded, [map](../maps/pass-001.json) SHA256 9bb2ac1d6492d0625ee2ce19ff00bf010f4c1d3dedb903c2c2f3fd4e3d60b16c. [Assembly](../generated/pass-001/game.asm) rebuilt byte-identically to 561c95700d57d0ca5d5e4fb6b12946d1cec08196d41144dd15c7b4b652442997.

|Physical 8 KiB bank|Code|Data|Unknown|Sampled opcode starts|
|---|---:|---:|---:|---:|
|Header|0|16|0|0|
|0–8 each|0|8192|0|0|
|9|661|7531|0|309|
|10–11 each|0|8192|0|0|
|12|5279|2913|0|878|
|13|6229|1963|0|149|
|14|6175|2017|0|1464|
|15|7219|973|0|601|

Execution sampled 3,401 unique ROM instruction starts (7,024 bytes of decoded instructions), including 2,054 unassisted starts (4,158 bytes). Detail intentionally discarded, zero aggregate drops. Startup timeout recovered by continuing without trace. No preexisting leads. [Investigation](investigation.md) and [source research](gameplay.md) explain rationale. [Scenarios](scenarios.json) link exact branches, patches and observed gains. Natural flight and formation editor, assisted later field, both bosses, split, wrap, game over and restart. No natural ending claim. [Toolkit issues](toolkit-issues.md) records NES-01, one suspected API issue with working array input. No blockers.

Next phase should review the whole current listing, including page 6 action dispatchers, fixed movement parallels and generic table groups. Preserve fixed-only context [null,null,14,15] and switchable pages [2p,2p+1,14,15]. Original analysis scripts document this pass only and should not overwrite later commentary.

## Round 1 · commentary active

Input pass-001. No incoming leads. Current-source review pending.

## Round 1 · commentary accepted, redirect active

Pass-001 unchanged. [Handoff](../commentary/progress.md) and [verification](../commentary/verification.json) cover 236 regions and 701 reviewed units. No incoming or proposed leads. Coordinator followed AimProjectile through quadrant and slope selection, LocalCurveSteps through signed components and terminal cursor behavior, and QueueActorTiles through filtering, nametable seams and attribute quadrant masks. UpdateAudio explains percussion flags, duration and repeat handling. Source hashes match verification. No address-based suffixes identified. [Uncertainties](../commentary/uncertainties.md) pass to independent redirect review. Editorial audit pending.

## Round 1 · redirect r1-review

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

[Handoff](redirect/r1-review/handoff.md) on pass-001. [R1-audio](leads.json) ready for independent disassembly review of the page-zero music endpoint and packed format. No map changes. All 4,009 sampled starts fit, including 608 new assisted starts. Additional [scenarios](scenarios.json) cover full-set, turn handoff and boss exit. [Toolkit report](toolkit-issues.md) unchanged, one suspected issue NES-01 with workaround, no blocker.

## Round 2 · disassembly active

Input pass-001 and R1-audio from [round 1 redirect](redirect/r1-review/handoff.md). Check packed music boundaries independently. Preserve prior evidence and commentary.

## Round 2 · pass-002 disassembly

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

[R1-audio](leads.json) verified. [Independent test](r2/results.txt) confirms the final FF at physical 3370 is the alternate music stop byte. The gap begins at 3371. [Investigation](investigation.md) explains evidence and competing header widths. Two song directories, spacers and event groups are now explicit. Alternate playback and command meanings remain unproven. No outstanding classification leads.

[State](state.json) has 240 Static annotations with evidence, 88 labels, 25,563 code and 105,525 non-code bytes. Physical 8 KiB banks code/data/unknown are 0–8 and 10–11 each 0/8192/0, 9 661/7531/0, 12 5279/2913/0, 13 6229/1963/0, 14 6175/2017/0, 15 7219/973/0. Header 0/16/0. Reused [scenarios](scenarios.json) and [redirect coverage](redirect/r1-review/handoff.md), 4,009 of 11,814 starts sampled including assisted visits, 2,054 unassisted. No new RAM edits. [Toolkit report](toolkit-issues.md) still has one suspected issue NES-01, workaround available, no blocker.

map.validate, save, export and [checkpoint](pass-002-verification.json) succeeded. [Map](../maps/pass-002.json) SHA256 72847376e39a715c5772b105dca9c33f806ae77f3eec120fc3c0fbb5f3c2095b. [Assembly](../generated/pass-002/game.asm) rebuilt byte-identically to 561c95700d57d0ca5d5e4fb6b12946d1cec08196d41144dd15c7b4b652442997. Prior commentary untouched. Next review should refresh audio comments including the shared envelope read, preserve prior work elsewhere and verify current-source readability. Final editorial review pending.

## Round 2 · commentary active

Input pass-002. Carry reviewed material from round 1, update R1-audio and related notes.

## Round 2 · commentary accepted, redirect active

[Pass-002 commentary](../commentary/progress.md) reviewed 240 regions and 742 units. Source hashes match [verification](../commentary/verification.json). Coordinator checked the seven relative song offsets, packed flags, envelope and event reader in the current reading copy, carrying forward the unaffected complex algorithm checks. R1-audio reflected, no new proposals. Independent review pending.

## Round 2 · redirect r2-review

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

[Review](redirect/r2-review/handoff.md) confirmed pass-002 R1-audio and unchanged surrounding regions. No changes to accepted bytes, map, source or gameplay coverage. [Lead list](leads.json) has no ready entries. [Toolkit report](toolkit-issues.md) unchanged, one suspected issue NES-01 with workaround, no blockers. Ready for coordinator editorial and verification gates.

## Round 2 · terminal whole-ROM handoff

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Pass-002 is final. Physical-order checks confirm 25,563 code and 105,525 non-code bytes. The [portable map](../maps/current.json), [internal state](state.json), both frozen commentary inputs and [checkpoint](../maps/pass-002.json) match the pass-002 verification hash. Stock validation, [checkpoint rebuild](pass-002-verification.json) and [final audit](../commentary/audit.json) passed. [Editorial review](../commentary/editorial-audit.md) covers current [reading copy](../commentary/reading-after.asm) and [buildable source](../commentary/source/game.asm). All 240 regions and 742 units reviewed. The final conditional envelope comment changes no bytes. [R1-audio](leads.json) verified, [second redirect](redirect/r2-review/handoff.md) found no open structural leads.

The assisted bird and swap visits supersede the early Phoenix and two-player deferral in [scenarios](scenarios.json). Execution sampled 4,009 of 11,814 starts, including 2,054 unassisted. No natural ending or alternate music playback established. See [remaining uncertainties](../commentary/uncertainties.md). [NES-01](toolkit-issues.md) remains a suspected controller issue with a working buttons-array workaround. No blockers.

[Archive options](../archive-options.json) preserve both investigation plans and handoffs plus prior review findings. Only superseded instruction copies are explicitly omitted. No archive, cleanup or publication performed.
