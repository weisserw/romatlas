# Gameplay research

See [scenarios](scenarios.json) for replay details and later tests that supersede early attempts.

## Round 1 NES observations

The Software Toolworks title and copyright frames identify Mario’s Time Machine, 1993–94. The English menu and NTSC debugger are consistent with the NES guide. No revision-specific identification is claimed. [NES walkthrough and password list](https://gamefaqs.gamespot.com/nes/587439-marios-time-machine/faqs/67629) suggested Up at doors, A to jump, B to run, Start for the selected item and Select to cycle. It lists seven paired artifacts and a final quiz leading to Bowser. [NES walkthrough overview](https://strategywiki.org/wiki/Mario%27s_Time_Machine_%28NES%29/Walkthrough) corroborates the terminal door and newspaper. These are route hypotheses only.

[Scenarios](scenarios.json) reproduce the museum, door and jumping, Continue, timeline, early and late areas, Bowser and victory. At the orange door stop before pressing Up. Start and Select inside the arcade challenge did not open the timeline. The guide’s 5H?JVC was tested as six internal glyphs, not typed. Pair 8 $B030 supplies 32 codes, $B050 supplies the XOR masks. $B08B decodes three five-bit groups and checks the redundant half. $B0D7 sets 14 artifact flags at $35..42, then paired AND results populate $43..49. The patched password yielded all ones. Artificial scene loads confirm the boss, timeline and ending imagery but do not establish the guide’s natural route or quiz answers.

## Public title and release

[NesCartDB](https://nescartdb.com/profile/view/1149/marios-time-machine) identifies NES-TM-USA as Mario's Time Machine, released in June 1994. The [NES game reference](https://www.mariowiki.com/Mario%27s_Time_Machine_%28Nintendo_Entertainment_System%29) corroborates the US year and describes returning museum artifacts via the Timulator. The [local title screen](p1/menu.ppm.png) adds an exclamation mark to the logo. The README uses the catalog spelling. The release year refers to the published US NES game and does not identify a particular cartridge revision.

### Round 1 commentary — static route for a quiz test

SetUpMuseum combines all fourteen flags at $35..42 before setting $0458 and extending the camera to page 5. The pair 3 quiz entry is called from the scene $16 scroll-update path. It checks page 5 or later, X at least $3C, Y $CE and nonzero $0458. PrepareQuiz waits for an aligned camera, samples three distinct indices and stores them at $5A..5C. CheckAnswer compares the selected row with byte $8171 plus the current question index in pair 3. A miss stores that index as the date. These are static findings, not a completed runtime visit. See C1-quiz.

### Round 2 commentary — edited-state results

The [redirect runs](redirect/r1/handoff.txt) confirmed the museum quiz after editing progress and position. Three correct answers restored control, then Up at the final door entered the arena. A miss on question 1 led to scene $1C. A staged third boss hit led to the rescue and You Win. Advancing the victory timer displayed staff credits. A separate scene $12 test credited the egg and showed the newspaper and password. Start on the timeline with date 13 loaded $34. See [scenarios](scenarios.json) for exact edits, inputs and limitations.
