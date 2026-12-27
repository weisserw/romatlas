# Editorial acceptance for pass-002

The current listing carries the round 1 review with three physical changes. I checked the new entries and their surrounding control flow. RoofTerminalReturn describes the lost branch counterpart. RangeHudTerminalReturn qualifies the weaker comparison with the meter call. RestartViaResetVector names the fixed vector and explains both outcomes of the high bit. The sole raw unknown beside SoundResetEnvelope describes the zero clamp and why a second return remains doubtful.

I checked unit names against source locations, memory and transfer operands for stale numeric references, and symbol definitions for embedded offsets. SoundMusicEntry, SoundTickEntry and SoundEffectEntry are slots in the reviewed AudioJumpTable. MappedStageEntry names a CPU window whose physical entry depends on the stage. The large ScanTallColumns and WriteFirstBlock sequences use local labels for clipping and transfer decisions. Stage presets, dispatch, sprite placement, mapper controls, audio phases and CHR layout retain their reviewed explanations. See uncertainties.md for the limits of the interpretations.

No pending classified-source edits. Review applies to this source only. The archive can retain the explained unknown without asserting complete classification.
