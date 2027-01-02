# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 001 — US NES

Tiny Toon Adventures 2, Trouble in Wackyland. The title at frame 816 credits Konami 1993. Coordinator verified PRG and CHR CRC32 491F0DE8 and B55AC845 against https://nescartdb.com/profile/view/530/tiny-toon-adventures-2-trouble-in-wackyland (NES-T2-USA). No further revision claim.

https://www.mobygames.com/game/10126/tiny-toon-adventures-2-trouble-in-wackyland/ suggests collecting tickets opens the castle. https://hoz14nes.wordpress.com/2017/03/16/tiny-toon-adventures-2-trouble-in-wackyland/ describes four golden tickets, score trades at the gate, and jumping, ducking and a B attack on the train. Treat these as test hypotheses. The ordinary ticket prompt, castle location, visible ticket counter and train were confirmed. Golden ticket acquisition and trades were bypassed, with no claim of a natural clear. No password used.

See [scenarios](scenarios.json). Reach the title at frame 816 with no buttons, then press Start for 3 frames, release 172, Start 2, release 82. The park menu accepts directions and A or Start. Right selects roller coaster, A advances instructions. The ride costs four tickets, with ten at the menu and six shown on the track. $50 is P1 newly pressed, $52 held, $FF4E compares two reads. The NES RPC takes buttons as a complete array. The first probes through intro used singular button/pressed parameters that produced neutral input. This was corrected for story onward.

At the ride prompt $25 is one-based. Park dispatch $99E3 uses $06DE, entry 14 at $9EC5 exits after a fade. Set $06DE/$06DF to 0E/01 and $25 to 02–05 to reach bumper cars, train, river or castle respectively. $9EEC decrements before the play state starts. Room loader $CE36 fetches a seven-byte record indexed by $79 after the transition clears RAM. Castle rooms 0, 4 and 6 shown with Buster, door platforming and the large mechanical boss. Mode 9 demonstrated the dark finale sequence and scrolling credits via different substates. See [boss](pass1/boss.ppm), [credits](pass1/credits.ppm) and the per-run RAM and contexts. No inference that edits reproduce inventory, difficulty or all natural transitions.

## Round 3 metadata check

[NES Directory](https://nesdir.github.io/81A5EB65_USA.html) and [NesCartDB](https://nescartdb.com/profile/view/530/tiny-toon-adventures-2-trouble-in-wackyland) identify Tiny Toon Adventures 2: Trouble in Wackyland as a 1993 US NES release. Recomputed PRG and CHR CRC32 values 491F0DE8 and B55AC845 match NES-T2-USA. The ride ticket deduction above supports the README description. No new gameplay observations.
