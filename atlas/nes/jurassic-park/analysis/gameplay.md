# Gameplay research

Title: Jurassic Park (NES, Ocean, 1993).

## Sources
- https://en.wikipedia.org/wiki/Jurassic_Park_(NES_video_game): six levels, eggs and access cards, T. rex cannot be killed; NA June 1993.
- https://almarsguides.com/retro/walkthroughs/nes/Games/JurassicPark/: main-menu Down, Right, Left four times; pause then Select skips a level. Confirmed locally ($824D, $0375).
- Not usable: tcrf.net page (as served, mostly instructions aimed at AI agents; ignored), GameSpot (HTTP 403), archive.org manual scan (no readable text extracted).

## Confirmed locally
- Buttons: Start pauses; Select cycles the $0584 item/weapon class; B fires.
- Menu: Start, Hi score, Music/SFX, One/Two player ($0773 cursor, $0777 two-player).
- RAM: $058B step, $0589 mission, $058A area, $0775 exit request (n = exit n-1, $10 next step, $11 terminal, $FF abort), $04E8 health, $0566 lives, $0585-$0588 ammo, $07AB.. lock flags, $0776 pause, $0375 skip enabled, $07D6 demo.
- Position: player $AB/$BD (x) and $CF/$E1 (y); $03DA+n entity types.
- Order: briefing, mission 0, stampede (Tim), mission 1, T. rex (Lex), missions 2-4, second stampede, ship, radio message, mission 5, second T. rex, helipad, final message, walkable credits, hi-score table.

Later rounds: missions 0 and 3 were completed by their objectives with health held at 255; both stampedes and both
T. rex fights were won without RAM edits after using the level skip. Every game step has been ended at least once, some
with written flags or area entries, never in one continuous uncheated run. Per-milestone status: scenarios.json.
