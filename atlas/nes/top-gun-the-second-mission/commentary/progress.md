# Round 3 commentary on pass-003

Preserved [pass-002 commentary](../analysis/round-2/commentary/progress.md) intact before fresh preparation. Both frozen inputs match the checkpoint and current files. [Reconciliation](../analysis/c3/refresh.py) checked the generated assembly delta, image, layout, full physical partition and all 3,764 source references. Preserved review credit for 1,705 unchanged regions and 2,054 units. Reviewed five new Manual Data entries in place of the prior gaps. All 1,710 entries cover 262,160 bytes, including 57,781 code bytes and 204,379 non-code bytes. No readability backlog.

The [reading copy](reading-after.asm) changed only beside the five assignments at source/game.asm lines 7863, 13694, 30887, 39802 and 40209. Their [meaning remains unknown](uncertainties.md). No new structural evidence, names or redirect leads. PlayDemoInput at 30808 (reading line 31800) advances by pairs, replays a held sample from the preceding pair and sets fresh edges on expiry. DispatchInline at 36921 (37913) consumes the return address to index the inline words, explaining why the loss table does not fall through. Checked longer sequences including the ordered damage masks at reading line 36114 and DrawSceneIrq at 37310, which schedules the next strip between single and double CHR page updates.

Fresh [verification](verification.json) passed byte for byte and the reading copy was refreshed. The editorial audit followed redirect closure.

## Final editorial acceptance after r3a

[Editorial review](editorial-audit.md) and [strict audit](audit.json) passed for 1,710 regions and 2,054 units. The fresh rebuild matched the input byte for byte. The refreshed reading copy retained SHA-256 2e66889c7120ee1cb6fb8086a7ff21b09df2bb4597a5c06110796b23ba0d8d17. No deferred ranges. The five manual assignments still carry no structural proof.
