# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

### Round 1

English NES Nobunaga's Ambition II, likely US, revision unknown. Confirmed locally from ASCII title fragments at 216C8 and menus. [English manual mirror](https://device.report/m/a29826c5432507733eb8d884fcc16da8db10021e0d0bb2bd70323e56f035793f.pdf#page=5) suggests D-pad and A for selection, B ends multiple selection, optional observation of wars, invasion brings hex combat, victory via 38 fiefs and loss without a successor. Locally confirmed A/B, directional controls, zero-player simulation, player commands and both scenarios. Use Start during introduction. Press a direction to supply a Y/N answer, then A. See scenarios.json. No local confirmation of combat/ending. The second scenario gives Oda numerous holdings by March 1582, a practical shortcut to late political state.

### Cartridge and release check

The local PRG and CHR payload together have CRC32 8CE478DB, matching the [US NES Directory entry](https://nesdir.github.io/8CE478DB_USA.html). [NesCartDB](https://nescartdb.com/profile/view/1326/nobunagas-ambition-ii) and [GameFAQs](https://gamefaqs.gamespot.com/nes/587495-nobunagas-ambition-ii/data) support the English title Nobunaga's Ambition II and US NES release in 1991. The [manual](https://device.report/m/a29826c5432507733eb8d884fcc16da8db10021e0d0bb2bd70323e56f035793f.pdf#page=4) describes how samurai Ready Points limit repeated orders during a turn. The precise point costs remain untested here.

## Round 2 review

[Redirect tests](redirect/r01-native/results.md) supersede the earlier deferred ending and combat notes. Normal invasion reached deployment, artificial ownership and screen shortcuts reached victory and terminal graphics. Natural win untested.
