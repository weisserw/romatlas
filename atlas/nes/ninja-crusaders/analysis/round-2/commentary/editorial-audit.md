# Pass-002 editorial acceptance

Accepted the maintained [assembly](source/game.asm) for local reading. Reused the reviewed pass-001 material and pass-002 carry checks. All 731 regions and 943 unit records (401 distinct names, repeated across region boundaries) have summaries and source locations pointing to nonempty lines. Checked symbol definitions for embedded addresses and reviewed the spawn decoder, phase transition and the boundary before the stage flags against the [redirect findings](../analysis/redirect/r2-boundary/review.md).

Named the paired animation lists and timed animation and motion pointers in fixed PRG bank 15. Their consumers set both the restart and current pointer. Named the temporary roster selector and reused LastStage and PpuPalettePage. Clarified the extra spawn request after TransformedTicks wraps even if a player stays transformed. Kept source line references stable.

The spawn decoder reads three bytes on allocation. The following zero resembles a roster stop. Its use is unconfirmed. The phase change exits with carry set before physical $1E904–06. Neither return stubs nor padding can be established for those three bytes. [Limitations](uncertainties.md) retained. Classification remains incomplete at 131085 of 131088 bytes.

Final commentary audit passed inventory, symbol and editorial checks. Fresh rebuild matched input SHA-256 ae68fa2ad9f1dff87b10b79dc34d4f6b7d49a64561502380a4f7f18b18e35ab6. [Verification](verification.json) and [reading copy](reading-after.asm) refreshed.
