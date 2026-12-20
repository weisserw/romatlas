# Round 3 commentary

Compared pass-003 map and state with the [previous frozen inputs](../analysis/round-2/commentary/). Both changed. The generated assembly changed only at physical 0x1A0DB. Checked range, kind, identity and evidence for carried records, updated all source positions and reviewed the new static exit and both unknown notes. TurningActorIdleReturn explains slot recovery. The adjacent retirement block explains how RetireFightActor clears three additional fields through its accumulator result. [Outstanding meanings](uncertainties.md) include selectors and packed fields.

Reviewed all 1,146 records spanning 262,160 bytes with 793 distinct units across 1,518 unit records. All 40,306 code bytes have unit coverage and all 370 distinct direct call targets have named units. Checked source definitions for address suffixes. Add16 denotes addition of sixteen. No readability ranges deferred. Initial review preceded the final editorial check below.

[Fresh verification](verification.json) was byte-identical to fc9a9d84147840282842105777a15a9be540c6343098b3a92700320c2ad6c791 and reading-after.asm was refreshed.

## Final editorial acceptance

[Editorial review](editorial-audit.md) corrected the encounter and rider boundaries, named the three attack phases and split the nine handler words by consumer. [Audit](audit.json) passed all 1,146 entries and 1,526 unit records for 801 distinct names. Fresh [verification](verification.json) was byte-identical and [reading copy](reading-after.asm) refreshed. Two unknown bytes remain.
