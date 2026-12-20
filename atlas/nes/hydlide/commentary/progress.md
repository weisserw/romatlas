# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 in progress

Prepared the verified pass-001 baseline. Manually traced all PRG instructions and the 7 dispatch tables using the compact listing from analysis/editorial.py. Draft names and prose in analysis/labels.txt cover all direct targets and handlers. Integration of variables, constants, data notes, full source edits and review across physical [0,40976) remains pending. Verify after application and refresh reading copy. At $CAE6 the Varalys gate tests inventory flags $60-$62 for jewel, ring, ruby. Redirect should correct the earlier fairy interpretation using the $A69C inventory and $9861 name rows.

## Round 1 commentary handoff

Completed current-source readability on pass-001, physical [0,40976), fixed PRG banks [0,1,2,3]. All 151 regions and 472 units reviewed. Checked each unit's physical continuity and source label location, including header and CHR. The 10,860 decoded instructions now use named control destinations and memory references. Reviewed the dispatch paths, player and actor fields, map expansion, transitions, field windows, password state, spells, ending and music. Named and linked the room and actor tables, per-room encounters, packed maps, stream descriptors and APU presets. No deferred classified or unknown ranges. Editorial acceptance remains pending.

[Source](source/game.asm) and [reading copy](reading-after.asm) stay local. Final commentary verify passed byte-identical with original SHA-256 40535404b1a17c89d3fbfa24e8e8d63c1619f1e0540915b64c889ffd4f8c586e and source SHA-256 7816845fff922468944f57accafc193efa2a50bcc1b11ba883afa15d611b7ac8. Refreshed the reading copy after verification. See [verification](verification.json), [review inventory](review.json) and [interpretation notes](uncertainties.md). No audit run.

Redirect should correct the earlier attribution of the three Varalys prerequisites after checking the cited writers and existing scenario inputs. No map edits requested. No new gameplay experiments. Natural use of three sound wrappers and the exact use of several sprite pairs remain uncertain. Static readers and contiguous table boundaries support their structural roles. [Toolkit report](../analysis/toolkit-issues.md) — no toolkit issues found.

## Round 1 final editorial acceptance

After redirect r01-7816845fff92, checked the remaining concrete editorial questions, corrected the blocked-movement contact description and clarified the four transitions. Separated the wave collision continuation from the sprite helper in review.json. All 151 regions and 473 units have reviewed status and current source locations. Full physical coverage [0,40976), no skipped ranges. [Editorial checks](editorial-audit.md) and [remaining interpretation limits](uncertainties.md) document the findings.

The final [audit](audit.json) passed with editorial_audit true and a fresh [byte-identical verification](verification.json). The toolkit refreshed [reading-after.asm](reading-after.asm). Source SHA-256 737dfc95a9c323ce4e3e13044af2b5262b48916ce75072c96e05ba8cd71660d6. The input, maps and frozen state are unchanged. No additional gameplay claims, archive or publication. [Toolkit report](../analysis/toolkit-issues.md) — no toolkit issues found.
