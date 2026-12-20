# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## R1 — The Immortal, NES, North American license

Title at [140 frames](r1/title.png) confirms EA and 1990 Will Harvey. Revision not established. [NES manual](https://www.digitpress.com/library/manuals/nes/Immortal.pdf#page=3) describes title/demo, A or B to begin, and certificate selection. A during demo displayed the keypad here. Start launched the first dungeon. Directional motion and A/B trials, dialogue and combat demo in [scenarios](scenarios.json). [GameFAQs NES codes](https://gamefaqs.gamespot.com/nes/587351-the-immortal/cheats) mixes systems. Use the 0123456789rstvxy list matching the local $EB0D alphabet. Each of those seven supplied later/terminal certificates was tested by injecting the 13 digit indices at $007F and count at $79 with End selected, then pressing A. $9E3E–58 forms 4*row+column, stores it and increments length. The two final entries both load internal stage 7 with different $07C8, so an ending variant is possible but unconfirmed. $EA04–10 increments the stage and remaps 5 to 6, explaining the seven distinct stages. $E6A1 handles completion flag $07C6, and selects message $7F at stage 7. This reaches the completion prompt directly. $90AE in pair 12 instead selects $5B/$5D epilogues through $ED57. The story route through the dragon and potential credits is unconfirmed.

## R2 review of redirect evidence

[Saved scenarios](scenarios.json) confirm the artificial task resume at $90AE with $07C8=3 reaches Ana text then completion. A separate demo shortcut shows credits. Final response logic ran with damaged room graphics. No natural ending or intact final encounter demonstrated.

## Release and README verification

The local title and North American license agree with [Nintendo Life's NES listing](https://www.nintendolife.com/games/nes/immortal), which places the North American release in November 1990 and identifies the game as action and adventure. The [NES manual](https://www.mikesrpgcenter.com/manuals/nes/The_Immortal.pdf) shows the change from dungeon exploration to a separate combat view in the encounter with the two goblins. The local demo also shows combat. The public description uses the US release year without assuming a cartridge revision.
