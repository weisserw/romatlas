# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 001
Last Action Hero, title and copyright in traces/intro.ppm. Headerless CRC32 E7DA8A04 matches NES-LA-USA, October 1993 per coordinator comparison with https://nescartdb.com/profile/view/1051/last-action-hero . No independent revision assumption. https://gamefaqs.gamespot.com/nes/587400-last-action-hero/reviews/165515 describes a single-player brawler with driving sections, bosses and no level-select cheat. Used that to prioritize traffic and rooftop probes. Do not infer availability of codes, exact vehicle control or stage order from this review alone.
Tested locally with full controller arrays. Wait through first title loop until RAM $62 permits Start ($10), then press Start during logo. After the opening message allow its timed gate, press Start again, release to avoid pausing. Right with A and B traversed the street, including a jump and enemies. Snapshot routes and selector probes in scenarios.json. $66 indexes scene chains via $E2F7. $0B showed a victory message. Natural completion, final boss defeat, other terminal sequences and exact player attack mapping unverified.

## Round 2 and release metadata

The [US cartridge record](https://nescartdb.com/profile/view/1051/last-action-hero) matches the combined checksum and identifies the 1993 US NES release. [MobyGames' NES entry](https://www.mobygames.com/game/64267/last-action-hero/) describes Jack Slater jumping over opponents or fighting them and punching through doors. The door mechanic in the description is sourced externally. Local combat and traversal evidence is in [scenarios](scenarios.json).

All eleven playable selectors were sampled across the two rounds. Scripted late callbacks do not prove defeat of the corresponding enemies. The [second redirect](redirect002.md) traced both artificial terminal chains to the same credits image. This supersedes the earlier open question about additional terminal screens. Natural completion is unverified.
