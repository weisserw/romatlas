# Gameplay research

The US service cartridge has no verified release year in the matching MAME record (19??). The README omits a date.

## Round 1 · Control Deck Test Cartridge

Coordinator identification by separate PRG and CHR SHA-1 matches to [MAME catalog](https://data.spludlow.co.uk/mame/software/nes/cdecktc), Nintendo World Class Service – Control Deck Test Cartridge (USA), also see [service background](https://www.nintendoplayer.com/feature/nintendo-world-class-service/). Catalog marks dumps suspect and lists horizontal mirroring, local iNES vertical. Revision and fidelity to service hardware unresolved. No external assumptions used to classify. English on-screen instructions, RAM tests and controller behavior corroborate diagnostic function.

Local NTSC run confirmed A advances, wait for RAM results, hold A+B together to advance controller test, right moves objects, then A cycles color patterns, grid, end and title. Select and Start together did not exit switch test on initial probe. No stage selector, bosses, passwords or credits indicated by the linear main routine. See [route](scenarios.json). No shortcut needed.
