# Gameplay familiarization

Likely Demon Sword (USA): sword introduction and Taito 1989 copyright observed in round01/startup.png and play.png; full title confirmation pending. ROM mapper/size agree, no external asset or ROM downloaded.

Manual transcription: https://www.world-of-nintendo.com/manuals/nes/demon_sword.shtml (NES-D0-USA; accessed 2026-12-02). Source instructions, pending local confirmation: A sword, B darts, Up jump, Down crouch; Start begins/pauses; Select uses chosen magic. Three worlds have two stages each; a seventh final stage follows. Named environments range from Bamboo Forest through Castle, then Brimstone Fortress. Mystic gates introduce bonus/dungeon encounters. Pause permits magic selection. Password entry uses held Up then A,B,A,B. These are experiment hypotheses, not structural evidence.

RAM cheat source: https://gamehacking.org/game/29356 (Demon Sword USA; accessed 2026-12-02). Hypotheses: $0057 stage modifier; $007E=08 health; $007D=02 lives; $0033=01 hit immunity; $007C=0F power. No cheat changes applied to ROM; use bounded RAM experiments with snapshots and transition initialization.

Local route: fresh boot, 180 frames no buttons; Start press 2 frames/release followed by 180 frames still showed sword intro. Early Start not sufficient. Next experiment waits 600 additional frames then retries Start.

Confirmed: full title DEMON SWORD, natural Start and Bamboo Forest mechanics. Early Start failures were actually input-schema no-ops (NES-001), not a proven long-intro lockout. Correct shape is {buttons:["start"],port:1}, then [] for release. Local source-confirmed stage variable $57 spans 0..6; DDEE reinit is more complete than DDF5-only. Artificial stage2 temple and stage6 fortress visited; ending not confirmed. See scenarios.json for exact patches/budgets and limitations.
