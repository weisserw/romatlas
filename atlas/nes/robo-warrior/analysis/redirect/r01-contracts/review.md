# Round 1 redirect | pass-001

[Plan](plan.md) · [read-only test](check.py) · [output](check.txt) · [reviewed assembly](../../../commentary/source/game.asm) · [map](../../../maps/pass-001.json)

The internal map SHA-256 is 9b1ec28111b817780667e8610c3bce736e6165a35222568b9aa2909959889646. The complement of its region union contains these five individual bytes. The numbers bracketing each hole are map region IDs. The [counts by bank](../../investigation.md) are unchanged, with 33,680 code and 97,403 non-code bytes. No classification was applied.

| Physical | CPU | Effective PRG slots | Before / after | Disposition |
|---|---|---|---|---|
| $13D9B | $BD8B | 8,9,14,15 | 229 / 110 | blocked, return versus separator |
| $1F691 | $F681 | 12,13,14,15 | 821 / 256 | propose Static INY, normal |
| $1F705 | $F6F5 | 12,13,14,15 | 813 / 517 | propose Static INY, vertical |
| $1F77D | $F76D | 12,13,14,15 | 681 / 257 | propose Static INY, horizontal |
| $1F7FD | $F7ED | 12,13,14,15 | 824 / 519 | propose Static INY, both |

## Four cursor continuations

Run python3 analysis/redirect/r01-contracts/check.py from the workspace root with pass-001 state. It uses the configured decoder to walk only mapped instructions and scans direct edges conservatively across CPU aliases. The four gaps are fixed in bank 15. DrawFrame selects page 6 through $CCE6 after stacking the old page (source lines 23232–23327 and 17199). The direct path consumes count then bypasses both extents, while the alias path reads both and pops its reflection mode. Both arrive with Y=3 and a saved page above the caller return. Each read uses (frameLo),Y.

The first pointer at page 6 $8042 gives $822A. Taking that as the directory limit gives 244 words, 171 direct and 73 one-hop aliases, all resolving and all four modes represented. Sorting the 164 distinct direct bases, every interval to its successor or VisitShop $8EAB is exactly 3 + 3 * count bytes, counts 1 through 31. This independently constrains the skip width, Y never wraps over a frame. No assumption that every index is selected.

In source lines 23327–23755, each loop consumes Y offset then X offset then tile. EmitSprite keeps Y. Its caller jumps past two increments to DEC $89. Both X rejection branches converge on the second increment. For a discarded part after the first field, the precondition is Y=4+3k with positive partsLeft and the frame and page stack intact. Exactly two increments give 6+3k, matching both established paths. The candidate consumes the X position without reading it, the established INY bypasses tile. DEC overwrites N/Z before BNE. The next part reloads A and X and resets arithmetic carry before use. Exit clears carry, pulls the saved page once, selects it and returns. No OAM write or extra stack action occurs for a skipped part. Only the first INY is proposed in each case.

The alternative would insert a one-byte separator *inside* the same skip ladder at all four sites. It would have to equal the exact missing cursor operation every time. This is one repeated template, with an independent full record layout, accepted single-field skip, normal consumption and compatible stack/flag contract. The mapped single-byte separators elsewhere are $FF. Clip entries are even but neither that parity nor an 8-bit branch requires a pad. A copied remnant of a removed first-field rejection is consistent with the static code role. No first-field branch is present, and this does not assert an original implementation or actual execution. Forcing a PC to these sites cannot settle intent.

## Rejection review for $13D9B

The candidate is a one-byte empty RTS handler in page 4, immediately after the observed scan return. At $BD13 the caller's return is available once. BMI $BD8A from $BD16 ends the scan, and the earlier JMP loops to $BD15. Executing that RTS consumes the return with no fallthrough. The detached-part path balances its PHA/PLA around RestoreBombSlot $BD9A. No second return is required (lines 6278–6385). No direct edge to $BD8B in 15,956 mapped starts. Every exact little-endian $BD8B or RTS-adjusted $BD8A occurrence crosses two instructions, documented with bytes in check.txt. This rules out those contiguous vector forms, without excluding arbitrary computed entry.

