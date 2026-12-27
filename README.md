# Hi, I'm @Tretboot 👋

🧠 **Cognitive Science** · 🕹️ **Retro & Indie Game Dev** · 🤖 **Local AI & Open-Source Computer Use**

- 🌍 I care about the digital future of our planet — and about software that runs **locally**, even on older hardware.
- 🕹️ Retro hardware & game dev enthusiast, from Commodore Amiga 500 / 68000 Assembly to browser and Python games.
- 🤖 Building and contributing to fully local, open-source desktop agents that talk to your computer and act on your behalf.

---

## 🛰️ Current Focus: SGC-Command

**[SGC-Command](https://github.com/Tretboot/SGC-Command)** — an experimental, fan-made Stargate tactical strategy game where I'm investing the most work right now. Manage the 28 subterranean levels of the Cheyenne Mountain Complex, assign room staff, lead SG teams through the Stargate to canonical planets, and fight turn-based battles on hex/3D-voxel grids.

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

- [**STRUDELFORCE**](https://github.com/Tretboot/STRUDELFORCE) — 50 Hz fixed-point retro action game (Turrican homage) with 2.5D voxel graphics and hybrid TFMX/MOD/Strudel sound for Commodore Amiga 500 & PC, written in C — [v0.3.1 release](https://github.com/Tretboot/STRUDELFORCE/releases/tag/v0.3.1) with a bootable A500 floppy image.
- [**solo_wing_1990**](https://github.com/Tretboot/solo_wing_1990) — 1990s Wing Commander–inspired browser space shooter with 9 flyable cockpits and 80-view ship atlases.
- [**Amiga-Scrolltext-Demo**](https://github.com/Tretboot/Amiga-Scrolltext-Demo) — classic smooth scroller in 68000 Assembly.
- [**HexSnake**](https://github.com/Tretboot/HexSnake) — Snake on a hexagonal playfield.
- [**Schmuggler**](https://github.com/Tretboot/Schmuggler) — Star Wars–style smuggling game in Python.

---

## 📸 Screenshot Gallery

<table>
  <tr>
    <td align="center"><img src="https://raw.githubusercontent.com/Tretboot/SGC-Command/main/blog/screenshots/promo_sg1_vor_dem_tor.png" alt="SG-1 before the Stargate" width="300"/><br/><sub><b>SGC-Command</b> · SG-1 before the active Stargate</sub></td>
    <td align="center"><img src="https://raw.githubusercontent.com/Tretboot/SGC-Command/main/blog/screenshots/ship_hatak_hangar.png" alt="Ha'tak mothership boxel kit" width="300"/><br/><sub><b>SGC-Command</b> · Ha'tak hangar (Blender-MCP boxels)</sub></td>
    <td align="center"><img src="https://raw.githubusercontent.com/Tretboot/STRUDELFORCE/main/docs/img/level_2_machine_factory.png" alt="STRUDELFORCE machine factory level" width="300"/><br/><sub><b>STRUDELFORCE</b> · Machine Factory level</sub></td>
  </tr>
  <tr>
    <td align="center"><img src="https://raw.githubusercontent.com/Tretboot/solo_wing_1990/master/site/wiki_crew_room.png" alt="solo_wing_1990 crew room" width="300"/><br/><sub><b>solo_wing_1990</b> · Crew quarters</sub></td>
    <td align="center"><img src="https://user-images.githubusercontent.com/37165913/231386726-c627a0d7-1bcf-4b4c-82b1-8c4ae4d04a32.png" alt="PyPseudocode running" width="300"/><br/><sub><b>PyPseudocode</b> · the 2023 AI experiment, still running</sub></td>
    <td align="center"><img src="https://user-images.githubusercontent.com/37165913/233214191-554f318b-7bc9-4cb5-9dd4-dc9d89b5003b.png" alt="PyPseudocode generated pseudocode" width="300"/><br/><sub><b>PyPseudocode</b> · AI-generated pseudocode output</sub></td>
  </tr>
</table>

---

## 🌍 Open-Source Desktop Agents

Currently doing heavy, mostly merged work on **[EschatiaLabs/localdive](https://github.com/EschatiaLabs/localdive)** — a fully local, open-source computer-use agent that listens, answers, points and clicks with local models:

- 🎛️ Overlay & Settings polish: favorite models, substring search, model sorting; new **Audio & Microphone tab** with software AGC and configurable VAD/AEC.
- 🗣️ Voice model fixups, human-takeover status pill, Stop button, and instant-command follow-ups.
- ♿ Accessibility control via AT-SPI2 (a11y), plus Linux/NixOS fixes.
- ⚡ Performance work: screen capture, clustering, deferred imports; Copilot SDK provider (open PR).

Also sending upstream fixes to [`evennia/evennia`](https://github.com/evennia/evennia) (MUD framework: guest location handling, prototype keys) and [`crabbyfiles/crabbyfiles`](https://github.com/crabbyfiles/crabbyfiles) (CI).

---

## 🤖 My AI-Assisted Development Timeline

I've been experimenting with AI-generated and AI-assisted code since 2023 — the same way the field itself evolved: from tiny throwaway test games to full agent-driven projects.

**2023 — First experiments**
[C-TestGame](https://github.com/Tretboot/C-TestGame) · [haskellTestGame](https://github.com/Tretboot/haskellTestGame) · [PyPseudocode](https://github.com/Tretboot/PyPseudocode) · [TestGamePython](https://github.com/Tretboot/TestGamePython) · [TicTacToe-Enhanced](https://github.com/Tretboot/TicTacToe-Enhanced) · [knecht-im-schacht](https://github.com/Tretboot/knecht-im-schacht)
*Small games generated to test what AI models could write.*

**2025 — Prompt-to-playable**
[Zuf-lligesAbenteuer](https://github.com/Tretboot/Zuf-lligesAbenteuer) — a small game built with ChatGPT o3 mini · [HexSnake](https://github.com/Tretboot/HexSnake)

**2026 — Agent-driven projects**
[SGC-Command](https://github.com/Tretboot/SGC-Command) — a full strategy game built by multi-agent teams across six model generations · [solo_wing_1990](https://github.com/Tretboot/solo_wing_1990) — a full browser shooter · [nudelbar](https://github.com/Tretboot/nudelbar) — a test game for LLM agent teams · [STRUDELFORCE](https://github.com/Tretboot/STRUDELFORCE) — the Amiga-style action game above

*From "can it write hello world?" to coordinated agent teams shipping real games.*

---

## 📊 GitHub Stats

![Tretboot GitHub Stats](./assets/stats.svg)