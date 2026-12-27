# First commentary pass

Prepared from pass-001 after matching the current checkpoint. The baseline and the first complete edit both rebuilt byte-identically. The first edit's assembly initially exposed duplicate labels in drag scaling and decimal formatting. Both were resolved before the first full comparison, with assembly SHA-256 7145e28fc881b24749825877a36a079748ed1993c6171aaf2373eb6dff9c2874.

Reviewed all physical file ranges [0,262160) in this order, using 16 KiB pair numbers.

* Header and pairs 0–9 [0,163856) include the screen, sprite and dialogue directories, password comparison and editor, party initialization, mixed numeric pools and reset copies.
* Pairs 10–13 [163856,229392) include movement and mirrored poses in duels, audio register and envelope handling, battle teams and packed walls. The copied window fragment remains data.
* Pair 14 [229392,245776) includes title codes, contacts, actor streams, flag-controlled triggers, wedding loop, inventory, window composition and combat transitions.
* Pair 15 [245776,262160) includes NMI and mapper gating, stream decoding, actor slots, fixed-point motion, scrolling and nametable queues, dialogue tokens and three command interpreters.

The final pass separated overlapping RAM roles by caller, identified adjacent trigger lists, clarified clip paths and transfer lengths, and checked all 1,055 region locations and 1,650 unit records against game.asm. Units split at changes of evidence. All 889 code regions have complete unit spans. All 153 data and five text regions have source notes. Eight one-byte unknowns have individual notes. No classified readability range deferred.

Fresh commentary verify passed byte-identically on game.asm SHA-256 27df3bd4f20549fdeb63f3bfebd1507459de1f90edaa49961707cb33c2239580. The original SHA-256 remains 9f60c594b5f08b9b1262b53c86d509a16052582ee5af0392a022c98340a9197c. Reading copy refreshed. See [uncertainties](uncertainties.md) for remaining questions. Final editorial audit remains pending.
