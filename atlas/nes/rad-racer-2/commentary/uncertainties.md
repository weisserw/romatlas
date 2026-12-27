# Commentary uncertainties

## Round 1 findings

[Redirect r1](../analysis/redirect/r1/README.md) resolved both original questions and checked two related bounds. The initial questions are retained below for provenance.

* RepeatHudTransfer writes 32 bytes beginning at PPU $0020. Normal play reads file $DD30..$DD4F through bank 6 at CPU $9D20. The same bytes execute in the fixed window, starting partway through an instruction. Ending mode reads file $1D10..$1D2F through bank 0. Neither a visible change nor writable pattern storage follows from the write.
* Stage index seven and ending mode one select file $7FF0..$800F. RAM $0620..$063F matched that palette in the artificial ending test.
* The marker and award tests confirmed the old pair index at rollover and a 40-second Stage 8 bonus. Three markers per stage keep normal progress within 32 map points. The artificial final-card test confirmed index twelve clamps to eleven before the blank tail. These checks do not establish a natural finish.

## Original redirect questions

* The second HUD transfer calls CopyBankToPpu again at CPU $F5E2 (file $F5F2 in fixed bank 7). After the ordinary transfer the return value appears to be 6 and the pointer $9D20, so this may read bank 6 instruction bytes at file $DD30..$DD4F as PPU data. After the ending fill the return value appears to be zero. Confirm with a bounded static register walk from $F5BD through $F172/$F19E/$F08C and check current views. A data read through a second window would not invalidate the fixed code.
* Bank 3 $9FE0..$9FFF (file $7FF0..$800F) may supply the ending palette. Check $F5F1 and the Stage 8 to ending transition with stage seven and ending one. The computed page $9F plus 7 times 32 points to these fields.

## Remaining uncertainty

Impact and skid names describe call sites and side effects. The exact artwork of the overlay, whether every sequence operation occurs naturally, the purpose of the unreferenced lane words, and the use of the zero or blank tails remain uncertain. The upper layer flag controls whether two scroll words are shared, without identifying a particular landscape. See the [investigation](../analysis/investigation.md) for the limits on gameplay evidence.
