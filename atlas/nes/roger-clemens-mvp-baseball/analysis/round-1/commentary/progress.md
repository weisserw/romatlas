# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 • pass-001

Completed the current-source review across all 1,031 scaffold entries, including
the header, 16 physical PRG banks, 32 physical CHR groups and the five isolated
unknown-byte notes. [Source](source/game.asm) and [reading copy](reading-after.asm)
include 831 named entries, helpers and continuations, 1,586 further control-flow
destinations and 654 PRG lookup bases. [Review](review.json) has 1,447 unit
records including fragments split by confidence and view boundaries. Unit
lengths sum to their parent intervals. No pending classified range. Final
editorial audit remains pending.

Work used a local instruction walk checked against the frozen assembly and
a bank-by-bank reading of compact control flow. The text dictionaries here
record routine names, notes and lookup names. Local scripts applied those,
named branch tests and effects, and tracked review locations. Treat source
and review.json as canonical. The scripts are specific to pass-001 and must
not overwrite later work.

Examples include DecodeScreen (four packed operations per command byte),
UpdatePitch (contact and line setup), ChooseThrowTarget, EditLineup,
BuildSeasonCalendar, EncodeSeasonPassword, PlayVoiceSlice and TickAudio.
R6/R7 pair calls use distinct symbols even when their CPU windows coincide.
RAM names include mode aliases and shared scratch. Numeric literals remain
for local thresholds, field values and addresses assembled in pieces.
See [uncertainties](uncertainties.md) for limits and redirect questions.

The preparation check and symbolic rebuilds passed. Final [verification](verification.json)
matched input SHA256 24da54ee5c158a1db0ae2d36901bebc6203f00be4079b4a270115664d9b9a758.
Source SHA256 736a09f404d6a1a02c38c9aeaa382810d54dd44b7f17e3a3dc5edc34455196d1.
The read command refreshed reading-after.asm after verification. No map,
ROM, toolkit or historical record changes. [Toolkit report](../analysis/toolkit-issues.md)
has one previous confirmed input mismatch, no new issues or blockers.
