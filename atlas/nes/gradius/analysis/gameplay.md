# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 • Gradius NES, probable USA

The local title shows Konami 1986 and Nintendo of America, with NC810 1,0 860917 before reset. Exact retail revision unverified. [NES-GR-USA manual](https://www.thegameisafootarcade.com/wp-content/uploads/2017/02/Gradius-Game-Manual.pdf) suggests directional flight, A to fire and B to buy a highlighted power. [NES secrets](https://strategywiki.org/wiki/Gradius/Secrets) suggests pausing to activate upgrades and a limited continue. [NES stage overview](https://nestalgiacast.com/episodes/035-gradius/) suggests seven stages and fast boss kills as a warp hypothesis. No warp or continue verified.

Local tests in [scenarios.json](scenarios.json) confirm Start to interrupt attract, Start again to launch, Select for two players, movement/fire, pause and the $9793 input sequence Up Up Down Down Left Right Left Right B A with releases. Unpausing produced two Options, missiles and shield. The $9789 continue candidate and manual purchases remain untested. Starting from start.snap, set RAM $26 to stage minus one and $24 to checkpoint page, then $1B=0 for player zero. $9B3E initializes dependent state. Stages 1–7, Big Core, final brain, departure, message and loop reset are documented separately. Stage 5 at page 8 produced open space without a distinctive encounter. Last-life bookkeeping was observed without confirming a game-over banner. The assisted visits do not demonstrate normal completion.

### Public title and release

[GameFAQs US release record](https://gamefaqs.gamespot.com/nes/587317-gradius/data) and [NES cartridge record](https://nescartdb.com/profile/view/257/gradius) agree on Gradius, December 1986 for the US NES. The [NES gameplay description](https://thegamesdb.net/game.php?id=1297) describes the selectable power meter. This release date is independent of the ROM copyright notice.

### Redirect 1 • assisted continue and segment wave

From loss.snap, release, then Down Up B A B A B A B A, two frames per press and release. RAM $33 rose to ten. Clearing pulse ticks $B0 and timer $4C alone failed because an active request decremented zero to FF. Also clearing request $B2 allowed the restore branch, three lives and renewed play. The sequence is confirmed in this assisted state. No trial of the full normal wait. Stage index 4 at checkpoint page 12 reached $82, then $68=$27 triggered the segment wave on the next eligible frame. See [routes](scenarios.json) and [review](redirect/001-returns/review.md).
