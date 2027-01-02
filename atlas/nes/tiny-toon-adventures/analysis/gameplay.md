# Tiny Toon Adventures · NES · round 1

English title, US licensing, Konami 1991, internal MAST910809. Coordinator matched [NES-NI-USA](https://nescartdb.com/profile/view/264/tiny-toon-adventures) PRG/CHR CRC32 9CB55B96/A024AE14. This analysis applies to workspace SHA only.

[GameFAQs NES cheats](https://gamefaqs.gamespot.com/nes/587707-tiny-toon-adventures/cheats) search excerpt suggests repeated A, B and Select, then a final A with Start. Tested on this image. Finish with **A separately, then Start**. A chord failed. $CE6E compares new button bits exactly against a terminated series. Japanese invincibility variant untested. The guide suggests multiples of eleven carrots and the exit key for the spaceship. That natural trigger remains unconfirmed. Stage select 24 enters the spaceship arena directly.

[Routes](scenarios.json) use ordinary controller 1. Start advances title and toggles gameplay pause. On stage select, Up wraps to 24, Down advances, A or Start accepts. After map and companion choice, Right+B and A exercise running, jumps and underwater movement. Tested stages 5 and 7 (boss and swimming), 13 and 18 (chases), 22 (mansion), 23 (final boss) and 24 (spaceship), some via RAM. World/substage identifiers come from $F162. The final boss completion and credits were artificially triggered. No full ordinary clear or complete stage inventory claimed.

## US release and partner controls

The [US cartridge record](https://nescartdb.com/profile/view/264/tiny-toon-adventures) lists December 1991 and matches the combined headerless CRC32 99DDDB04 as well as both individual chips. [US release details](https://gamefaqs.gamespot.com/nes/587707-tiny-toon-adventures/data) agree. The [NES manual](https://www.thegameisafootarcade.com/wp-content/uploads/2017/03/Tiny-Toon-Adventures-Game-Manual.pdf#page=5) describes Furrball climbing with A and a direction toward the wall, and Plucky gliding and swimming. These are documented controls, independent of local execution coverage.

Redirect 1 continued past the credits with artificial [shortcuts](scenarios.json). The end marker reached the final fade-in sequence. A separate run at ending step $0D displayed [THE END](redirect/r1-b837/terminal.png). Step $10 persisted through a short Start test. No ordinary completion or reset inferred.
