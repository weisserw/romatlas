# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 handoff · pass-001

Reviewed all 733 scaffold regions over [0,196624) and 908 routine or structure records including splits at evidence boundaries. No deferred readability ranges. The baseline has zero unknown bytes. Two likely inline data tables remain under provisional code views pending [redirect](uncertainties.md). No phase-one map edits. Editorial audit remains pending.

[Local source](source/game.asm) names the five audio voices, player and projectile fields, sprite layouts, terrain lookups, interrupt paths and switchable services. Nineteen overlapping BIT operands now show both entry paths. The pad read template at line 991 is patched at checkpoint setup near line 7895. Biased RTS tables and the bank records use symbolic targets where supported. Retained local binary spans have role and format notes. [Review](review.json) carries physical ranges, source lines and the phase-one views. The analysis helpers edit1.py, names1, audio1.py, voices1, table1 and render1.py were used only against this pass. Do not replay the writer over a later baseline or edited source.

Final [verification](verification.json) rebuilt byte-identically, ROM SHA-256 9c8cf95217d723b062204cad49940c05ab6ece604d941c46682b6e161cf51987 and game.asm SHA-256 0425e836e742ec6344004a569591273f373fc1a7145c2152d70fd605347283ba. Refreshed [reading copy](reading-after.asm) afterward. No new toolkit issue.
