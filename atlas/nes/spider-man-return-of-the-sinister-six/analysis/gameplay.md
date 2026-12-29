# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1

Spider-Man Return of the Sinister Six, English NES title and 1992 copyright. Region and revision uncertain. [Scanned manual](https://www.retrogames.cz/manualy/NES/NintendoNESSpider-Man-ReturnoftheSinisterSix.pdf#page=4) suggests horizontal movement, pause/resume via Start or Select and one Continue via Up/Down and A. [Guide snippet](https://gamefaqs.gamespot.com/nes/563459-spider-man-return-of-the-sinister-six/faqs/18615) also suggests boss encounters and restricted continuing. Full guide could not be opened. No external shortcut used. Start advanced local title, plot and stage card. Right plus A/B windows produced airborne movement, scrolling and encounters. Individual attack effects and Continue not isolated.

See [recipes](scenarios.json) and local captures. Card snapshot B precedes gameplay initialization. RAM $0426 changes stage resources, with stage groups 0–2 (street, power plant), 3–4 (crates, cave), 5–9 (laboratory, darkness and gallery), 10–11 (rooftops and crane), 12–13 (forest and cave), 14–15 (street and final chamber). $D9=1 with $E0=0 in stage 15 triggers victory. Directly setting stage 16 before card dismissal bypasses the intended transition. These are debugger observations, with no claim of legal traversal.

[GameFAQs US release record](https://gamefaqs.gamespot.com/nes/563459-spider-man-return-of-the-sinister-six/data) lists Spider-Man: Return of the Sinister Six, NES-RX-USA, LJN, October 1992. [MobyGames NES screenshots and captions](https://www.mobygames.com/game/22518/spider-man-return-of-the-sinister-six/screenshots/) document the swinging mechanic and boss progression. The published release record does not identify the revision of this image.
