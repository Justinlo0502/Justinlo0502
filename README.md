<p align="center">
  <img src="assets/banner.svg" alt="Justin Lo: writing PCIe DMA RTL at Altera, head of electronics at HPVDT, alto sax on weekends" width="100%">
</p>

Hi, I'm Justin. I study electrical and computer engineering at U of T, and this year I'm on PEY at **Altera**, writing RTL for a PCIe Gen4 DMA engine on Agilex 5. Before that I spent a summer at Engineering Design Lab building a 6-layer cellular telemetry board and its Zephyr firmware for electric vehicles.

Most of what I make ends up as a board, a bitstream, or both. On campus I lead electronics on the Human Powered Vehicle Design Team. Off the clock it's alto sax, dragon boat, the gym, and watching Manchester United find new ways to lose.

<samp>[justinchlo.ca](https://www.justinchlo.ca) · [linkedin](https://www.linkedin.com/in/jchlo/) · [hpvdt](https://hpvdt.ca/)</samp>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/contributions-dark.svg">
  <img src="assets/contributions.svg" alt="My GitHub contribution calendar for the last year" width="100%">
</picture>

## Embedded & hardware

- **[RC Rover Controller](https://github.com/Justinlo0502/ece342_RCRover_Controller)**: a handheld controller for a mecanum rover. I designed the STM32F446 board (joysticks, IMU, OLED, its own battery charging) and wrote the firmware and drivers. It won ECE342's Certificate of Technical Merit. `C · STM32 · KiCad`
- **[FPGA Music Synthesizer](https://github.com/Justinlo0502/FPGA_minor)**: a 12-note polyphonic synth in Verilog on a DE1-SoC, played from a 3D-printed keyboard. Tilt the accelerometer dial for pitch bend. There's also a (mostly) self-playing song mode. `Verilog · DE1-SoC`
- **[Squat Depth Analyzer](https://www.justinchlo.ca/projects/squat-depth-analyzer/)**: a powerlifting judge on an FPGA. An accelerometer on the thigh measures depth, a Nios V runs the three judges' lights, and a VGA stick figure copies every rep. `Nios V · Verilog · C`
- **[SSB Quadrature Demodulator](https://github.com/Justinlo0502/teamb10_demodulator)**: the audio stage of a 20 m single-sideband radio. Simulated in LTspice, laid out in Altium, hand-soldered and debugged on the bench until both sidebands showed up where they should. `analog · Altium`
- **[PCB Christmas Ornaments](https://github.com/Justinlo0502/christmas-ornament)**: tree-shaped boards with eight blinking LEDs and an ATtiny1616, built in a batch as presents. `KiCad · ATtiny`

Also: [ECE342 labs](https://github.com/Justinlo0502/ECE342_Labs) · [automatic irrigation board](https://github.com/Justinlo0502/automatic-irrigation-system) · [AT command receiver sim](https://github.com/Justinlo0502/ATcommand_receiver_simulation) · [STM32G431 bring-up](https://github.com/Justinlo0502/STM32G431RB_Test)

## AI engineering

- **[Healfy](https://github.com/Justinlo0502/healfy)**: my own training dashboard. It pulls lifting from Hevy, runs from Strava, recovery from Garmin and weight from Renpho, works out training load and HR zones, and has a Claude-powered coach that answers questions about my data. `Next.js · TypeScript · Prisma · Postgres`
- **[Bone fracture detection](https://github.com/Justinlo0502/APS360_bonefracture_detection)**: an APS360 project classifying X-rays from the MURA dataset. A baseline CNN against a fine-tuned ResNet50, with Grad-CAM to check the model is looking at the bone and not the label. `PyTorch`

Also: [hevy-connection](https://github.com/Justinlo0502/hevy-connection), the Hevy API link-up Healfy grew out of.

## Software

- **[justinchlo.ca](https://github.com/Justinlo0502/portfolio)**: my portfolio, with build logs, board photos and the stuff that doesn't fit here. `Astro · GSAP · Vercel`

Also: [ECE244 labs](https://github.com/Justinlo0502/ece244-labs) (C++) · [the old portfolio](https://github.com/Justinlo0502/personal-portfolio)

## HPVDT

I'm Head of Electronics on the [University of Toronto Human Powered Vehicle Design Team](https://hpvdt.ca/). We build speed bikes for the World Human Powered Speed Challenge in Battle Mountain, Nevada. My work since mid-2024, from the [hpvdt GitHub org](https://github.com/hpvdt):

- **Typhoon motherboard** ([typhoon_motherboard](https://github.com/hpvdt/typhoon_motherboard)): PCB design through Rev 1 finalization and production files, voltage regulation updates, and STM32 firmware bring-up (blinky, CAN loopback, CAN against the speed/cadence board).
- **Typhoon power monitor** ([typhoon_power_monitor](https://github.com/hpvdt/typhoon_power_monitor)): Rev 2 board and production files, plus first firmware.
- **Typhoon speed & cadence** ([typhoon_speed_cadence](https://github.com/hpvdt/typhoon_speed_cadence)): board work, firmware, and CAN prototype code.
- **Typhoon environmentals** ([typhoon_environmentals](https://github.com/hpvdt/typhoon_environmentals)): board revisions and production files.
- **Data downlink** ([downlink](https://github.com/hpvdt/downlink)): rerouted and finalized the Rev 2 board, including the debugger header.

<sub>Usually found in SystemVerilog, C, KiCad, Python or TypeScript. Sometimes in a practice room.</sub>