The fixed stage test at $C5AC and page 4 stage match at $800B bound seven ordinals, with STX bossType only on match after ClearArena. Phase one calls CheckBossBlasts (lines 468–535). The blast loads at lines 6309–6318 begin at $BD93 and $BD8C. The two sets exactly occupy 14 bytes before RestoreBombSlot. Damage bytes are $F1/$F6, rectangle offsets $5C/$60/$64/$68/$6C. A leading $60 cannot supply a normal indexed cell at either base. Nearby $BCF7 and $BDEE show seven-value groups directly after returns, even at odd addresses. This weakens both a required alignment separator and a table prefix. It does not establish code by exclusion.

In the comparison set, each mapped second RTS has a separate branch (lines 1155, 5003, 12149, 14450, 21081) or an explicit vector (HoldDive at 2775 and IgnoreItem/SkipItem at 20965–20966). At physical $199D0 a return is also followed by $60, there indexed as RoamerSteering (11535,11613). Adjacency discriminates neither role. The strongest code alternative is a redundant empty entry, but any RTS would satisfy that unconstrained contract. A residual separator or single datum is credible even though a $60 filler convention is absent. Unlike the four INYs there is no independently specified continuation that needs this operation. Neither generic non-code nor code is justified. Reopen for a distinct stack producer, split pointer construction or independently evidenced separator convention. Arbitrary forced execution and more ordinary boss selections would not resolve this distinction.

## Other paths

All five indirect jumps use workLo loaded from named boss tables at $8136, $8180, $9005, $90CA or $944C (lines 651–661, 719–730, 2749–2775, 2878–2906, 3467–3495). These use contiguous words. The other synthetic RTS tables and scene stubs are recorded in [initial analysis](../../investigation.md). The direct scan includes unlabeled starts and uncommented continuations. Source has no additional unreviewed region. Neither the $ED audio over-index (page 5, target $A8AE), pitch overread, recorder write nor tile/panel extensions in the [uncertainties](../../../commentary/uncertainties.md) supply a transfer here. Existing bounded transfer evidence and the arithmetic panel counterexample remain valid. No new generic data claim or useful progression-derived discriminator follows.

## Progression follow-up

[Checklist](../../scenarios.json) retains the earlier natural movement and inventory, Period 7-1 movement, boss and ending through staff and END. The previously deferred stage goal, shop and side room have direct RAM shortcuts. From the clean go snapshot, stage $01 belongs to ShopStages ($9002). $C399 tests $01C0=$27 before the top-edge alternative and ClearStage polls $FA. The counter center ($D8,$A0) transforms to cell ($0D,08) through LocateCell with scroll zero. Compare the last CounterCells pair ($8FC6) and fifth ShopPrices value ($90D0). The [purchase capture](purchase.png) displays 27 medals after a 32-medal injection and A press. [Follow-up samples](follow.log) show the shop loop and the blocked rightward exit in the counter row.

$C3A9 uses Y below $1F in nonzero stages to select subscene index four, entering PlaySideRoom via $C53B. $FA04 + 6*1 + 2 gives $37,05,01. Supplying $04AE=$37 matches the first room. The [first trial](first.log) sampled too late. [Earlier captures](side.png) and follow.log show the room and a death return with the visited bit set. The energy write alone did not clear an active death countdown. A further probe explicitly clears $7E and uses the lower shop exit instead of the blocked counter row. The first process for that probe stopped with signal 15 before providing a sample.

The [timer retry](room.py) confirmed [active movement](move.png) to Y=$9D with loop fetches at physical $1F8B0 and a Down return to the field with $01EA=$02 and $7E=0 ([samples](room.log)). These are artificial routes only. The logs report per-sample instruction totals and retain selected filtered physical hits from the first 1,000 aggregate rows. No sample lost aggregates. Detail retention was deliberately zero. Repeated addresses across branches are not one timeline. No map provenance changes follow.

A separate restore of second in room.py reached the lower shop exit at $F0,$C8 after the goal shortcut. The game advanced $4A to 02. The last frame was black during the transition, ending in [10,11,14,15] with 58 bank switches in the sample. This confirms advancement only. Earlier stage, later gameplay and END routes already provide broad progression. No remaining structural candidate depends on a new stage visit, key route or additional purchase.
