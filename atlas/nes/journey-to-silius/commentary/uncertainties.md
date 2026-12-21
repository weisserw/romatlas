# Remaining questions

Physical hex intervals include the header. Banks 14/15 occupy the upper two slots. Pass 003 records two bytes as Manual Data by user exception. The [round 2 comparison](../analysis/redirect/r2/review.md) leaves both meanings unresolved.

* [10ABA–10ABB](source/game.asm#L5562), banks 8/9 at $8AAA. Cinema cancellation jumps to shared cleanup and the ordinary return is earlier. Reopen if a saved continuation targets this byte or a placement rule distinguishes a spare byte from an unused return.
* [1866A–1866B](source/game.asm#L8956), banks 12/13 at $865A. Both shot allocation outcomes share the preceding return and the mirrored allocator starts next. A separate exit would need an independent entry or stronger evidence for the layout.

Neither site has the inline dispatch pattern of the pass 002 boss exits. Those exits and the double increment have static support, with no known direct caller. The [round 1 notes](../analysis/round-1/commentary/uncertainties.md) retain the original questions.
Other limits include the exact meaning of the RAM extension call in the sprite track, unused audio command pairs, individual tracks and CHR tile assignments, and the original names of object types. Object and encounter names describe movement and interactions. Stage, layout and sound data were checked against direct indexed reads, the counted and terminated formats, phase-one duplication evidence and neighboring dispatch boundaries. No additional structural coverage follows from a convenient role name. The bank switch arguments are 16 KiB selections. No observation of all possible combinations is implied.
