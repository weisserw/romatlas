# Redirect r3 · closed under the user exception

[Pass-003](../../../maps/pass-003.json) SHA-256 `d8ccd30334ec56f2fce9df0019c8b552877d3fd1187a2470a3ec15df840240e5`. [Disassembly](../../d3/handoff.md) and [commentary](../../../commentary/progress.md) accepted. Sorting physical intervals and checking adjacency from offset 0 through the image end verified 131088 mapped bytes including the header, no overlaps and complement `[]`. Removing region 935 reproduces all pass-002 regions and complement `[[115713,1]]`. Independent support covers 131087 bytes.

The sole exception is user-authorized Manual Data, confidence 0, at physical [115713,115714), $60 in fixed bank 14 at CPU $C3F1 [null,null,14,15]. The [r2 rejection](../r2/handoff.md) stands. [WaitFrame](../../../commentary/source/game.asm#L10900) bypasses this byte, ruling out required fallthrough on that path. A residual RTS and a spacer remain plausible. No execution, reachability or data use established.

Zero bytes proposed or accepted in redirect. R1-frame-return remains structurally unresolved. No lead changes, repeated experiments or further research. Final editorial and verification gates remain separate.
