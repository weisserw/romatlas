# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 handoff — pass-001a

Completed current-source readability for all 393,200 classified bytes and added boundary notes for the eleven unknown ranges totaling 32 bytes. The initial pending status above is superseded. Review records cover all 2,996 scaffold entries with 1,482 unit records including code continuations. Final editorial acceptance remains pending. No phase-1 edits or portable export.

The [source](source/game.asm) and [symbols](source/names.inc) describe the interpreted and native calling conventions, hardware and RAM, switch cases, dispatch tables, record handling, hex-grid movement, banked save transfers, sound streams, video work, data banks and tiles. Decoded 48,748 operations across 866 script entries, spanning 96,790 bytes of interpreted operations and operands. Names use inferred services, literal references, register effects and control flow. Where the game meaning is unclear the source describes the operations and leaves unsupported operands numeric. The source keeps opaque assets local.

The [redirect notes](uncertainties.md) identify the possible native island in bank 1 and the outstanding prefix and handler questions. No classified range was deferred. See analysis/cominspect.py and comvm.py for the static walk. The other analysis/com* helpers and recom.sh are round-specific editing history, not a regeneration procedure. Preserve the edited source in future rounds.

Fresh commentary.py verify returned byte_identical true, SHA-256 148c5a3c33f075410496ed7e838e4def64592cbc01da7614876af9173450ff68. See [verification](verification.json) and the refreshed [reading copy](reading-after.asm). Checked source location bounds and scaffold byte totals. No final audit run.

### Round 1 resumed readability review

The first handoff left generic branch and script summaries. Revisited all 866 scripts using block-local expression tracking and removed the generic backward-transfer and zero-test explanations. Added 2,927 branch conditions and 4,095 call argument notes, selector keys, record and stack expressions, shared RAM aliases and native loop names. Examples include [AdvanceMonth](source/game.asm#L219), [CheckUnification](source/game.asm#L97101) and [WaitForVblankStart](source/game.asm#L101129). Updated review names, summaries and line references. The redirect notes now include the static unification route and three additional banked calls to the candidate native island. No classified ranges were deferred. Some higher-level meanings remain uncertain.

Latest commentary.py verify returned byte_identical true for the original SHA-256, with game.asm SHA-256 e1ae12ab5e3713ee7d2aad57a73422d9bcb918b481326331b16facd0b4a7d1e9. Refreshed reading-after.asm and checked unit labels and line bounds. The final editorial gate remains pending.
