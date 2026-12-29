# Rocket Ranger • pass-002 • terminal incomplete

The two-round investigation stopped after [rejection review](redirect/r2-exits/review.md) and [coordinator assessment](progress.md). All offsets include the iNES header. The physical image has 262,160 bytes. Of those, 25,343 are code and 236,813 are non-code including the header, images and text. Four bytes remain unresolved. See [bank totals](investigation.md), [scenario records](scenarios.json) and [game identification](gameplay.md).

## Lead outcomes

The [first redirect](redirect/r1-gaps/review.md) proposed two static additions. [Independent review](r2/handoff.md) verified R1-raid at $25E09–$25E10 and R1-outcome at $3EC65 without establishing execution. The [current commentary](r2/commentary.md) explains the skipped pad clear and spare outcome return. No further proposals survived the [second redirect](redirect/r2-exits/handoff.md).

|Lead|Physical offset|CPU|Effective 8 KiB PRG banks|Reason for uncertainty|
|---|---|---|---|---|
|R1-airship|$25693|$9683|18 19 30 31|The two signed axes end before this byte. A data trailer and an isolated return both fit.|
|R1-box|$280DE|$80CE|20 21 30 31|The win path already returns. Comparable wins have one return.|
|R1-boss|$2ED00|$ACF0|22 23 30 31|The inactive path jumps away and the active branch skips this byte.|
|R1-loss|$3C1B0|$C1A0|variable variable 30 31|The countdown exits early. The sound loop with similar helper placement uses a different exit.|

Each unresolved byte is $60. Decoding it as RTS would work, but a separator at a bypassed boundary would produce the same behavior. Reopen on a discriminating control path, data consumer or functionally matched redundant ending. [Execution sampling](redirect/r1-gaps/handoff.md) covers 8,431 bytes, including 4,637 only in artificial scenarios. Victory and loss were both tested with shortcuts.

The phase records refer to local scripts, traces and captures. The portable map and the commented assembly serve distinct purposes. [Commentary progress](../commentary/progress.md) and [uncertainties](../commentary/uncertainties.md) describe the current source. The pass-002 map SHA-256 is 3c28eec771542057469edd09e0d0413d840987da1e9a940064b82253eb43e3ed. Both generated and commented rebuilds matched the original SHA-256 fbcb40053bb4601b8b03e641aaff412a54d6ef0b2d3e738011e9d808a35f68c7.

[Final editorial audit](../commentary/audit.json) passed for 925 inventory entries and 1,013 units after source path corrections and clarification of the airship branch. This includes explanations of the four unknown boundaries. Classification remains incomplete. NES-001 concerns silent controller field handling. Replays use complete button lists including empty lists for releases.
