# Round 3 commentary handoff

Pass-003 current-source readability complete. The current map and state match each other and differ from both C2 inputs. Preserved the entire [C2 directory](../analysis/round-2/commentary/) before preparation. Compared all prior map records including views and evidence. All 952 match. The generated assembly differs only by the new headers at the five one-byte slices. Reapplied the local names and explanations by physical position against fresh source, checked the source changes against C2 and verified all review locations using instruction lengths, words and binary slices.

The [inventory](review.json) covers 957 reviewed entries and 1,378 reviewed units. The 788 code regions, 153 data regions and 16 image regions leave no pending readability ranges. Five data entries are manual exceptions with unknown meaning and no proof of structural role or execution. See [uncertainties](uncertainties.md). No new leads. The final editorial audit is pending.

Checked the [reading copy](reading-after.asm) for unexplained paths and formats, including the long portrait setup and digit fields at 17191 onward. Representative [source](source/game.asm) locations follow.

- Lines 7335–7365 show the skipped byte and DispatchSecond, from script pointer and four-byte step through the doubled selector and bank change. Lines 12042 and 12572 explain the two extra walk bytes.
- Lines 12882–12914 connect the reverse loop to its three tile IDs and show the return byte it skips.
- Lines 25254–25483 cover both move selectors. Clarified how X chooses a pointer group, which comparison has no effect, how ring state changes the outcome and energy selects the final group. Follow the button and side grid through the fighter word and direction lookup to ReadNestedByte at line 503. Boundary notes at 25377 and 25475 separate the extra bytes from these paths and the scale.

Fresh [verification](verification.json) passed byte-identical with SHA-256 19381b0f5b368082d47cedddc10ba91987d2ce76a55b45112e899247d7213034. Refreshed the reading copy after the last edit. The five manual notes appear there at 8247, 12954, 13484, 26289 and 26387.

## Final acceptance

The coordinator completed the [editorial review](editorial-audit.md) after R3. The [strict audit](audit.json) passed all 957 regions and 1,378 units, rebuilt the current source byte-for-byte and refreshed the reading copy. No pending review remains. The five Manual entries remain uncertain.
