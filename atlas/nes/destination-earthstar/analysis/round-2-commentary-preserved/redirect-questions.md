# Bounded redirect questions from commentary r001

- Sound selector closure: inspect the effect dispatch at CPU B217/B250 and pointer base B7D1; separately inspect modulation dispatch B34D/B364 and nested music patterns B5A2/B8E9. All use fixed PRG banks [0,1,2,3]. Exact consumer mechanics are named in source/game.asm; candidate table/handler boundaries remain unknown. Start with existing R001-SOUND-DISPATCH rather than generic whole-gap decoding.
- Enemy handler closure: InitializeEnemy and DispatchEnemyHandler use ABAB/ABDB pointer families and RAM pointer 0059. Recover individual contracts from their type-dependent initialization, preserving unknown selector domains. Existing R001-RESIDUAL-STRUCTURE covers this direction.
- Victory contract: AdvanceStageOrExit at F5E9 and the special-cell interaction at 9DF7 provide concrete state transitions, but neither proves an ending. Reuse the progression record and R001-ENDING; do not repeat the scroll-boundary patch unchanged.

These are research questions, not missing commentary work or new structural claims. Uploaded-view support is a separately documented toolkit limitation; toolkit edits were not authorized.
