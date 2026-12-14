# Round 1 commentary handoff

Current-source readability complete over pass-001; redirect may proceed. Whole-ROM classification and final editorial acceptance remain incomplete. No map/state structural change: classified120527, unknown76097, code13723. Map SHA826fd34f045baec1b44b4ea8926311a9dca5c582d1e3652f9f7d50dfa3932230.

Read all 182 code spans/6,573 instructions (physical $00013-$1FFB3 with gaps), all20 data blocks, CHR image and195 unknown intervals. Added hand-authored mechanics, 881 entry/branch labels (including intra-region loops), RAM/field/register constants and honest uncertainty notes. Shared state uses mode-specific UI/gameplay overlays. review.json retains all5704 scaffold entries with reviewed credit and182 meaningful units. No deferred readability ranges; editorial_audit stays pending. Authoritative buildable source is commentary/source; reading-after.asm is refreshed. Frozen before/baseline untouched.

Fresh verify passed byte-identical after final edits: commentary/verification.json. ROM SHAe52d6b82d09318b47688e49f1149f12e83de9ee20d60dd5a8c317541d23e0435. game.asm SHA72bd8a4ca705e77e4625f277bc703db8706152d6db5d2306a96f28bbb0d8e815; symbols.inc SHAdfdc87e1f0bc4e228d9a4b4c2ab6c274890d9ecfebed9cbfc62b02f255aaa262. Input unchanged; local assets remain local.

Redirect questions, with bounded checks:

1. L001: loader contract. Physical $1CA5C-$1CB22 initializes player placement/flags/camera from loader coordinates, while $04296-$043B0 starts inside background/HUD construction. Inspect transition gaps $0018B-$001DE and $1C65E-$1C7C9 in effective contexts [0,2,14,15]/[1,2,14,15], establish actual reload entry and patch stage before it. Existing stage-only patch after loading cannot prove progression. See source InitializePlayerStagePositions/BuildStageBackgroundAndHud and earlier disassembly handoff.
2. L002: password unpacker $06A5E-$06B0C performs XOR/shift/checksum and field validation; extractor $06B2D-$06B3C consumes bits. Bound raw stage-remap/inventory tables by their consumers and inspect failure gaps. UI table roles are already proven. See ValidateAndUnpackPassword and uncertainties.md.
3. Effective context restoration: NMI/audio wrappers read ROM identity bytes at CPU $8002/$A002 before mapping banks; they are not MMC3 readback. Prefix bytes are recorded locally in commentary-bank-identities.json; zero-only banks lack that convention. CPU $8679 is RTS, $867A is real CHR helper entry. Preserve those distinct contracts.
4. L003 remains substantive: unknown PRG complement, indirect dispatch tables, audio command bodies and stage loader gaps. Numeric calls into unknown source are retained; legal decoding/pointers/adjacency do not prove code. RAM $25 reader origin is directly established by its explicit ten-byte fixed-ROM copy; this does not establish other RAM execution origins. No whole-gap data fallback.

No final audit, archive, publishing, deletion or toolkit edits. Full readable listing does not imply full game/hardware compatibility or whole-ROM classification.
