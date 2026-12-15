# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 001 — M.U.S.C.L.E. Tag Team Match

Local English title, Mattel trademark, Bandai 1986 and Nintendo of America license suggest the US NES version. Exact revision unknown. [DragonLord893 FAQ](https://gamefaqs.gamespot.com/nes/587426-muscle-tag-team-match/faqs/29870) suggested the best-of-three format, 30-second rounds, Select toggle, B then A attack and solo-loss terminal. [Wackoid review](https://wackoid.com/game/tag-team-match-muscle-nes-review/) suggested A attack/tag, B jump and Start pause. These gameplay sources guided inputs only.

Confirmed Select toggles two players, Start enters roster, A accepts a fighter and the cursor advances. Two controllers can select together. The clock starts at 30, movement and B/A changed poses and health. No specific hit or tag success inferred. $8837 handles pause display. Win counters $0338/9 reach two to decide a match. Solo victory advances the displayed round and changes arenas, with normal, ice-colored and dark flashing-rope rings confirmed via state-assisted play. $84D8 increments an eight-bit round counter and after round three chooses from the same three rings. No dedicated boss, credits or final victory branch identified. Solo loss shows GAME OVER. See scenarios.json for tested routes and patches.

### Round 1 static finding

The solo roster code at TestRoundShortcut ($8943) checks B on controller one and A+B on controller two. With those held, a fresh Up on controller two increases the nonzero round and Down decreases it, rejecting wrap. StoreRoundOverride updates both the round and the number shown. This does not directly set the arena. Derived from the local listing, untested in play.

### Round 1 redirect confirmation

[Two-controller replay](redirect/r1-roster/result.md) confirmed the solo shortcut. Round 33 started with a 25-second clock and arena zero. The random team routine ran twice. No RAM edits.

### US release metadata

The [GameFAQs US release entry](https://gamefaqs.gamespot.com/nes/587426-muscle-tag-team-match/data) identifies Bandai's NES-MS-USA release in October 1986. The README follows its title punctuation, M.U.S.C.L.E.: Tag Team Match. [MobyGames](https://www.mobygames.com/game/11170/tag-team-match-muscle/) lists the tag line first and describes the two picks from eight wrestlers. The local roster and three ring types support the gameplay description. The catalog date does not establish a particular ROM revision.
