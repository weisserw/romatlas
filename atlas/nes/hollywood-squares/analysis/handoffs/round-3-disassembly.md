# Handoff: round 3 disassembly (complete; 0 bytes unknown, 3 by fallback)

Input pass-003, output pass-004 (verified, byte-identical). Map sha256 732b9ca9d8ecd356767e4cb0fe75faeac7bf87f1578b9cb620386c4c9350a11d.

- Evidence-backed: 131085 / 131088 bytes.
- User-authorized fallback: 3 bytes, file offset 115292 (bank 7 $C24C-$C24E), region id 1106, Data, Manual, confidence 0.3, no label, meaning unknown.
- Total: 131088 / 131088, 0 unknown.

The fallback is not proven classification. The bytes decode as JMP $5800 and fit exactly between NewGame and NameEntryInit; code was judged more likely but unproven, and no reader or caller is known. R1-L1 is closed but structurally unresolved. Commentary must not give the bytes a meaning or call them proven data.

The other 1105 regions are unchanged (analysis/round-3/map-diff.txt).

Next is commentary. commentary/ is untouched and still based on pass-003.

Cautions:
- analysis/tools/annotate.py does not know about the fallback. Rerunning it would recreate the pass-003 map and lose region 1106. The fallback was applied with analysis/round-3/apply_fallback.py.
- 488 comments in maps/current.json quote ROM text. maps/pass-004-portable.json has them cleared and is the ROM-free file to share. The archive command is documented to ship maps/current.json and analysis/state.json, so resolve this before archiving or publishing.

Disposable files from this pass are scratch/r3*.
