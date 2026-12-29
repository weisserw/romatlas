## Round 1 · commentary handoff

Input and output map pass-001 b0c95f3d, unchanged. [Final verification](../../commentary/verification.json) rebuilt source 995bee56 byte-identically against f37307ec. [Reading copy](../../commentary/reading-after.asm) refreshed. [Progress](../../commentary/progress.md) and [review](../../commentary/review.json) cover all 1,131 scaffold entries and 1,541 unit fragments. Current-source readability is complete. Final editorial audit is pending. No ready lead IDs consumed or produced.

[Assembly](../../commentary/source/game.asm) now connects the inline and object dispatch words to the corresponding state handlers in their respective banks. Examples include the top-three comparison and ties in AwardPlacings, contact masks and velocity choices in RespondToTerrain, the frame-dependent landing test in CheckLandingFrame and packed marks in JudgeAerial. Event RAM overlaps by design. Exact animation and sound identities, legal secondary dispatch domains and internal packed boundaries are not fully established.

ROM classification: 100.00% (262152 / 262160 bytes classified; 8 bytes unknown).

[Boundary questions](../../commentary/uncertainties.md) cover $00240..00241, $16251..16254, $1EF63..1EF66 and $1EFC5..1EFC6. Start with the object cleanup and panel-tail comparisons in that note. Preserve ambiguity without additional discrimination. See [prior static and route evidence](handoff.md).
