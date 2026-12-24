
## Pass-004 · user-authorized exception

ROM classification: 100.00% (524304 / 524304 bytes classified; 0 bytes unknown).

The map includes 524,297 evidence-backed bytes and seven user-authorized Manual Data bytes of unknown meaning. Code remains 112,166 bytes. Data including header and CHR totals 412,138 bytes. The observed subset remains 8,304 bytes. No new execution or research took place.

After loading the [pass-003 state](../maps/pass-003.json), analysis.unknown matched the entire authorized physical list exactly, in decimal [offset,length] pairs including the header.

`[[122902,1],[241953,1],[248793,1],[248907,1],[249810,1],[252656,1],[255181,1]]`

PRG15 $1E016 could be NOP. PRG29 $3B121, PRG30 $3CBD9, $3CC4B, $3CFD2, $3DAF0 and PRG31 $3E4CD could be RTS. Spacing remains plausible throughout. The [prior assessment](final-handoff.md) and [r1-hold review](redirect/r3/handoff.md) stand. Only the user's exception resolved their map treatment. Each map.annotate entry has Manual provenance and zero confidence in structural inference. No reachability or specific purpose is asserted.

All 32 physical PRG banks and all 32 CHR banks each have 8,192 classified bytes and zero unknown. The header has 16 classified bytes and zero unknown. All 1,682 earlier region records compare unchanged. Internal validation passed and analysis.unknown returned zero. The saved state, exported current map and validated [pass-004 map](../maps/pass-004.json) share SHA-256 `952d55b71588f3ae29a92de043f6bff248d89ebd4532f7c5ca5360d5a1b5e2c7`. The [fresh assembly](../generated/pass-004) rebuilt [byte-identically](pass-004-verification.json) against unchanged input. [NES-01](toolkit-issues.md) remains one nonblocking missing feature. No new issues. Editorial review of pass-004 remains separate.

## Terminal handoff · round 4

The map covers the whole image under the authorized exception. Structural evidence covers 515,993 Static bytes and 8,304 Observed bytes. The seven Manual bytes remain unproven. For the [pass-003 bank table](final-handoff.md), move each unknown count to Manual Data. The resulting data totals for PRG banks 15, 29, 30 and 31 are 5,758, 1,348, 760 and 1,962 respectively. All other counts stand.

[Commentary](../commentary/progress.md) reconciles all 1,689 regions and 2,564 reviewed units. Each Manual byte has a local explanation of the ambiguity. Some field meanings and possible alternate entries [remain uncertain](../commentary/uncertainties.md). [Redirect closure](redirect/r4/handoff.md) confirms an empty complement and no ready leads. The [strict editorial audit](../commentary/audit.json) and [standalone rebuild](../commentary/verification.json) passed against the original ROM with SHA-256 8b783f6dfef1402fc48701b6a3490f55b7ca17e7b859d2703dff015e0f2a5854. The [reading copy](../commentary/reading-after.asm) matches the buildable source. No review ranges remain pending.
