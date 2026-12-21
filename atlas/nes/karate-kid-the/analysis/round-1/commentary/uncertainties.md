# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

### Round 1 findings for redirect

* $9BCF–9BDD (PRG slot 0) is five page, low X, Y triples. Split immediates at CheckFirstPickup through TryFirstStormObject pass each base to ProjectTrigger. Recheck this bounded chain if refining the generic evidence.
* CHR banks contain both planar art and embedded data. FindScene reads little-endian directory entries from PPU $0E50 in bank zero, with high pointer bits selecting scene list and tile string banks. ShowEnding also reads a fixed 144-byte block. A bounded walk of known scene IDs through the banked pointers can distinguish packet extents if refining the broad Image annotation. No ambiguity about non-CPU storage.
* $8D07–09 has no evident direct reference or split pointer. FF 10 10 sits between independent routines. Contents alone do not establish a format.
* PRG slot 1 $B3F2–B42C (file $3402–343C) contains apparent repeated code fragments before UpdateFlyCatch, including a dispatcher resembling the live one but with shifted call destinations. Compare byte runs against $B42D–B461 and decode the embedded calls under fixed PRG. Distinguish retained fragments from runnable alternate entry contracts. This is the strongest classification check.

Round 1 follow-up on CHR: [directory walk](../analysis/com1/scenes.py) checked all 48 directory entries. The first 47 point to terminated lists. The final entry selects ending poses. The directory, lists, unique strips and pose bytes cover 185 disjoint ranges totaling 2981 bytes. All packet destination high bytes fall in $20–2F. Source labels preserve the locations. Assess the broad Image role against these results if finer structural annotations are appropriate. This walk does not prove each scene is naturally selected or exclude dual graphics use. Individual sound effects, unused-looking adjacent constants and some actor pose identities remain uncertain.
