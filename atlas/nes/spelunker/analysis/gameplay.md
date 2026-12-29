# Gameplay research

The [US cartridge record](https://nescartdb.com/profile/view/802/spelunker) and [North American release entry](https://www.arcade-history.com/game/55576/spelunker-model-nes-su-usa) date Spelunker to 1987 on the US NES. The [NES review](https://www.nintendolife.com/reviews/vc/spelunker_nes) describes short lethal falls. Local routes demonstrate fall and respawn, without measuring a precise height threshold.

## Pass 001

Local NTSC title sequence identifies Spelunker with Broderbund, 1985 Irem and Nintendo of America credits. Exact dump revision unverified. The [NES manual](https://www.digitpress.com/library/manuals/nes/Spelunker.pdf#page=3) suggests directional elevator control, A jump, B weapon, up+B flare, down+B dynamite, Start pause. The emulator takes a buttons array. Timed Down and Right+A worked. At f1544 after the second pickup route in [scenarios](scenarios.json) the score bytes at $022E read 2C 01 00 and pending $0231 C8 00 00, then F4 01 00 and zero, matching the displayed 500. Down+B gave no visible blast without inventory. Flare untested. Start and pause use bit $10 at $82AE and $8481.

The game scrolls vertically across a continuous cave. Respawn uses $009A zero to select the saved Y,X words at $92. $95B9 and $963E walk scroll updates to the target rather than just changing the sprite. Allow hundreds of frames. $022B enables movement bypass at $86FA despite the disabled AND #0 toggle. Boat contact $A870 uses Y=$0520 and X offset from $5F. The exit check $AA63 wants Y=$0800 or $0801, X=$0050. The ending and second adventure (new palette) were confirmed under patches, without a natural completion claim. No separate boss or credits requirement identified beyond title credits and treasure text.

## Redirect r1-dispatch

[Artificial blast](redirect/r1-dispatch/lastsite.json) confirms that the charge's own four coordinate bytes and a fuse tick from $7F to $80 trigger site lookup independently of actual player depth. Terrain flag $0C cleared. No natural placement claim. Flare wait timed out, see [scenarios](scenarios.json).
