# Handoff: round 1 editorial pass

- State: finished. Classification is unchanged: 262156 of 262160 bytes, 4 unknown. Map, ROM and toolkit were not edited.
- All 10 comment corrections from `analysis/leads.json` are applied.
- 79 comments on code and tables were wrong and are corrected, plus 4 RAM and 3 CHR descriptions. Counts per bank, checks and limits: `commentary/editorial-audit.md`.
- Two enemy routine names were swapped (types $56 and $59) and are now right. Several other names changed; labels in the map keep the old ones.
- `commentary/uncertainties.md` now holds the redirect results and the slips found by reading. The latter were not tested by experiment.
- `analysis/gameplay.md`: corrected how map cells are entered, the slot counts, the password digits and the fountain room ($36, not $08).

## Open
- The four unknown bytes. No useful step inside this ROM is known.
- Not tested: a captor in slot 0 for python, spider and moth, and whether a room fills all eight enemy slots where a platform appears.
- Bulk graphics, terrain and sound data were not compared byte by byte with their descriptions.

## Change after the pass (coordinator)
- The source quoted the game's text as string literals, which the archiver rejects. The 125 message texts are now image references, each with a short paraphrase from `commentary/notes/messages.txt`; `review.json` uses the same paraphrases. They were written from the decoded texts.
- An archive dry run in a temporary directory (recipe, restore, verify) then gave the exact source and a byte-identical ROM. No archive was made.
