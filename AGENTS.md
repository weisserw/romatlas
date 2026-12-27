# Repository instructions

These rules apply to work in the ROMAtlas toolkit repository. The user's task
selects the workflow; this file does not activate disassembly, porting or QA.

## Shared rules

- Read [project.md](project.md) before changing the toolkit.
- Use Rust 1.90.0 and Cargo.lock. On Ubuntu/Debian, install the pinned tools with
  `bash scripts/setup.sh`. Build with `cargo build --locked --release`;
  CLI examples and integration scripts default to `target/release/romatlas`.
- Prefer --release for Cargo runs, tests, checks and Clippy as well. Keep
  incremental compilation enabled and debug symbols disabled.
  Native port iteration may use `run.py check-fast` and unoptimized Cargo tests;
  retain `run.py check` for full optimized validation. Avoid overlapping Cargo jobs.
- Preserve unrelated changes and existing game workspaces. Do not implicitly
  migrate another platform's core, maps, toolchain or workspace.
- Avoid Windows reserved names such as `COM1` through `COM9` in any case for
  files and folders. Use `commentary-2` instead of `com2` so Windows can check out the repository.
- Never download or commit commercial ROMs or extracted assets. Keep generated
  ROMs, source, traces and captures local. Preserve dependency licenses/notices.
- Keep shared crates platform-neutral: do not import console adapters, cores or
  platform-specific CPU types into shared analysis/control/disassembly code.
  Shared agent logic uses CommandAdapter; platform behavior belongs in adapters.
- Keep the MIT native runtime independent of emulator cores. Never copy GPL
  emulator implementation into romatlas-port.
- Preserve deterministic emulated time and replay. Do not introduce host-time
  shortcuts. Keep CPU aliases, physical backing and execution evidence distinct.
- Do not launch SDL graphics or require unavailable GUI/audio devices on this
  headless server. Compile desktop code without opening a window.
- Follow [docs/development.md](docs/development.md) for relevant checks. Report
  actual changes, check results and limitations to the user. Do not turn
  toolkit checks into additional game-fidelity acceptance requirements.

## Documentation and task entrypoints

- [Development guide](docs/development.md): architecture contracts, check commands
  and platform documentation.
- [README.md](README.md) and [protocol](docs/protocol.md): setup, CLI and APIs.
- [INSTRUCTIONS.md](INSTRUCTIONS.md): preparing and invoking per-game workflows.
- Disassembly: `scripts/disassemble.py` prepares a separate workspace; its
  `goal.md`, phase prompts, workflow and evidence policy own the procedure and
  classification/readability/rebuild completion criteria.
- Native porting: [porting guide](docs/porting.md); prepared workspace `goal.md`
  owns the fixed skeleton, behavior planning, per-area contracts, implementation
  and final two-pass QA pipeline.
- Separately requested native QA: [debugging guide](docs/port-debugging.md);
  prepared workspace `debug/goal.md` owns QA and its acceptance criteria.

Preparing workflow files does not launch an agent or start QA. Select only the
workflow needed for the requested task; its completion criteria remain scoped to it.
