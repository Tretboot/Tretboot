# Hi, I'm @Tretboot 👋

🧠 **Cognitive Science** · 🕹️ **Retro & Indie Game Dev** · 🎬 **Blood & Code-First 3D Cinema** · 🤖 **Local AI & Open-Source Computer Use**

- 🌍 I care about the digital future of our planet — and about software that runs **locally**, even on older hardware (Xeon X5670 pre-AVX + GTX 1080).
- 🕹️ Retro hardware & game dev enthusiast, from Commodore Amiga 500 / 68000 Assembly to Godot, browser games, and native **Blood (`0.0.23`)**.
- 🎬 Exploring **Blood** & **Bloodshot** for deterministic code-first 3D path-traced cinematics, reusable `.glb` game assets, and future native Blood game prototypes.
- 🤖 Building and contributing to fully local, open-source desktop agents and AI+Human-welcoming developer workflows.

---

## 🚀 Current Frontier: Blood, Bloodshot & FREEPORT VECTOR

### 🌌 [FREEPORT VECTOR](https://github.com/Tretboot/FREEPORT-VECTOR)
90s Sci-Fi Smuggling Sim, Wusel-Crew Management, Tactical Cargo-Stacking × Ship-Balance (`CoM`) × Boarding Tower Defense, Procedural Seed Galaxy, 3D Blender Landing Cutscenes & Amiga MOD Soundtrack — playable on Windows & Linux ([**v0.1.2 Releases**](https://github.com/Tretboot/FREEPORT-VECTOR/releases/tag/v0.1.2)).

[![Engine: Godot 4.7.2 + Bloodshot](https://img.shields.io/badge/Engine-Godot%204.7.2%20%2B%20Bloodshot-22e3ff?style=flat)](https://github.com/Tretboot/FREEPORT-VECTOR)
[![3D Pipeline: Blender + Bloodshot GLB](https://img.shields.io/badge/3D%20Pipeline-Blender%20%2B%20Bloodshot%20GLB-ff9f1c?style=flat)](https://github.com/Tretboot/FREEPORT-VECTOR/blob/main/docs/architecture/LOCAL_COMFYUI_BLOODSHOT_3D_LOD_PIPELINE.md)
[![Next: Blood Port & Cargo TD](https://img.shields.io/badge/Next-Blood%20Port%20%26%20Cargo%20TD-e63956?style=flat)](https://github.com/Tretboot/FREEPORT-VECTOR/blob/main/docs/gdd/CARGO_TD_BLOOD_PROTOTYPE_SPEC.md)

- 📦 **Evolving Core Loop ([Cargo Barricade Spec](https://github.com/Tretboot/FREEPORT-VECTOR/blob/main/docs/gdd/CARGO_TD_BLOOD_PROTOTYPE_SPEC.md)):** Merge-stack cargo up to 3-high to balance your ship's center of mass for flight *and* turn your cargo hold into a tactical boarding maze with elevated turrets, explosive plasma-barrel chains, bulkheads & side-by-side hull-weld docking.
- 🔭 **Seamless Multi-Scale Zoom & Unified 3D LODs:** From cargo-bay sorting (with live panorama observation-lounge windows) out to a spinning 3D planet globe and full solar-system navigation.

### 🎬 [Tretboot/bloodshot](https://github.com/Tretboot/bloodshot) *(Blood `0.0.23` Code-First 3D Cinema Fork)*
My Windows x64 Pre-AVX (`BLOOD_CPU=generic`) & GTX 1080 showcase fork of [`anomalyco/bloodshot`](https://github.com/anomalyco/bloodshot), hosting our first full **46.4 s path-traced 3D Director's Cut intro** for *FREEPORT VECTOR* — built 100% in Blood with POM armor, crystal-clear `split_glass` cockpit canopies, HD-2D multi-angle crew sprites, scrolling HUD face projections, and direct `--export-glb` ship reuse:

- 🎥 **Watch / Download Hero MP4, 30-Frame Storyboard & `.glb` Ship Models:** **[Release `v0.1.2-win-legacy.1`](https://github.com/Tretboot/bloodshot/releases/tag/v0.1.2-win-legacy.1)**
- 🤝 **Human + AI Contributors Welcome:** Transparent open-source policy in [`FORK_CONTRIBUTING.md`](https://github.com/Tretboot/bloodshot/blob/dev/FORK_CONTRIBUTING.md) & [`AI_POLICY.md`](https://github.com/Tretboot/bloodshot/blob/dev/AI_POLICY.md).
- 🔧 **Upstream Contributions to [`anomalyco/bloodshot`](https://github.com/anomalyco/bloodshot):** Windows Clang 23 `-Werror` fix (merged in [#894](https://github.com/anomalyco/bloodshot/pull/894), tracked in [#889](https://github.com/anomalyco/bloodshot/issues/889)), 24/30 fps `KerningSnap` lint analysis ([#1105](https://github.com/anomalyco/bloodshot/issues/1105)), Windows delay-load UX ([#1106](https://github.com/anomalyco/bloodshot/issues/1106)), and GTX 1080 `wgpu` profiling/lookdev findings ([#1107](https://github.com/anomalyco/bloodshot/issues/1107)).

---

## 🛰️ Flagship Strategy Project: SGC-Command

**[SGC-Command](https://github.com/Tretboot/SGC-Command)** — an experimental, fan-made Stargate tactical strategy game. Manage the 28 subterranean levels of the Cheyenne Mountain Complex, assign room staff, lead SG teams through the Stargate to canonical planets, and fight turn-based battles on hex/3D-voxel grids.

[![Stack: Vanilla HTML5 + JS, zero build](https://img.shields.io/badge/Stack-Vanilla%20HTML5%20%2B%20JS%20%C2%B7%20Zero%20Build-orange?style=flat&logo=javascript&logoColor=white)](https://github.com/Tretboot/SGC-Command)
[![Languages: 9](https://img.shields.io/badge/i18n-9%20Languages-blue?style=flat)](https://github.com/Tretboot/SGC-Command)
[![License: AGPL-3.0](https://img.shields.io/badge/License-AGPL--3.0-green?style=flat)](https://github.com/Tretboot/SGC-Command/blob/main/LICENSE)

- 🎵 **Strudel live-coding sound engine** — a retro Winamp-style workstation where the algorithmic music code is visible and mutable in real time, with hardware WebMIDI learn.
- 🖥️ **Triple-mode rendering** — pixel-voxel isometric, ASCII-3D terminal rasterizer, and classic 2D top-down, switchable instantly.
- 🚀 **Blender-MCP ship pipeline** — boxel voxel kits for Ha'tak, Death Glider, F-302 & BC-304 rendered in an in-game 3D hangar.
- 🧪 **Born as an AI study** — the repo is an empirical case study (Universität Osnabrück, Cognitive Science) of multi-agent, multi-model software engineering across six development phases.

▶️ Play offline: open `index.html` — no server, no build. [Releases & downloads](https://github.com/Tretboot/SGC-Command/releases)

---

## 🕹️ Projects

- [**FREEPORT-VECTOR**](https://github.com/Tretboot/FREEPORT-VECTOR) — 90s sci-fi smuggling sim, crew management, 3D ship pipeline & tactical cargo-barricade boarding defense (Godot 4.7.2 + Bloodshot — [v0.1.2 release](https://github.com/Tretboot/FREEPORT-VECTOR/releases/tag/v0.1.2)).
- [**bloodshot (fork)**](https://github.com/Tretboot/bloodshot) — code-first deterministic 3D film studio in **Blood (`0.0.23`)** with Windows pre-AVX support and the 46.4 s *FREEPORT VECTOR* showcase ([v0.1.2 showcase release](https://github.com/Tretboot/bloodshot/releases/tag/v0.1.2-win-legacy.1)).
- [**STRUDELFORCE**](https://github.com/Tretboot/STRUDELFORCE) — 50 Hz fixed-point retro action game (Turrican homage) with 2.5D voxel graphics and hybrid TFMX/MOD/Strudel sound for Commodore Amiga 500 & PC, written in C — [v0.3.1 release](https://github.com/Tretboot/STRUDELFORCE/releases/tag/v0.3.1) with a bootable A500 floppy image.
- [**solo_wing_1990**](https://github.com/Tretboot/solo_wing_1990) — 1990s Wing Commander–inspired browser space shooter with 9 flyable cockpits and 80-view ship atlases.
- [**Amiga-Scrolltext-Demo**](https://github.com/Tretboot/Amiga-Scrolltext-Demo) — classic smooth scroller in 68000 Assembly.
- [**HexSnake**](https://github.com/Tretboot/HexSnake) — Snake on a hexagonal playfield.
- [**Schmuggler**](https://github.com/Tretboot/Schmuggler) — Star Wars–style smuggling game in Python.

---

## 📸 Screenshot Gallery

<table>
  <tr>
    <td align="center"><img src="https://raw.githubusercontent.com/Tretboot/FREEPORT-VECTOR/main/docs/screenshots/intro_bloodshot_storyboard.png" alt="FREEPORT VECTOR Bloodshot 30-Beat Storyboard" width="300"/><br/><sub><b>FREEPORT VECTOR × Bloodshot</b> · 46.4s Director's Cut (All 30 Beats)</sub></td>
    <td align="center"><img src="https://raw.githubusercontent.com/Tretboot/FREEPORT-VECTOR/main/docs/screenshots/intro_bloodshot_cockpit_hud.png" alt="Bloodshot Cockpit Closing with HUD Projection" width="300"/><br/><sub><b>Bloodshot (Blood 0.0.23)</b> · Cockpit Closing, HD-2D Nova &amp; HUD Projection</sub></td>
    <td align="center"><img src="https://raw.githubusercontent.com/Tretboot/FREEPORT-VECTOR/main/docs/screenshots/v012_3d_landing.png" alt="FREEPORT VECTOR v0.1.2 3D Landing" width="300"/><br/><sub><b>FREEPORT VECTOR</b> · Playable v0.1.2 (3D Landing &amp; Seed Galaxy)</sub></td>
  </tr>
  <tr>
    <td align="center"><img src="https://raw.githubusercontent.com/Tretboot/SGC-Command/main/blog/screenshots/promo_sg1_vor_dem_tor.png" alt="SG-1 before the Stargate" width="300"/><br/><sub><b>SGC-Command</b> · SG-1 before the active Stargate</sub></td>
    <td align="center"><img src="https://raw.githubusercontent.com/Tretboot/SGC-Command/main/blog/screenshots/ship_hatak_hangar.png" alt="Ha'tak mothership boxel kit" width="300"/><br/><sub><b>SGC-Command</b> · Ha'tak hangar (Blender-MCP boxels)</sub></td>
    <td align="center"><img src="https://raw.githubusercontent.com/Tretboot/STRUDELFORCE/main/docs/img/level_2_machine_factory.png" alt="STRUDELFORCE machine factory level" width="300"/><br/><sub><b>STRUDELFORCE</b> · Machine Factory level</sub></td>
  </tr>
  <tr>
    <td align="center"><img src="https://raw.githubusercontent.com/Tretboot/solo_wing_1990/master/site/wiki_crew_room.png" alt="solo_wing_1990 crew room" width="300"/><br/><sub><b>solo_wing_1990</b> · Crew quarters</sub></td>
    <td align="center"><img src="https://user-images.githubusercontent.com/37165913/233214191-554f318b-7bc9-4cb5-9dd4-dc9d89b5003b.png" alt="PyPseudocode running" width="300"/><br/><sub><b>PyPseudocode</b> · the 2023 AI experiment, still running</sub></td>
    <td align="center"><img src="https://raw.githubusercontent.com/Tretboot/FREEPORT-VECTOR/main/docs/screenshots/intro_bloodshot_cpc_fleet_pom.png" alt="Bloodshot CPC Fleet Gauntlet" width="300"/><br/><sub><b>Bloodshot</b> · CPC Blockade Fleet (POM Armor &amp; Volumetric Flak)</sub></td>
  </tr>
</table>

---

## 🤖 Open-Source Desktop Agents & Upstream Work

Currently doing heavy, mostly merged work on **[EschatiaLabs/localdive](https://github.com/EschatiaLabs/localdive)** — a fully local, open-source computer-use agent that listens, answers, points and clicks with local models:

- 🎛️ Overlay & Settings polish: favorite models, substring search, model sorting; new **Audio & Microphone tab** with software AGC and configurable VAD/AEC.
- 🗣️ Voice model fixups, human-takeover status pill, Stop button, and instant-command follow-ups.
- ♿ Accessibility control via AT-SPI2 (a11y), plus Linux/NixOS fixes.
- ⚡ Performance work: screen capture, clustering, deferred imports; Copilot SDK provider (open PR).

Also sending upstream fixes & engineering reports to [`anomalyco/bloodshot`](https://github.com/anomalyco/bloodshot) (Windows Clang 23 build fix [#894](https://github.com/anomalyco/bloodshot/pull/894), pre-AVX support [#889](https://github.com/anomalyco/bloodshot/issues/889), verifier/Windows/GTX-1080 `wgpu` reports [#1105](https://github.com/anomalyco/bloodshot/issues/1105)–[#1107](https://github.com/anomalyco/bloodshot/issues/1107)), [`evennia/evennia`](https://github.com/evennia/evennia) (MUD framework: guest location handling, prototype keys), and [`crabbyfiles/crabbyfiles`](https://github.com/crabbyfiles/crabbyfiles) (CI).

---

## 🧪 My AI-Assisted Development Timeline

I've been experimenting with AI-generated and AI-assisted code since 2023 — the same way the field itself evolved: from tiny throwaway test games to full agent-driven projects.

**2023 — First experiments**
[C-TestGame](https://github.com/Tretboot/C-TestGame) · [haskellTestGame](https://github.com/Tretboot/haskellTestGame) · [PyPseudocode](https://github.com/Tretboot/PyPseudocode) · [TestGamePython](https://github.com/Tretboot/TestGamePython) · [TicTacToe-Enhanced](https://github.com/Tretboot/TicTacToe-Enhanced) · [knecht-im-schacht](https://github.com/Tretboot/knecht-im-schacht)
*Small games generated to test what AI models could write.*

**2025 — Prompt-to-playable**
[Zuf-lligesAbenteuer](https://github.com/Tretboot/Zuf-lligesAbenteuer) — a small game built with ChatGPT o3 mini · [HexSnake](https://github.com/Tretboot/HexSnake)

**2026 — Agent-driven projects & Blood Cinema**
[FREEPORT-VECTOR](https://github.com/Tretboot/FREEPORT-VECTOR) — 90s sci-fi smuggling & tactical boarding game · [bloodshot](https://github.com/Tretboot/bloodshot) — code-first 3D path-traced cinema in Blood `0.0.23` · [SGC-Command](https://github.com/Tretboot/SGC-Command) — a full strategy game built by multi-agent teams across six model generations · [solo_wing_1990](https://github.com/Tretboot/solo_wing_1990) — a full browser shooter · [nudelbar](https://github.com/Tretboot/nudelbar) — a test game for LLM agent teams · [STRUDELFORCE](https://github.com/Tretboot/STRUDELFORCE) — the Amiga-style action game above

*From "can it write hello world?" to coordinated agent teams shipping real games and path-traced 3D films on local hardware.*

---

## 📊 GitHub Stats

![Tretboot GitHub Stats](./assets/stats.svg)
