# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1

The title in fast10 identifies Ikari III The Rescue, SNK Corp of America, 1990. Coordinator CRC comparison matches [NES-3D-USA](https://nescartdb.com/profile/view/1228/ikari-warriors-iii-the-rescue). [Cheats guide](https://cah4e3.shedevr.org.ru/cheatsbase_i.php) suggests Up+Right+A can bring a player in and KISS indicates warm reset. The combination occurs in battle, but the route does not isolate continue behavior. Reset compares four bytes at C260 and saves them at 0180. No verified password or stage-select input. Earlier Ikari codes on that page concern other titles.

See scenarios.json for exact frame budgets. Start from the 1 player selection, use Up and attack buttons through tank fire into on-foot enemy encounters. The menu also lists 2 players. Start presses during intro did not immediately bypass all scenes. Stage initializer at C2C0 with $D6 zero handles index $50 (0 through 5). Re-enter from the open jungle before enemies via $35=1. Paired characters in some artificial scenes do not establish normal two-player behavior. Final runway and post-stage helicopter/news sequence confirmed by RAM shortcuts only. No boss defeat, bonus route, or complete credits playback claimed.

The 1990 title copyright predates the February 1991 US NES release listed by [GameFAQs](https://gamefaqs.gamespot.com/nes/587349-ikari-iii-the-rescue/data) and NesCartDB. Physical PRG and CHR CRC32 values 12F405CF and 24E6BE19 match the US board. The [NES walkthrough](https://gamefaqs.gamespot.com/nes/587349-ikari-iii-the-rescue/faqs/21866) describes the tank loss, melee controls and bosses. These are route hints where untested.

## Round 1 redirect correction

Legacy requests were neutral and early combat was a demo. Supersede claims of player-controlled action on those routes. Use port=1 and the full buttons array. With that correction Start during scene 1 and again at title entered one-player gameplay. Stage initializer shortcuts need $DE=0 to avoid demo. [Routes](scenarios.json) and [boss and credit evidence](redirect/r1/review.md) record artificial progression and limits.
