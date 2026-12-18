# Gameplay research

The [U.S. release catalog](https://www.thelegendofnes.com/licensed-games/h-licensed-games) lists Home Alone for October 1991. The [NES game profile](https://www.vgmpf.com/Wiki/index.php/Home_Alone_%28NES%29) identifies the action genre and 20-minute pursuit. The release year describes the U.S. NES game. The precise revision of this copy remains unconfirmed.

## Pass 1 — Home Alone (NES)

The startup [credits](pass1/120.png) identify Bethesda, THQ and 1991. English NTSC test setup, exact commercial revision and territory unverified. [THQ manual, controls and game rules](https://www.thegameisafootarcade.com/wp-content/uploads/2017/02/Home-Alone-Game-Manual.pdf#page=4) and [NES walkthrough](https://gamefaqs.gamespot.com/nes/563422-home-alone/faqs/78930) search excerpts identify a single 20-minute evasion game against Harry and Marv, A pickup and B deployment. No separate boss ladder or password needed for these tests.

[Scenarios](scenarios.json) confirm an opening staff roll, title, one continuous scrolling house, visible pursuing burglar, stairs, Start status display, A/B handlers, and the countdown from 1200 seconds. Start after the police screen also displays the house map with score and time left. The victory and capture pictures were obtained through separate RAM edits. Actual survival for 20 minutes and every trap interaction remain untested. A second string list at bank 4 $A22E is gated behind comparisons with $57/$AB at the opening. An alternate selection routine at $A723 cycles $2A through 0–2, but the normal gameplay initialization loads X=0 at $E152. Do not assume the other time limits are playable.
