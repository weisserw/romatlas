# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## R2 current-source handoff

Pass-002 baseline and frozen state match current map and internal state. The complete prior commentary is under analysis/round-1/commentary. Matched length, physical offset, kind and phase evidence for 1,223 unchanged regions and reviewed the 465 changed regions plus dependencies. Whole-listing script survey with targeted manual checks covered all 50,611 instructions and all data, text, CHR, header and unknown spans. Checked complete 524,304-byte partition, 1,688 reviewed regions, and source label locations and bounds for 2,561 reviewed units including 1,991 code entries and continuations. No readability ranges deferred. Final editorial review remains separate. The listing is authoritative. Local carry.py and survey.py are historical pass-specific scripts. Running carry.py would overwrite subsequent edits.

Replaced old zero-fill interpretation with the invalid-save BRK and skipped byte chain. Explained VerifySaveBlocks, TryBackup, IrqDispatch, DispatchChannelCommand, sequence loop depth, control and period writes, encounter list exceptions, bank calls and transfer tables. Checked long entries with brief openings, coordinate alternatives and adjacent event returns. Repeated suffixes distinguish similar entries. Some mechanical names and brief comments remain where only access patterns or immediate effects are clear. See uncertainties.md for remaining interpretation limits and nine structurally unresolved spans totaling ten bytes.

Fresh verify matched ROM SHA-256 8b783f6dfef1402fc48701b6a3490f55b7ca17e7b859d2703dff015e0f2a5854. Source SHA-256 ad5d095fdba1e99c32d06dc85c747e8e82b54e231f95345243a0baf3f753afbc. Refreshed reading-after.asm. No toolkit issues found. No final audit.
