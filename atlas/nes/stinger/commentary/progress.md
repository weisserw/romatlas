# Round 2 commentary complete for pass-002

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

The [prior commentary](../analysis/round-1/commentary/progress.md) was preserved before preparing the changed baseline. Both frozen inputs match the current map and internal state at 2a9a29ab4d65aa1309e58fed09744a8841cc858f7df864bed2fb5cad0c11c8b6. Compared generated boundaries and labels, checked image identity and CPU views, and carried reviews by physical range. The [migration script](../analysis/r2/migrate.py) records the initial transfer only. Maintain source directly.

All 253 regions and 660 units reviewed, with 10,893 nonoverlapping instruction lines across the listing. No pending readability ranges. Region 204 ends after two eight-element fraction arrays. Region 253 follows in physical order at [124197,124228). Reviewed changed dependencies against the three redirect findings and checked the reading copy for long unexplained blocks, including the caption, burst, audio, triple-shot, rescue and demo paths. Checked unit anchors and bounds. Final editorial audit remains pending.

Examples in [source/game.asm](source/game.asm) (add two lines for the reading copy)

- TryOffsetShot at 15121 scans slots 17 through 31 and bypasses cooldown and quota. LaunchEnemyShot at 15189 adds the selected offset and uses AimAtTarget at 15280 to resolve signs and quantize distance before scaling. No caller established.
- CheckLastPage at 14590 explains the horizontal transition after the directory ends. BuildTileRow at 18250 uses separate attribute and scaled tile bases. StageEvents3 at 18121 isolates five bytes lacking a page reference.
- WaveAndAnimationScripts at 8272 identifies the interleaved formats. ScreenRecords at 8683 explains continuations and shared endings. ReadDemoButtons at 18561 reads duration before the mask. DemoInputs at 18633 exposes three starts and one shared end.
- SetNoteLength at 3137 follows inline cues into duration and pitch. OrbitSatellite at 6837 folds phase and combines shifted samples for each component.

[Uncertainties](uncertainties.md) cover remaining interpretation limits. No new structural conflicts. No map, toolkit or input edits. Both builds passed byte comparison. [Final verification](verification.json) compared source SHA-256 c30356211c2eb3d54f3430118c7681e959b6c23e76eb6f798e12d7d7f032d4c4 rebuilt against input SHA-256 9553c2fc5409d1dc95a7d4abeb149f277c96af3d3b58582c33b85e90fb73b25a. Refreshed [reading copy](reading-after.asm) SHA-256 1b4254ccfdbdfc9e9d0538ef7eed038a0f347654a1cab1b3bc274e0f9bd57645. Free disk 20 GiB, scratch 188 KiB.

## Final acceptance

[Editorial review](editorial-audit.md) completed on unchanged pass-002 source. The [audit](audit.json) passed for 253 regions and 660 units with a fresh byte-identical rebuild. Reading copy refreshed, hash unchanged. No remaining editorial backlog.
