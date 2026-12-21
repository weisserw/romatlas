# Gameplay research

Initial research status was empty. Findings follow.

## Pass 1 · Karate Champ

The title and 1986 Data East USA notice in [first](../traces/first.ppm) suggest the US NES edition. Revision unknown. The [NES manual, moves and bonus scoring](https://www.thegameisafootarcade.com/wp-content/uploads/2017/02/Karate-Champ-Game-Manual.pdf#page=6) suggests directional attacks with A/B, a round kick with both, and knocking down incoming objects after a win. Tested movement, combat and bonus inputs in [scenarios](scenarios.json). Specific move outcomes depend on timing and facing. No independent confirmation of all bonus types.

Local evidence shows Select switches player count, Start begins, and the arena loader wraps indices >=10 to zero. The highest observed index 9 leads back through the bonus to stage 0 while difficulty remains capped. No distinct boss or credits branch identified. The comparison at $85EC suggests a possible ten-input secret, untested. Use the tested RAM shortcut instead for later arenas. See [investigation](investigation.md).

## US edition and README

[GameFAQs US release entry](https://gamefaqs.gamespot.com/nes/587377-karate-champ/data) and [NesCartDB](https://nescartdb.com/profile/view/630/karate-champ) corroborate the 1986 US NES release of Karate Champ. The manual above describes the two-point rule and the bonus challenge. The local win shortcut reached object play. These checks do not establish the cartridge revision.
