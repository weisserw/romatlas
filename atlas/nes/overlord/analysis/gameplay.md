# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Overlord (NES, English, Virgin 1991/92, exact revision uncertain)

Local credits, terminal banner, planet reports and title identify this strategy game.
[US manual, pp. 4 onward](https://www.thegameisafootarcade.com/wp-content/uploads/2017/02/Overlord-Game-Manual.pdf)
suggests Start to reach enemy selection, Play or Saved Game via up/down,
D-pad between icons, A/B for actions and holding A with directions for submenus.
Test Play and a later opponent independently. Inspect planet ownership for victory
and fleet controls for battle. The debugger expects a buttons array per port.

Manual sections 4–5 identify four freely selectable campaigns. Verified locally
that Start from the settled title opens selection. A also cycles portrait, and
three Select presses separated by 76 frames select the fourth ($FE = 3).
Start launches. Home slots 7, 15, 23, 31 follow $EE1F. Verified campaign
indices 1 and 3. Wait for the terminal messages to clear before selecting a panel.
A on the shipyard icon reached the dock selection and energy ship readout. Starting
a battle normally or winning by conquest remains unverified. The opponent fills
the role of each system's adversary. See scenarios.json for artificial battle,
loss, and final victory transitions. No discrete boss stage identified.

## Release identification for the handoff

Overlord, English US NES. The [NES release list](https://www.nesworld.com/nes/files/rarity/nes_games.pdf#page=9)
and [GameFAQs US release record](https://gamefaqs.gamespot.com/nes/587501-overlord/data)
agree on January 1993. [MobyGames](https://www.mobygames.com/game/4032/overlord/releases/)
lists 1992 for NES. The two US release listings are more specific. The local
1991,92 copyright and abbreviated Nintendo licensing line match the retail
distinction described by [Hidden Palace](https://hiddenpalace.org/Overlord_(Prototype)).
The in-game reports distinguish terraforming, battle cruiser equipment, missiles
and hover tanks. These features describe the game, without claiming a full
playthrough or proof of the precise cartridge revision.
