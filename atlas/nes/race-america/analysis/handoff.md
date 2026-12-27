# Alex DeMeo's Race America

### Round 3 · disassembly · pass-003 · complete under the batch exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Evidence-backed classification remains 262,158 bytes (38,484 code and 223,674 data). The user authorized generic Data with unknown meaning for the exact residual batch up to ten bytes. Both [prior state](d3/state-pass-002.json) and [pass-002 map](../maps/pass-002.json) had exactly `[[4388,1],[98508,1]]` in physical offset and length including the header. [map.annotate](d3/apply.py) added two unlabeled Manual regions with confidence 0.0. All 1,143 prior region records are unchanged. The map now has 1,145 regions and 223,676 total data bytes including both exceptions.

| Lead | File range inclusive | CPU alias and effective PRG banks | Manual ID |
|---|---|---|---|
| text-extra-return | $1124–$1124 | $9114 [0,1,14,15] | 1144 |
| effect-extra-return | $180CC–$180CC | $80BC [12,13,14,15] | 1145 |

Both $60 values remain ambiguous between RTS and an isolated literal. The [prior review](redirect/r2-boundaries/review.md) found no matching callback slot at the text boundary and excluded the earlier byte from the effect vector index range. The [lead decisions](leads.json) stand. No new research, gameplay, patches or reachability claims. Code provenance remains 20,109 observed bytes including assisted scenarios and 18,375 static bytes.

State validation passed before edits, after annotation and after save and reload. [Export](../maps/current.json), state and [checkpoint map](../maps/pass-003.json) match. Portable map validation and the [fresh rebuild](pass-003-verification.json) passed byte for byte. ROM SHA-256 `210ebd9ddf4134926301ebf539ee20abc805255cd681747f3f73abfe831e2dd3`. [NES-001](toolkit-issues.md) remains nonblocking. [Prior handoff](handoff-pass-002.md) preserved. The final review below covers both changes.

[Per-bank counts](progress.md) · [Gameplay milestones](scenarios.json) · [Toolkit report](toolkit-issues.md)

## Terminal handoff · pass-003

Map coverage is complete under the authorized exception. Structural proof remains unresolved for both Manual bytes. No ready leads remain after [redirect closure](progress.md). The [previous handoff](handoff-pass-002.md) retains the five accepted leads and the reasoning behind both rejected return hypotheses.

The [strict audit](../commentary/audit.json) passed for 1,145 regions and 1,713 units. The [annotated assembly](../commentary/source/game.asm) rebuilt byte for byte. Its [reading copy](../commentary/reading-after.asm) matches the source. See [editorial findings](../commentary/editorial-audit.md) and [remaining uncertainties](../commentary/uncertainties.md). Both the state and portable map passed independent validation. No archive, cleanup or publication performed.

The [US licensed game listing](https://www.thelegendofnes.com/licensed-games/a-licensed-games) and [cartridge catalog](https://www.arcade-history.com/game/54885/) confirm the title and 1992 US NES release. The nine legs in [gameplay notes](gameplay.md) and the result-dependent rank change in InitOpponentGrid support the retained game description.
