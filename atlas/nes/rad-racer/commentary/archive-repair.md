# Rad Racer archive repair

The archive recipe could not reference the quoted pause message in the generated baseline. All fourteen ScreenMessages records used the same unsupported string spelling. In commentary/source/game.asm lines 4914–4927, each string now uses hexadecimal tile codes with a brief description on the same line. The local pre-edit copy is in analysis/archive-repair-backups/game.asm.

I compared every record with the original text and the ROM at file offsets $1DB45–$1DC16 inclusive. The 210 bytes retain the coordinates, twelve cells including padding, and terminators. I checked the pointer stride, the separate RAM high-score pointer and the NASIR signature read by InitHud. The label and review locations are unchanged. No other assembly lines changed.

The strict commentary audit rebuilt all 131088 bytes identically and passed for 457 regions and 548 unit records. The repair leaves the frozen baseline, classification and review credit intact. Pass 003 still has 131086 evidence-backed bytes. The two Manual assignments at $1C250 and $1C30A remain ambiguous between spare returns and spacing. The archive test covers source restoration and rebuilding, without resolving those questions or establishing hardware compatibility.

The disposable rad-racer probe passed. It restored the exact edited source tree, rebuilt a byte-identical ROM and reported editorial completion.
