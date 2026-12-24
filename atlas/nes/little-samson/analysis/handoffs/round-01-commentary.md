# Round 1 commentary handoff

**Status:** finished, `audit` left for the last acceptance. **Input:** `maps/pass-003.json`; the map was not changed.
**Verification:** rebuild byte-identical (`commentary/verification.json`); reading copy refreshed.

## Scope
- All 1,673 code regions, 1,649 data regions and 128 CHR pages have a name, a description and a review record.
- RAM variables, object fields, hardware registers, object numbers, object types, stages, sounds and flag bits have symbols in `commentary/source/ram.inc` and `constants.inc`.

## How the records were made
- Names and comments are hand-written in `commentary/notes/`. `commentary/tools/apply.py` generates the source and `review.json`, and marks a region reviewed when it has a name and a description and all its branch labels are named. The mark therefore shows that notes exist; it does not measure their quality.
- Banks 13, 27 and 28: where code is identical to bank 26, the name and comment were carried over ("Like Samson_..."). Differing blocks were written by hand.
- Banks 16 (from bank 24) and 25 ($B503-$BFFF, from bank 22): byte-identical copies, named automatically from the original.
- One-line descriptions of jump tables and plain entry vectors are generated.
- Large data families (metasprites, animations, placements, level blocks, object records) are described once per family: format and consumer. Single records were not studied.
- CHR pages were described from one look at a contact sheet in grey shades.

## Readability
Routines read as named steps with their purpose above them; bosses and enemies are named by picture or behaviour. Weaker spots:
- Animation numbers, sprite positions and most timers are still plain numbers.
- Some tables hold several small tables in one region. They have one name, and the parts are listed by offset in the comment (`ReaperTables+88`).
- Descriptions of behaviour come from reading code and rendering sprites. Very little was checked in the running game.

## Unresolved meanings
See `commentary/uncertainties.md`: unidentified leftovers in banks 5, 8 and 10-15, three spare variables, the flag `EX_DUEL_SCENE`, the creators of objects $35 and $38, and several apparent oversights in the game code.

## Leads for redirect
CM-001 to CM-003 in `analysis/leads.json`. All concern labels or evidence text, none a classification.

## Remaining gaps
- `audit` and a final editorial pass over the whole reading copy.
- The secret route set by `StoneColossus` (`MapNode` = $11) was not followed in play.
