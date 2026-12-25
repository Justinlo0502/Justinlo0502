<img src="assets/contributions-3d-turntable.svg" alt="My GitHub contributions over the last year as a slowly spinning 3D calendar" width="100%">

## RTL

- **[FPGA Music Synthesizer](https://github.com/Justinlo0502/FPGA_minor)**: a 12-note polyphonic synth in Verilog on a DE1-SoC, played from a 3D-printed keyboard. Tilt the accelerometer dial for pitch bend. There's also a (mostly) self-playing song mode. `Verilog · DE1-SoC`

## Embedded

- **[RC Rover Controller](https://github.com/Justinlo0502/ece342_RCRover_Controller)**: a handheld controller for a mecanum rover. I designed the STM32F446 board (joysticks, IMU, OLED, its own battery charging) and wrote the firmware and drivers. It won ECE342's Certificate of Technical Merit. `C · STM32 · KiCad`
- **[SSB Quadrature Demodulator](https://github.com/Justinlo0502/teamb10_demodulator)**: the audio stage of a 20 m single-sideband radio. Simulated in LTspice, laid out in Altium, hand-soldered and debugged on the bench until both sidebands showed up where they should. `analog · Altium`
- **[Squat Depth Analyzer](https://www.justinchlo.ca/projects/squat-depth-analyzer/)**: a powerlifting judge on an FPGA. An accelerometer on the thigh measures depth, a Nios V runs the three judges' lights, and a VGA stick figure copies every rep. `Verilog · Nios V · C`
- **[PCB Christmas Ornaments](https://github.com/Justinlo0502/christmas-ornament)**: tree-shaped boards with eight blinking LEDs and an ATtiny1616, built in a batch as presents. `KiCad · ATtiny`

Also: [automatic irrigation board](https://github.com/Justinlo0502/automatic-irrigation-system) · [AT command receiver sim](https://github.com/Justinlo0502/ATcommand_receiver_simulation) · [STM32G431 bring-up](https://github.com/Justinlo0502/STM32G431RB_Test)

## AI engineering

- **[Healfy](https://github.com/Justinlo0502/healfy)**: my own training dashboard. It pulls lifting from Hevy, runs from Strava, recovery from Garmin and weight from Renpho, works out training load and HR zones, and has a Claude-powered coach that answers questions about my data. `Next.js · TypeScript · Prisma · Postgres`
- **[Bone fracture detection](https://github.com/Justinlo0502/APS360_bonefracture_detection)**: an APS360 project classifying X-rays from the MURA dataset. A baseline CNN against a fine-tuned ResNet50, with Grad-CAM to check the model is looking at the bone and not the label. `PyTorch`

Also: [hevy-connection](https://github.com/Justinlo0502/hevy-connection), the Hevy API link-up Healfy grew out of.
