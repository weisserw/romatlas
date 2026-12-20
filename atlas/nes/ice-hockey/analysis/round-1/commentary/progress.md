# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 commentary complete for pass-001

All 219 physical regions from 0 through 40975 reviewed, 575 source units including 425 code entries. No deferred range. Fixed NROM slots 0, 1, 2, 3. Header and CHR reviewed separately from CPU address space. All units have source locations and range summaries in review.json. Editorial acceptance remains pending.

Traced both dispatch levels, pad edge filtering, roster setup, camera and OAM projection, movement and collision, penalties and shootout, opponent logic, bonus screen and audio. Linked pointer tables to named handlers, documented command and record formats and gave overlapping scratch fields contextual names. Generic data inspection used pass-001 references and indexed consumers, including profile and pointer strides. See uncertainties.md for the limits of those interpretations. No structural changes or new structural leads. Historical editing scripts in analysis/editor describe this initial batch only and must not be replayed over later changes.

Initial and refined rebuilds matched. The handoff rebuild matched all 40976 bytes and reading-after.asm was refreshed. See verification.json. No final audit was run.
