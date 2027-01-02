# R2 • terminal review for coordinator

[Plan](plan.md), [state check](check.py), [ledger output](check.txt), [pass-002](../../../maps/pass-002.json), [C2](../../../commentary/reading-after.asm), [verification](../../../commentary/verification.json). State and checkpoint SHA-256 944e04b1e2f12dfd5ef4e2784a3ddcb460e89ebfb520dfb936e0ad60fb835e9c. D2 accepted both R1 proposals (7 Static bytes). R2 proposes and accepts zero. 262155 of 262160 classified, 5 unknown. Verified C2 covers current classified source, final audit pending.

Physical hex intervals exclude end. MMC1 effective 8 KiB slots F=[0,1,null,null] fixed, R=[0,1,2,3] ring and M=[0,1,10,11] combat. The ring veneer supplies R on the fixed dispatch path.

| Physical | CPU | Neighbors by ID | Blocked lead | C2 line |
|---|---|---|---|---|
|2D1C..2D1D|F AD0C|163 RTS / 164 DispatchSecond|R1-Q4|8247|
|519F..51A0|R D18F|383 RTS / 384 SecondWalkBounds|R1-Q3a|12952|
|549D..549E|R D48D|397 RTS / 398 TrackCamera|R1-Q3a|13479|
|1617C..1617D|M E16C|769 RTS / 770 ChooseSecondMove|R1-Q3b|26279|
|16207..16208|M E1F7|770 RTS / 771 CombatResources|R1-Q3b|26371|

## Changed evidence and rejection review

All 950 earlier regions identical. Compared [C1](../../round-1/commentary/reading-after.asm) with C2, including aliases, added labels, uncertainties and all five raw gaps. Reuse [R1 review](../r1/handoff.md#rejection-review), [operand and template results](../r1/scan.txt) and [method](../r1/scan.py) for unchanged bytes. C2 5965–5979 adds only LDX ScrollX and BPL to a known dive arm. Its two exact exits and A-preserving, direction-sensitive operand explain a function even with entry unresolved. C2 13774–13819 rebases an indexed read, still confined to D64B..D649. No other new selector, effective bank change, transfer or consumer. Prior direct/indexed results exclude comparable displaced reads in the relevant mappings, without excluding arbitrary computed references. No classified backlog or further candidate from [uncertainties](../../../commentary/uncertainties.md).

* Q3a. Test each $60 as a distinct return. C2 9791–9803, 12915–12962 and 13464–13490 show pose setters returning to the first RTS, where the timer exits also join. This rules out a required second unwind. The two 382-instruction bodies match through that exit. Each extra byte makes the next entry even, consistent with spacing. A redundant RTS copied along with the routine explains the same pattern. Neither next entry has an independent alignment requirement.
* Q3b. C2 1415–1422, 25153–25189, 26266–26287 and 26357–26377 show balanced nested reads returning via E16B/E1F6 to stores of the two selected actions. Neither continuation enters the following $60. The first precedes an odd start so even alignment cannot explain both. For the second alone, the masked high nibble gives 0..15 at E1F8, excluding E1F7 from this scale. The established word grids lead elsewhere. These exclude particular uses, leaving both extra return and separation possible.
* Together four matched endings support a repeated convention. Both a protective return and spacing that repeats the last byte predict these exact values. The separate table targets for EE61 and C3E6 in R1 show genuine adjacent returns are plausible. Those targets do not extend here. In contrast, C2's eight VectorPrefix labels mark the same fixed slot after JMP and before hardware vectors (see check.txt). Seven $FF bytes would require operands inside the vectors, and the one $00 occupies that same reserved position. No comparable fixed layout or multi-byte noncode run distinguishes any of the four gaps.
* Q4. C2 1437–1445, 3817–3836, 8236–8274 and 14609–14621. The first dispatcher has no prefix. The second veneer targets AD0D after the preceding script's RTS at AD0B. The two apparent raw word hits in R1 straddle instructions. An AD0C NOP preserves all inputs, offering no discriminating computation like the dive test. The bank switches and indexed action dispatch operate identically with spacing before AD0D. Other NOPs have actual incoming edges, including the rush join at C2 25161–25181. No transfer or independent placement constraint separates the hypotheses.

No forced execution can distinguish intent here. Reopen individually on a supported new transfer, access or layout constraint. [Progression](../../scenarios.json) includes the active squat after two early attempts, both modes, later opponents, results and [assisted staff roll through terminal wait](../r1/handoff.md#progression). No outstanding later milestone with a useful shortcut identified. No replay, natural ending claim or reachability inference. [NES-01](../../toolkit-issues.md) remains one confirmed input bug with a buttons-array workaround, no blockers or new findings.

[Leads](../../leads.json) has no ready recipe. Recommend stopping incomplete after coordinator review. Neither archival completion nor whole-ROM classification is established.
