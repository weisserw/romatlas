# Gameplay familiarization

ROM title screen identifies Ghosts 'n Goblins, CAPCOM 1986; mapper 2, NTSC baseline, exact region/revision unconfirmed. Observed title at frame 214.

Manual: https://www.nintendo.co.jp/clv/manuals/en/pdf/CLV-P-NABCE.pdf ; ordinary platforming, start/select menu, A jump/B weapon hypothesis pending runtime confirmation.

Stage-select route from https://retromaggedon.com/index.php/ghosts-n-goblins-nes-cheats/ : hold Right while tapping B three times; release Right, tap Up then B three times, Left then B three times, Down then B three times, Start. A/B changes stage. Not yet tested on this revision. Ending has an optional credits input sequence, not yet tested.

RAM hypotheses from https://etherealgames.com/nes/g/ghosts-n-goblins/preformatted-cht-file-action-replay-game-genie-us/ (US listed, compatibility unconfirmed): $A7=$0F enables stage menu; $AC stage; $A6=1 skips intro; $BF=1 level completion. These are experimental hypotheses, not classification evidence. No Game Genie/ROM patches will be applied. Plan: save clean title, edit RAM enable flag, select representative stages and exercise movement/weapons; inspect actual framebuffer and accepted fetches. Ending through supported completion transitions if feasible.

Round002 source-backed ending continuation visits extra credits: actual A,B,Up,Down,A,B,Left,Right presses/release advance progress0..8 in initialized window; only remaining timeout shortened via RAM86/87=[1,0]. Visible staff/presented-by panel retained. Artificial route, not natural completion; see analysis/redirect/round-002-a/credits-summary.json and scenarios.json. Earlier untested credits note is historical.
