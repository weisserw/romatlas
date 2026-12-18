# Gameplay research

The [US cartridge listing](https://dev2.vgcollect.com/item/5856) and [Arcade History](https://www.arcade-history.com/?id=55201&n=high-speed-model-nes-8h-usa&page=detail) identify NES-8H-USA as High Speed, released in the US in July 1991. The packaging describes the red-light pursuit with sirens and police radio. This identifies the published game and feature independently of the assisted play routes below.

## High Speed, NES

The title [frame](title1.ppm) and local license notice identify the Rare 1991 Tradewest version. US version likely, specific dump revision unverified. [TASVideos game summary](https://tasvideos.org/489G) and [author summary](https://tasvideos.org/ListOfIdeas) indexed excerpts suggest three races and four cannon stages in each round, with spacecraft then rocket award messages. Direct article access limited, no movie or assets obtained. Confirmed two distinct award messages and progress counters in local code and RAM-assisted tests, not the full sequence by play. No separate boss or credits established.

Start on the player menu, Down to move the player selector, A to shorten ball introduction, Down+A then release to launch. Left+A exercises flippers and holding Start triggers the pause path. See [scenarios](scenarios.json) for actual inputs. The cartridge is a scrolling pinball table with traffic and pursuit themes. Race and cannon games use a separate timed display. Artificial transitions can strand the bonus banner waiting for sound channels. Patch $06A5 to $08 as recorded to exit the wait.
