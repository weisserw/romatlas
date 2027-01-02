# Round 3 uncertainties

[Pass 002](../analysis/pass2/handoff.md) established the zero return at physical [C744,C747) in PRG 6, CPU $8734 with [6,7,14,15]. [HitCheckZeroResult](reading-after.asm#L8782) matches the established miss contract. Its entry and natural use remain unresolved.

[Pass 003](../analysis/pass3/handoff.md) records [D5BC,D5BD) in the same bank at $95AC as generic Data by manual exception. Its structural role and meaning remain unresolved. [CloseActor](reading-after.asm#L10712) frees the slot then returns. Active movement skips this byte. The [prior review](../analysis/redirect/r1-tails/handoff.md) checked the partner retirement sequence, branch and pointer paths, other adjacent returns, local data references and timer cases. No separate result, stack effect or demonstrated access distinguishes a second RTS from residue. Revisit if a distinct entry, access or homolog with a supported second exit emerges. The [second review](../analysis/redirect/r2-exits/handoff.md) supplies no new structural lead.

## Mechanical readings and scope

Stage and player names follow the checkpoint handoff and gameplay records. Other names describe motion, storage, selection or visible effects. Exact enemy identities, item names, full song assignments and some reused actor flags remain open. No reachability claim follows from a static handler name. The suffix fragments in PRG 5 and 8 use the same mechanics as their PRG 7 counterparts. An independent call to those copies is unconfirmed.

The sound driver at $81DD has only four explicit voice offsets. Index four appears to read the first instruction byte at $81E1. The reason for the overlap is unclear. Two unusual repeated-coordinate probes remain as encoded, in the pursuit-side test and the stage-four sweep. Similar appearances do not establish the original author's motive.

For data I used the [operand and prefix inspection](../analysis/pass1/data-check.tsv), [instruction paths](../analysis/pass1/paths.tsv), local consumer arithmetic and boundaries. Frame directories, script rows, packed nibbles, score fields, timing profiles and pointers are identified where supported. Some irregular gaps and bank tails have no clear consumer. Exact subranges of layout and sound streams, individual sprite components and the split between graphic and byte-stream use of CHR remain open.
