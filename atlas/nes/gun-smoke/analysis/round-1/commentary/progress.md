# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

Round 1 working pass. Symbolic branches, RAM, ROM lookup bases and dispatch words assembled byte-identically (intermediate source digest eaf6c4d3a61ed83a9198d39370d678cce7c4dd0c343dc2d234d6ab91dda794fa). Added stage and scene prose in the local edit plan. Audio, fixed-page and data prose and final review are being integrated. See uncertainties.md for C1.

## Round 1 handoff — pass-001

Current-source readability complete across all 651 scaffold spans. The 649 classified regions include 493 code spans totaling 19,399 bytes, plus 111,687 classified non-code bytes. Both one-byte unknowns have local boundary notes. No pending classified range. The 572 annotated sections are recorded as 855 physical review fragments where the scaffold splits them. Review locations resolve relative to source/. Final editorial audit remains pending.

See [assembly](source/game.asm) and [reading copy](reading-after.asm). Named dispatch words, task-local RAM aliases, parallel actor arrays, branch destinations, PPU/APU registers, timing and flag constants replace raw addresses. Examples include DispatchAudioCommand at line 5812, ActorHandlers at 6666, DispatchTasks at 8559, ReadInlineWord at 8847, ProbeTerrain at 9644 and TestEventHalf at 15089. Screen records, motion profiles and patterned data retain physical identities. [Uncertainties](uncertainties.md) records the stage-five boundary issue C1, two unknowns, selector branch and limits of gameplay interpretation.

Fresh [verification](verification.json) succeeded byte-identically against ROM SHA-256 4ad9629a2bacc158a7f50975869c7dfe533567ae399a5bdc5df2240286df259f. Source SHA-256 164b4fcd4c8a44203bf3c18a12a3cddf601db659fa820f158574dd041b4141f3. Refreshed reading-after.asm SHA-256 029054312d9c4ce98f4e3a152ec4a8c98053263cac8bf8fc90cae1b1f87c12f5. Baseline and state match pass-001. Intermediate edits under analysis/ are round-specific working records. Do not run apply1.py on a later map, as name sequences depend on this exact inventory.
