# Final editorial acceptance

Reused the complete round2 readability review of 942 physical scaffold entries and 48 meaningful units. This was a targeted acceptance pass, not a new structural investigation or mandatory reread of sound source. Current classified-source readability remains complete; the one unclassified byte is explained locally.

## Findings addressed

- `TestPlayerObjectGeometry` and its collision/rectangle callers used the established destination pointer as raw `$40/$41`. Named it `GeometryDestinationLo/Hi` only within the proven geometry family. Rectangle destinations use the existing `BoxATopLo`/`BoxBTopLo` symbols. The rectangle builder's `$44/$45` frame-descriptor source now uses `GeometryDescriptorLo/Hi`. Addressing prefixes and all encoded values are preserved; unrelated scratch-pointer roles keep their local interpretation.
- The reviewed `Bank4BossDispatch` unit ended before the newly classified removal dispatcher. Its physical extent now includes the complete initialization/update/removal prefix and three eleven-word tables, physical [65552,65657).
- Source locations previously included `source/` even though the audit resolves them relative to `commentary/source/`. Refreshed every location as `game.asm:line`, selecting the actual physical marker or routine label.
- The scaffold has 733 Code records, while meaningful units intentionally span multiple records. Added 687 bounded inventory fragments referencing the existing 48 meaningful parent units, rather than inventing hundreds of routines. There are 735 unit records after splitting; fragments preserve parent summaries, reviewed credit and effective bank context. Every Code interval is covered by its local reviewed unit references. The original full-ROM region scaffold is unchanged.

## Targeted consistency checks

Checked geometry pointer producers/consumers and operand widths; scaffold identities/partition and all source-location targets; meaningful-unit physical coverage; obsolete unknown-tail/table wording; removal table/offset boundaries; incoming-flag classifier description; glyph-slide distance; and retained uncertainty/reachability limits. The six removal words at F532, five offset bytes at F604 before F609, incoming N/Z contract at EB38 and decreasing glyph-slide distance at workspace0E remain explicit. Existing useful prose and mechanical uncertainty were retained. No new unfinished readability range was found.

## Limits

Physical [121601,121602), fixed CPU $DAF1=$60, remains Unknown. Adjacent contracts do not discriminate an independent RTS stub from a literal byte; the round2 redirect rejection and scoped negative findings remain applicable. Classification is 131087/131088, despite a rounded 100.00% display. Natural lethal/corridor/ending reachability, some original graphic/record schemas and visual identities remain unresolved. Supported bank-preservation and RAM-pointer preconditions do not imply arbitrary farcall nesting or full game/hardware compatibility.

The documented `commentary.py audit` supplies the final machine inventory check, fresh byte-identical rebuild and refreshed reading copy; its exact result is in `audit.json`. It validates fidelity and inventory, while this assessment supplies the prose/semantic judgment. No archive, deletion, toolkit edit, publication, or goal completion is part of this acceptance.
