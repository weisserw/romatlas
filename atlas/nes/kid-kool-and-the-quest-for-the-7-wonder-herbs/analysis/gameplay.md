# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## R1 identification and routes

Kid Kool and the Quest for the Seven Wonder Herbs. Title frame traces/frames/natural.png gives Vic Tokai 1988 copyright, distinct from March 1990 US release per coordinator's records https://arcade.vastheman.com/minimaws/softwarelist/nes/kidkool and https://nescartdb.com/profile/view/392/kid-kool-and-the-quest-for-the-seven-wonder-herbs . English, likely USA NES, exact retail revision unresolved. Internal signature $FFE8 and build stamp support identity.

https://gamefaqs.gamespot.com/nes/587382-kid-kool-and-the-quest-for-the-seven-wonder-herbs/faqs/56438 suggests momentum jumps, throwing a companion, extra lives, time changes, continues, boss stomp encounters and elapsed-time endings. US manual lead from coordinator https://www.digitpress.com/library/manuals/nes/Kid%20Kool%20and%20the%20Quest%20for%20the%20Seven%20Wonder%20Herbs.pdf for water skips. No external shortcut needed. Confirmed locally via scenarios.json that Start skips introduction then starts play, right+B/A produces movement and jumps. Artificial stages show 3-1, 4-3, 7-3, first boss and fast ending. Timing table $9E62 in bank 2 supports alternative endings. Continue, water, other rewards and throwing remain unconfirmed. Stage picker loop $9F29 polls $C9 and changes $0F, entry trigger unresolved.

R1 redirect. Assisted story entries 12 and 4 reached credits and playable bonus wheel. See scenarios.json and redirect/r1a/handoff.md. Forced lives route unstable after display. No additional external research needed.
