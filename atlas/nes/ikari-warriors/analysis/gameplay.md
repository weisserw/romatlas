# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1, Ikari Warriors US NES

See [cartridge identification and manual](release.md). [GameFAQs NES cheats](https://gamefaqs.gamespot.com/nes/587347-ikari-warriors/cheats) suggests a 32-input sequence before demo and A/B area selection during landing. Its masks agree with C5CD, but C526 checks the sequence at the menu and D000 actually offers the selector after the plane scene. D048/D056 cycle 06FC modulo four and Start confirms. Instead of claiming natural code entry we set 66 to 20 hex from the unmodified plane snapshot. Select cycles player count at C4E6. Start skipped part of the introduction and confirmed single player. Tested directional input, B and A during combat. ABBA continue and second-player entry from GameFAQs and manual tank/refueling directions remain untested.

[Routes](scenarios.json) show all four areas, a shortcut to the final fort and a separate shortcut from Area 4 to the ending. Stage index 06FC changes map banks and scroll start, so use the selection screen before changing it. For late spawns, D6CD indexes six bytes per record with 9A/9B. Use scroll 72/73 and record index together. The fourth list at physical 968C has twin type 76 units at indices 306/307 and type 72 at 308. The boss experiment demonstrates placement, not a successful fight. The ending route independently uses the FF victory value written by object routine B262 (PRG 8/9), then reduces task 04's sleep at 18/19. D382 and D3D5 distinguish final area and negative victory. D41A queues the message. [PPU dump](p1/endingRows.json) matches all eleven 27-byte lines at 2803 plus 40 hex per row. The captured frame was black, so actual visibility remains unconfirmed.

## Redirect r1-tail

[Local tests](redirect/r1-tail/handoff.md) confirmed vehicle entry and movement via an injected type 32 at player position and the visible ending via a scroll shadow edit. See [recipes](scenarios.json). Unedited reachability and natural presentation remain unconfirmed.
