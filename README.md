# Hi, I'm @Tretboot 👋

🧠 **Cognitive Science** · 🕹️ **Retro & Indie Game Dev** · 🤖 **Local AI & Open-Source Computer Use**

- 🌍 I care about the digital future of our planet — and about software that runs **locally**, even on older hardware.
- 🕹️ Retro hardware & game dev enthusiast, from Commodore Amiga 500 / 68000 Assembly to browser and Python games.
- 🤖 Building and contributing to fully local, open-source desktop agents that talk to your computer and act on your behalf.

---

## 🚩 Flagship: STRUDELFORCE

**[STRUDELFORCE](https://github.com/Tretboot/STRUDELFORCE)** — a 50 Hz fixed-point retro action game (a Turrican homage) with 2.5D voxel graphics and a hybrid sound engine (TFMX, MOD, Strudel) for **Commodore Amiga 500 & PC**, written in C.

<table>
  <tr>
    <td align="center"><img src="https://raw.githubusercontent.com/Tretboot/STRUDELFORCE/master/docs/img/amiga_gameplay_a500.png" alt="STRUDELFORCE on Amiga 500 (WinUAE, OCS)" width="340"/><br/><sub>Amiga 500 · 320×256 @ 50 Hz PAL (OCS)</sub></td>
    <td align="center"><img src="https://raw.githubusercontent.com/Tretboot/STRUDELFORCE/master/docs/img/pc_gameplay.png" alt="STRUDELFORCE on PC (2.5D voxel engine)" width="340"/><br/><sub>PC · 1280×720 2.5D voxel projection</sub></td>
  </tr>
</table>

[![Language: C](https://img.shields.io/badge/Language-C-555555?style=flat&logo=c&logoColor=white)](https://github.com/Tretboot/STRUDELFORCE)
[![Platform: Amiga 500 / PC](https://img.shields.io/badge/Platform-Amiga%20500%20%2F%20PC-blue?style=flat)](https://github.com/Tretboot/STRUDELFORCE)
[![Sound: TFMX + MOD + Strudel](https://img.shields.io/badge/Sound-TFMX%20%2B%20MOD%20%2B%20Strudel-magenta?style=flat)](https://github.com/Tretboot/STRUDELFORCE)
[![Math: 16.16 Fixed-Point, zero float](https://img.shields.io/badge/Math-16.16%20Fixed--Point-orange?style=flat)](https://github.com/Tretboot/STRUDELFORCE)
[![Release: v0.3.1](https://img.shields.io/badge/Release-v0.3.1-brightgreen?style=flat)](https://github.com/Tretboot/STRUDELFORCE/releases/tag/v0.3.1)

- 🎮 **Authentic constraints** — built for real Amiga hardware limits: 512 KB Chip-RAM, OCS/AGA bitplanes, Copper lists, PAL 50 Hz VBlank timing.
- 🔊 **Hybrid sound engine** — Chris Hülsbeck-style TFMX Professional, ProTracker MODs, and Strudel/TidalCycles live-coding patterns.
- 🧊 **2.5D voxels with direction-aware shading** on modern PCs, with bit-parity to the Amiga 500 build.
- 📦 **Bootable release** — 880 KB OFS floppy image (first bootable test on real A500 OCS / WinUAE) plus Windows & Linux packages: [v0.3.1 download](https://github.com/Tretboot/STRUDELFORCE/releases/tag/v0.3.1).

👉 Check it out: **[Tretboot/STRUDELFORCE](https://github.com/Tretboot/STRUDELFORCE)** · ▶️ [Play the demo build](https://github.com/Tretboot/STRUDELFORCE/releases/tag/v0.3.1)

---

## 🌍 Open-Source Desktop Agents

Currently doing heavy, mostly merged work on **[EschatiaLabs/localdive](https://github.com/EschatiaLabs/localdive)** — a fully local, open-source computer-use agent that listens, answers, points and clicks with local models:

- 🎛️ Overlay & Settings polish: favorite models, substring search, model sorting; new **Audio & Microphone tab** with software AGC and configurable VAD/AEC.
- 🗣️ Voice model fixups, human-takeover status pill, Stop button, and instant-command follow-ups.
- ♿ Accessibility control via AT-SPI2 (a11y), plus Linux/NixOS fixes.
- ⚡ Performance work: screen capture, clustering, deferred imports; Copilot SDK provider (open PR).

Also sending upstream fixes to [`evennia/evennia`](https://github.com/evennia/evennia) (MUD framework: guest location handling, prototype keys) and [`crabbyfiles/crabbyfiles`](https://github.com/crabbyfiles/crabbyfiles) (CI).

---

## 🕹️ More Projects

- [**solo_wing_1990**](https://github.com/Tretboot/solo_wing_1990) — 1990s Wing Commander–inspired browser space shooter
- [**Amiga-Scrolltext-Demo**](https://github.com/Tretboot/Amiga-Scrolltext-Demo) — classic smooth scroller in 68000 Assembly
- [**HexSnake**](https://github.com/Tretboot/HexSnake) — Snake on a hexagonal playfield
- [**Schmuggler**](https://github.com/Tretboot/Schmuggler) — Star Wars–style smuggling game in Python
- [**SGC-Command**](https://github.com/Tretboot/SGC-Command) — strategy/command experiments

---

## 🤖 My AI-Assisted Development Timeline

I've been experimenting with AI-generated and AI-assisted code since 2023 — the same way the field itself evolved: from tiny throwaway test games to full agent-driven projects.

**2023 — First experiments**
[C-TestGame](https://github.com/Tretboot/C-TestGame) · [haskellTestGame](https://github.com/Tretboot/haskellTestGame) · [PyPseudocode](https://github.com/Tretboot/PyPseudocode) · [TestGamePython](https://github.com/Tretboot/TestGamePython) · [TicTacToe-Enhanced](https://github.com/Tretboot/TicTacToe-Enhanced) · [knecht-im-schacht](https://github.com/Tretboot/knecht-im-schacht)
*Small games generated to test what AI models could write.*

**2025 — Prompt-to-playable**
[Zuf-lligesAbenteuer](https://github.com/Tretboot/Zuf-lligesAbenteuer) — a small game built with ChatGPT o3 mini · [HexSnake](https://github.com/Tretboot/HexSnake)

**2026 — Agent-driven projects**
[solo_wing_1990](https://github.com/Tretboot/solo_wing_1990) — a full browser shooter · [nudelbar](https://github.com/Tretboot/nudelbar) — a test game for LLM agent teams · [STRUDELFORCE](https://github.com/Tretboot/STRUDELFORCE) — the Amiga-style flagship above

*From "can it write hello world?" to coordinated agent teams shipping real games.*

---

## 📊 GitHub Stats

![Tretboot GitHub Stats](./assets/stats.svg)