# Rollerblade Racer archive repair

The archive recipe could not reference quoted text introduced in the annotated assembly because the frozen source uses binary includes for those bytes. The first failure occurred in the course results dialogue.

Only 20 directives in game.asm changed. Lines 3247, 3260 and 3266 now spell dialogue characters as hexadecimal bytes. The 17 caption directives within lines 6653–6670 and 6733–6800 use the same spelling. Short comments identify the messages. The original source and prior verification records are retained locally under analysis/archive-repair-backups/.

I decoded the new operands and compared all 20 lines with the backup. I checked the score fields, control codes, leading character in the preceding directive, sprite text headers and terminators. The course counter advances before the results message that precedes the last event. Labels, prior comments, line references, review records and frozen inputs are unchanged.

The strict commentary audit rebuilt all 262,160 bytes identically, refreshed the reading copy and passed for 704 regions and 882 units. The source digest now begins with 7088e097. The prior game profile and document choices remain intact, with this report added to the final documents.

The [existing uncertainties](uncertainties.md) still apply. The authorized Manual Data byte at physical offset 121065 could be a spare return instruction or padding. This repair adds no reachability evidence.

The disposable archive probe restored the exact annotated source, reproduced the ROM byte for byte and confirmed editorial completion.
