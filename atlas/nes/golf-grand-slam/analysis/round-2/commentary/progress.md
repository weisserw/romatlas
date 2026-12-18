# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 · pass-001 commentary complete

The initial pending state above is superseded. Fresh [verification](verification.json) was byte-identical and the [reading copy](reading-after.asm) was refreshed. The frozen map and state still match the workspace. All 633 scaffold regions have source locations and reviewed summaries, including the unresolved byte. The 1,089 inventory records split at scaffold boundaries and cover 708 distinct named code entries including the seven bank-specific reset copies. All 28,015 code bytes are represented. Final editorial acceptance is pending.

Read [game.asm](source/game.asm) with [symbols.inc](source/symbols.inc). The driver at line 273 arbitrates music and temporary effects. Lines 4751 and 18430 distinguish flight and cup capture. Lines 6362 and 7717 handle tournament outcomes and password validation. State dispatch at line 10842 and the frame update at 12207 connect them. The course profile at 11706 uses separate column and edge tables. See [uncertainties](uncertainties.md) for the interrupt question, tentative game terms and remaining format limits. No classified ranges deferred. The scripts and naming notes under analysis are historical authoring aids for this initial baseline only. Maintain the assembly directly.

## Round 1 · final editorial acceptance

After the coordinator accepted the redirect's incomplete classification decision, the [editorial pass](../analysis/editorial1.py) replaced 278 comments that only repeated their labels. Examples include the zero flag returned by DecrementVoiceField, the extra horizontal bit in LocateBallCell and the cursor order for the two-row text buffer. Checked state and step selectors against the handler lists. Named remaining immediate transitions, view combinations and player field sizes, including the separate eight-byte name and stroke groups. Corrected the music-hold and pending-lie aliases. Maintained source line numbers for earlier investigation links and updated the reviewed summaries.

The [final audit](audit.json) accepted 633 regions and 1,089 units, ran a [byte-identical verification](verification.json), and refreshed the [reading copy](reading-after.asm). Source SHA-256 values are in both reports. No pending editorial work. Physical 0x1C035 remains unclassified under the [redirect decision](../analysis/redirect/r1-c025/review.md). The earlier suggestion to investigate this byte is superseded by that review.
