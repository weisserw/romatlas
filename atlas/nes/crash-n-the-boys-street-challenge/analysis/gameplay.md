# Gameplay familiarization

ROM title screen identifies **Crash 'n' the Boys: Street Challenge**, 1992 American
Technos, English NTSC-like presentation. Exact revision remains unconfirmed.
Sources consulted 2026-11-28:
- https://www.digitpress.com/library/manuals/nes/Crash%20'n'%20the%20Boys%20-%20Street%20Challenge.pdf (original NES manual; PDF available, text extraction unavailable).
- https://www.youtube.com/watch?v=phh6BhkNT8A (playthrough search description lists hurdles, hammer throw, rooftop jumping, swimming, fighting).
- https://gamefaqs.gamespot.com/nes/587205-crash-n-the-boys-street-challenge/faqs/78467 (FAQ fetch restricted; no content relied upon).

Five-event format suggests practice/event selection is a productive shortcut to
representative mechanics, potentially avoiding a full competitive season. This is
an experiment hypothesis pending in-ROM confirmation. Start prompt observed;
short start pulses have not yet left the title and longer release/press experiment
is active. Logo, animated narrative intro and title confirmed by retained frames.
Later events and ending remain unvisited, and the RAM event/transition contract
is not yet understood. External material never supplies structural classification.

Practice mode confirmed locally: from mode menu (`buttons.snapshot.json`), two Right
pulses select Practice and A accepts mode; A selects event, A confirms, subsequent
A confirmations choose team, CPU assignments and event/character prompts. Menu
transitions require releases and delays. The reproducible successful routes are
`route-practice.json`, `route-hammer-setup.json`, `route-swim-natural.json`,
`route-roof-correct.json`, `route-fight-natural.json`.
Natural event selectors at RAM $009C/$009D are 0 (hurdles), 2 (hammer), 4 (swimming);
these are not sufficient to reinitialize an event after its announcement. Edits at
that point produced corrupted hurdles presentation, so they must not be retried
without a better transition contract. Practice menu ordinary inputs provide safer
access to all event initializers.

Further ending research:
https://www.world-of-nintendo.com/game_endings/nes/crash_n_the_boys_sc.shtml
search excerpt claims first place with Southside is required for ending; unconfirmed.
https://tasvideos.org/1090G documents a best-ending run, potential redirect route.
No direct ending shortcut was found. Third-party health RAM $0359 hypothesis at
https://matrixpicks.com/games/nes/crash-n-the-boys-street-challenge/cheats/
remains untested. No Game Genie ROM patches were applied.

Local redirect confirmation: normal-system confirmations reach town; Start opens character status. Shop state40/countdown$069B=1 is a supported transition into initialized event mode5. Artificial ending transition into mode7/state3 with gate$004E=0,$0054=1,$030B=0,$032C=0 produced office conversation with Mr. Thornley; continued initialized ending state11 produced final “Coming Soon! Crash 'n the Boys Ice Challenge” promotional terminal, whose A input returned to Technos startup. No natural victory/staff-credit claim. Exact snapshots, patches and input/actual cycle records: analysis/redirect/r001-a/*-actions.json, outcomes.md and scenarios.json. Shop interior and intermediate result scoreboard remain unconfirmed. Do not reset PC/stack from a transient sprite bank; rejected result-main-entry probe loses saved bank context.
