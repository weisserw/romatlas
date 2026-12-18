# Redirect questions for pass-001

* Physical 0x009AD, fixed PRG bank 0. Does another sprite builder skip the same byte before its entry? Check the four-field skip and rewind paths at CPU $898F–$899A against the next builder's signed displacement logic. A JSR here would consume its TXA and PHA. Check split or stacked destinations before inferring a stranded literal.
* Physical 0x16187, PRG bank 11 with [0,1,10,11]. The sign test at $E173 and $E175 sends both outcomes to complete team-name writers with opposite display order. Compare equivalent paired display routines for a stray return at the join. Could a separate early return contract target $E177? Look for synthesized or paired-table return destinations. Do not infer reachability from an RTS encoding.

## Reading limits

The first seam is [game.asm line 1877](source/game.asm#L1877) and the second is [line 22743](source/game.asm#L22743). Neither byte was reclassified. Compare the selector and the two terminal name writers before inferring that the latter seam belongs to the dispatcher.

The field axes are named for the projected position and the screen coordinates for the camera. They differ by an oblique transform. The role-ten player behaves like a keeper by contact limits, role assignment and goal-line targets. Exact controller extension hardware, animation identities, cue names, audience-facing names for some intermediate screens, and the intended reachability of the sound selector remain uncertain. The code describes bit and slot behavior where those meanings are unclear. The program reuses RAM between scenes. Aliases refer to the current use, with scratch defaults where multiple uses coincide.

Direct loads, pointer construction, stride arithmetic, stage selection, repeated records and adjacent consumers informed the data labels. An aggregate data block can include several formats. Interior names indicate known starts, without asserting that every byte up to the next named start belongs to the same table. Terminal zero runs may include the end of a record. Trailer fields and individual CHR tile identities have no established full schema. CHR page labels are in 4 KiB units.
