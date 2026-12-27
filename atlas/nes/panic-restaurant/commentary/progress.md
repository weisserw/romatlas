# Pass 006 commentary

Both frozen files changed. Preserved [round five](../analysis/round-5/commentary/progress.md) before preparing the pass-006 baseline. The generated assembly adds only the four Manual Data annotations. [Reconciliation](../analysis/c6/reconcile.py) matched physical ranges, all 30,936 instructions and CPU views, and all unchanged evidence and labels. The [inventory checks](../analysis/c6/validate.py) passed across 1,291 regions and 2,149 reviewed units. No readability work deferred.

The four revised headers retain the boundary explanations. For example, the jump past the panel byte and the start of the color table leave its purpose open. Review names identify the neighboring subtraction, sound jump, panel colors and mapper loop. No new assembly symbols. The 262,160 mapped bytes comprise 67,299 code, 194,857 other evidence-backed bytes and four [unresolved Manual exceptions](uncertainties.md).

[Verification](verification.json) matched the input byte for byte and the [reading copy](reading-after.asm) was refreshed. [Final editorial acceptance](editorial-audit.md) passed on pass-006.
