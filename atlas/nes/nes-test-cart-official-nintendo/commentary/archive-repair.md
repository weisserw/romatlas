# Archive repair

The archive recipe could not reference the quoted OK and NG strings in the generated baseline. After saving the original game.asm in analysis/archive-repair-backups/, I changed only the two string operands on lines 1653 and 1655 to hexadecimal tile values. All labels, comments and line references remain intact.

I checked region 71 at physical offsets 3428–3433 against the ROM, the preceding pointer table and both alternate queue writers. Each record still describes one row of two tiles. The pointers select OK first and NG second. Natural entry into these writers remains unconfirmed.

The strict commentary audit passed for 208 regions and 266 unit records. It refreshed the reading copy and verified a byte-identical rebuild of all 40,976 bytes. The repair leaves the baseline, classification, review credit and prior findings unchanged.

The existing game profile remains undated because the matching US catalog entry gives no definite year. The disposable archive probe validated the map and store, restored the exact source tree and rebuilt the ROM byte for byte. It reported full editorial completion. It does not use the profile to generate the public NES README.
