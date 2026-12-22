# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 — The Legend of Kage

English NES, likely North American (title text Nintendo of America, 1986 Taito, Kage and Kiri rescue text). Exact revision unverified. [StrategyWiki walkthrough](https://strategywiki.org/wiki/The_Legend_of_Kage/Walkthrough) describes forest monks, ten ninja kills, wall climb, castle stairs, rescue and NES butterfly prerequisite for boss damage. Treat as route hypotheses, including counts. No external assets used.

[Scenarios](scenarios.json) use port 1 whole button arrays, Start at title then Start again to enter play. $A3F7 reads inputs, $810B toggles player count on Select, $8193 toggles pause on Start. Up plus horizontal movement and alternating A/B yielded forest jumps and attacks. Natural play established through forest only. For later mechanics use the artificial branches recorded in scenarios. $2C high bits select forest, moat, wall and interior, low bits track successive rounds. $817A handles $D1 completion, $81C2 tests $32 to choose advancement. Branches 0/64/128 show distinct water, wall and interior scenery and moving player. Branches 192/193 converge on low value 1 because $C1 + $40 normally wraps to 1 and $C0 + $40 first wraps to 0 then increments. Do not infer legal transitions from these edits.

Boss transition tests from castle showed that $D3=$E0 alone or paired with low $2C did not enter the intended transition. $C2=3 missed the sign gate at $8928. $C2=$83 and $D3=$E0 invoked $9EC0 and advanced $32 to 7. Moving $2E below 13 then triggered $A07C/$A087, $32=$80 and $33=6 falling to 5 during play. This exercises boss mode logic, though scrolling/background context was artificial and the complete encounter is unverified. For the final rescue, branch2_1 increments low stage 2 to 3 and waits at $8211. Set $54=$F0 there as in epilogue1. $8248 was sampled and the framebuffer showed the epilogue at frame 1580. PPU $2046 and $2085 contained the Kage success and princess rescue lines. No claim of a natural win.

### Release and follow-up

[NesCartDB](https://nescartdb.com/profile/view/1328/the-legend-of-kage) and [GameFAQs release records](https://gamefaqs.gamespot.com/nes/587407-the-legend-of-kage/data) place the US NES release in August 1987. The [NES walkthrough](https://gamefaqs.gamespot.com/nes/587407-the-legend-of-kage/faqs/48870) describes high jumps and sword defense against throwing stars. These sources support the public description. The [redirect test](redirect/r1/notes.md) reached the boss after a sword attack at the castle door using artificial positioning. The r1-door entry in [scenarios](scenarios.json) preserves the input and patch sequence.
