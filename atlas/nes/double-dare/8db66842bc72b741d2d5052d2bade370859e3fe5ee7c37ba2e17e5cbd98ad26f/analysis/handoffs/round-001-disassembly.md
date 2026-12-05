# Round 001 disassembly handoff

Single pass finished; ROM **incomplete**. Next phases are commentary then redirect.
No toolkit changes, archive, publishing or commercial downloads performed.

ROM classification: 11.08% (29045 / 262160 bytes classified; 233115 bytes unknown).

Code15065; Data11487; Text2493. 846 regions all carry evidence. Code provenance:
Static4538 bytes, Observed10527 bytes. Natural startup produced502 unique ROM
opcode starts; saved scenarios collectively5626 unique physical opcode starts,
including artificial execution. Execution and classification are separate metrics.
All physical 8KiB bank code/data/unknown counts: [metrics](../round-001/metrics.json)
and [progress](../progress.md). Header16 bytes classified separately.

Final checkpoint: [map](../../maps/pass-001-disassembly.json),
[source](../../generated/pass-001-disassembly/game.asm),
[verification](../pass-001-disassembly-verification.json). Internal state
[analysis/state.json](../state.json); exported maps/current.json. Map validation
passed; generated ca65 assembly rebuild is byte-identical; input SHA256 unchanged
8db66842bc72b741d2d5052d2bade370859e3fe5ee7c37ba2e17e5cbd98ad26f.
Baseline and intermediate startup/menu/setup/trivia checkpoints retained.

Structural work: validated reset/interrupt vectors in all eight32KiB banks;
contextual fetch roots and bounded connected traversal; bank0 NMI dispatch slice
80C0..80EB; menu selector/pointer slices8CF3..8D21 and8E38..8E9A; bounded nametable
upload sourcesD7F2..DA31;20 maximal uniform00/FF ranges totaling10657 bytes;
recognizable text inspected independently of code overlap. Generic non-code purpose
is unresolved where not supported. All bank indices are effective physical8KiB.
Static decoding alone and pointer targets were not treated as execution evidence.

Gameplay: identified Double Dare through natural presentation. Corrected NES inputs
use full `buttons` arrays. Natural title snapshot retained. Artificial presentation
elapsed-counter patch0530/0531=$021B skips the slow logo. Menus/player/skill/team
and opponent selection tested; name editor cursor0534/0535=14/1 and debounce0530=0
allows END. Gorilla toss-up bank6 initialized and directional/throw handlers visited.
Result062E=1, winner0570=0, countdown1D=FF returns to $10/control screen.
Trivia answer B confirmed $10. Dare/Double Dare confirmed value40. Question counter
052E=10 in valid answer-result state reaches HALF TIME;052E=21 reaches human win,
then correctly initialized obstacle preview and RUN. Alternating movement/jump
inputs tested. Active course timer0568/0569=1/1 gives SORRY00, then credits via
120-frame continuation. No obstacles/prizes won; separate physical-challenge
minigame and all eight obstacles remain unvisited. See [scenarios](../scenarios.json)
for exact buttons, releases, snapshots, patches, budgets, statuses and ancestry.

Failed attempts retained: generic button/pressed API inputs were silently ignored;
long-held Right toggled twice; direct RAM23=17 bank7 dispatch missed setup and made a
malformed scene (superseded by initialized count21 route). Physical-choice option
was displayed, but accepting it still produced timeout/answer result even after
correcting timer premise. Do not repeat unchanged. courseterminal/prizewait
processes exited143; per-step saves let courseexpiry/prize-short finish the route.
No active process needed for resume; import retained snapshots directly, reassert
full button arrays, start tracing after import, load state explicitly.

Ready research: R001-L07 bank2/3 question decoder and bounded compressed-data
structure; R001-L08 connected menu/bank6/bank7 handlers and returning mapper-aware
callees; R001-L05 physical-choice turn/input contract at CB23/CC38. Detailed
outcomes and recipes in [leads](../leads.json) and [investigation](../investigation.md).
These need role/extent or calling-contract research, not repetitive gameplay.
Unknown banks still contain substantial mixed code/graphics/compressed content;
no whole-bank data claim made. Source readability/editorial review remains next.

Toolkit: one confirmed documentation/API consistency bug NES-001, no blockers;
[report](../toolkit-issues.md). Shared protocol documents button/pressed but NES
silently accepts only buttons arrays. Workaround tested. Toolkit commit
b127694a7a1daadb770b659b52373db7846e05ff. Scratch64KiB; selected round evidence710MiB;
free disk28GiB at handoff. No evidence cleanup performed.
