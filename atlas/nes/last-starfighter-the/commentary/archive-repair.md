# Archive repair

The archive recipe could not represent a quoted publisher credit because the generated baseline had no matching string token. The same issue affected the other inline display strings. The original listing and verification records are preserved locally in analysis/archive-repair-backups/.

In game.asm, 31 quoted directives now use the existing image.nes include convention. Each reads its own reviewed physical range, including the terminating zero. Short comments identify the credits, menu options, player messages, bonuses, high scores, landing prompts and HUD labels. The review inventory retains the exact wording. All labels, existing comments and line numbers remain in place.

I checked each range against its Text entry, the preceding PrintInline call and coordinates, and the original string including spaces and terminator. All 424 bytes matched. The only source differences were these 31 lines. The [strict audit](audit.json) passed for 689 regions and 773 unit spans, refreshed the reading copy and verified the rebuilt 65,552-byte image against the original.

The document selection retains all earlier findings and adds this note. Classification and review credit are unchanged. Restoration still requires the original ROM. The [open questions](uncertainties.md), including unaided landing and unconfirmed asset uses, remain unresolved.

The disposable archive probe passed store and map validation, restored the exact annotated source tree and rebuilt a byte-identical ROM. It reported editorial completion. The probe did not publish to the atlas.
