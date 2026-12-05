# Dr. Chaos familiarization — round 1

ROM title confirmed locally from startup framebuffer: Dr. Chaos, 1988 FCI/Pony Canyon. External control/route descriptions are hypotheses until checked against this image.

Sources consulted 2026-12-05:
- [Transcribed NES manual](https://www.world-of-nintendo.com/manuals/nes/dr_chaos.shtml): Start opens New Game/Continue; A/B confirms. Hallway/warp: A jump, B attack, Select weapon, up door/stairs. Room: move hand with pad, hold B+up/down to select command, A applies it. Start then A/B displays password. Ten laser pieces and equipment precede final boss.
- [D. Andersen NES guide, 1999](https://gamefaqs.gamespot.com/nes/578434-dr-chaos/faqs/2987): first zone can be entered without sensor using Go on its open north window. Other zones require sensor; eleven zones total. Route/boss particulars remain untested; guide can differ in ordering from physical zone selectors.

Initial confirmation: startup title graphics and effective mapper banks. Early Start presses during splash ignored. Do not confuse splash with the eventual menu. Main engine/reset disassembly and live state investigation underway; later-game/ending route not yet established.

Round 1 confirmations: Start opens menu after splash; A confirms New Game after the menu settles. Corridor left movement needs a jump at the entrance step, and up at an aligned ground-floor door enters room7. Room hand movement and B+down/A command selection confirmed. Natural Start, release, A produces a password screen (`round01-password.ppm.png`).

Artificial source-backed initialization visited warp selectors0/3/6/10 (physical selector order is not the guide's recommended order). Selector3 includes a green cave/water route and small blue worm boss; selector10 final arena shows orange boss and restored-laser inventory after item flags. Final damage/death/ending not confirmed: even one-hit counters and laser-phase setup did not produce an accepted lethal hit in the bounded test. See scenarios.json for exact local patches, releases, budgets, captures and snapshots. Untested later selectors/ending are explicitly recorded; no natural warp route or whole-game behavior claim follows.


Round 2 reuse correction: the earlier paragraph describes the round1 disassembly frontier. Subsequent redirect independently observed artificial completion interlude, credits and The end via supported completion/frame/writer contracts, and ordinary Open/Go after artificial room4 initialization. Exact routes, failed attempts and limitations remain in analysis/redirect-round01-handoff.md and scenarios.json. Natural lethal combat and natural corridor-to-room4 remain unverified. This disassembly pass reused those successful routes without further gameplay replay.
