# Gameplay research

Initial state at workspace creation — No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 001

NES Super Spike V'Ball, English title and Nintendo licensing, likely US. Exact regional revision unconfirmed. [Manual transcription](https://www.world-of-nintendo.com/manuals/nes/super_spike_v_ball.shtml) and [manual scan](https://www.digitpress.com/library/manuals/nes/Super%20Spike%20V%27Ball.pdf#page=5) suggest tournament modes, American and World Cup circuits, configurable points and sets, A for ball contact and repeated B during a jump for a super spike. Used these as control hypotheses. No external assets or ROM used.

[Local routes](scenarios.json) confirm Start through defaults, A to dismiss the map, court play, scoring variables and artificial later transitions. The special match identifies USSR. A/B and direction changes exercised play. No claim of a successful super spike or an unassisted tournament victory. No separate boss encounter identified. See [pass notes](d1/notes.md) for the final-match and staff-roll shortcuts. No password needed.

## README checks

The [GameFAQs US release record](https://gamefaqs.gamespot.com/nes/587668-super-spike-vball/data) lists Super Spike V'Ball for NES in 1990. Its [game overview](https://gamefaqs.gamespot.com/nes/587668-super-spike-vball) describes two-on-two play with the NES Four Score. [OpenRetro](https://openretro.org/game/b80d9eaf-ef46-4a32-b51b-8b054baa8f7b) corroborates the North American year and peripheral. This describes the published game. The local FourPlayerInput path supports a separate controller mode, but these tests did not exercise a physical adapter or establish the dump revision.
