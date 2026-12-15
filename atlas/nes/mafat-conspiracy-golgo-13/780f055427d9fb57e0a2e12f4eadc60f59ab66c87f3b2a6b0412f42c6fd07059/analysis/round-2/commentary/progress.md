# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 • pass-001 • current-source review complete

Reviewed the entire [assembly](source/game.asm) and [739-entry physical inventory](review.json), including all 733 classified entries and six explained gaps. The 1,230 unit records preserve source locations and code bank contexts. The listing has 1,819 labels and 506 definitions. Named every direct call, jump and branch destination and replaced hardware, RAM, indexed ROM bases and known field and command constants. Some values remain numeric where their interpretation is local or uncertain. The original data assets remain local.

The paired PRG wrappers distinguish shared CPU addresses. The listing traces nested class and phase tables, scene interpreter yields, three-axis movement, terrain and impact tests, audio ownership, the PPU queue and split timing. Notes explain shared scratch and mode-specific storage aliases. The structural map is unchanged. The six unknown intervals and interpretation limits are in [uncertainties](uncertainties.md). No current-source range is deferred. Final editorial audit remains pending.

Fresh [verification](verification.json) rebuilt all 262,160 bytes identically. ROM SHA-256 was 780f055427d9fb57e0a2e12f4eadc60f59ab66c87f3b2a6b0412f42c6fd07059. [Reading copy](reading-after.asm) refreshed after verification. The editing helpers in ../analysis/r1 are specific to the frozen pass-001 and must not be replayed over a later source. No additional toolkit issue arose.
