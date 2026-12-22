# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 — The Last Ninja

Title and Beam/US credits in NTSC NES debugger. Revision unconfirmed. [NES manual](https://www.digitpress.com/library/manuals/nes/Last%20Ninja.pdf#page=11) suggests choosing Continue for passwords. [GameFAQs NES codes](https://gamefaqs.gamespot.com/nes/587401-the-last-ninja/cheats) suggests late password BG9G9F5FCFD950F and a difficult level select involving shurikens in the park. Neither specific recipe was required or tested. [Gameplay notes](https://takeontheneslibrary.com/finished/162-the-last-ninja/) suggest screen exits, puzzles, B kick and Select+B weapon cycle. These were experiment ideas only.

Local observations and replay in scenarios.json. Start skips displays. Down and Start led to code entry. New game reached Central Park, movement and attack inputs changed sprite poses. Music entry visible. Practical shortcut from $E504 confirmed in this image. Set RAM $307=0 and use controller TWO Select to mark a stage clear. Controller two A/B change room index at $47 per code, untested. Stage index $7C before initialization selects 0..5. Last area includes an opponent. Debug Select there sets the finish selector and yields a five-page ending loop ($E2A0), first two pages seen. This does not verify a normal boss defeat, inventory route or acquired password.

The [US cartridge record](https://nescartdb.com/profile/view/4567/the-last-ninja) lists a 1991 US release. The local PRG and CHR CRC32 values match NES-J7-0 exactly (91209041 and 38EED0F7).
