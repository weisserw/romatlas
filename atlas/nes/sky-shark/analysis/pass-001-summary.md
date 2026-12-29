
ROM classification: 100.00% (196624 / 196624 bytes classified; 0 bytes unknown).

|Physical group|Code|Other classified|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 0|5595|2597|0|
|PRG 1|79|8113|0|
|PRG 2|3960|4232|0|
|PRG 3|79|8113|0|
|PRG 4|424|7768|0|
|PRG 5|354|7838|0|
|PRG 6|3325|4867|0|
|PRG 7|611|7581|0|
|CHR 0 through 15, each 8 KiB|0|8192|0|
|Total|14427|182197|0|

[Internal map](state.json) and [checkpoint](../maps/pass-001.json) counted via [report1.py](report1.py). No unknown intervals. All 733 regions have structural evidence, 101 have explicit labels and comments. Structural pass complete subject to independent review. Readability and editorial audit remain open. [Scenarios](scenarios.json) recorded 2947 unique physical PRG instruction starts spanning 6329 bytes, including 3658 natural and 2671 additional bytes after RAM edits. Twelve distinct RAM PCs excluded. Detail capacity zero intentionally dropped filtered bank switch detail, no contextual aggregate drops. No incoming leads. [Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) byte identical, map.validate and checkpoint validate succeeded. [Assembly](../generated/pass-001/game.asm). ROM SHA-256 9c8cf95217d723b062204cad49940c05ab6ece604d941c46682b6e161cf51987. Map SHA-256 29f0ceb6f88386478e50e519ef56f93d7d8085d2438e32bf0846cefed5019729. [Toolkit report](toolkit-issues.md) has one documented missing feature for RAM views, no confirmed or suspected bugs, no blocker. Free disk 20 GiB, scratch 96 KiB. No deletions.
