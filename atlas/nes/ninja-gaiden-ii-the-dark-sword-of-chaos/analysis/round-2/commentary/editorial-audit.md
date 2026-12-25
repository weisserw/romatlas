# Final editorial review of pass-002b

The current map and analysis state match the frozen commentary inputs. Earlier verified work remains in [round 1](../analysis/round-1/commentary/). Reviewed the affected source and dependencies against the [accepted rejection review](../analysis/redirect/r2a/review.md). No structural annotations changed.

## Corrections

- [Actor words](source/game.asm#L13132) at indices $9C and $A6 select the [same return](source/game.asm#L16410) at $FB61. The label and review now identify this shared no-op. The words establish dispatch destinations without demonstrating natural selection.
- [BuildSoundPanel](source/game.asm#L12476) reads the title index before comparing X to 40. For choice $4B the read reaches $DDA2. CPX supersedes the load flags and the fallback replaces A. The panel header, voice pairing, fallback title, cue count and slide timer now have explicit names. Removed unused RAM aliases and distinguished the channel selection mask from the voice countdown.
- The [single unknown](source/game.asm#L12592) is still physical [122290,122291). The indexed read has no effect on the title. The preceding renderer already returns to the caller, and the two nibbles index sixteen tiles starting one byte later. A spare return and incidental residue are both plausible.

## Coverage and acceptance

The 790 scaffold records cover the header, PRG and CHR in physical order. All 705 code records have reviewed units. Added explicit coverage for eleven callable entries within existing routines, including animation restart, banked scene palette output and direct actor dispatch. Their overlapping ranges preserve the enclosing reviews. The 1,109 unit slices represent 673 distinct names. All 417 distinct direct JSR and symbolic word destinations have unit records. Checked instruction boundaries, source links, direct transfers, symbolic memory operands and unused definitions. The source still uses ordinary numbers for literal quantities and values of uncertain meaning.

See [remaining uncertainties](uncertainties.md), [review inventory](review.json) and [machine audit](audit.json). Acceptance covers the current listing. Whole-ROM classification remains incomplete by one byte.
