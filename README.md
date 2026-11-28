<div align="center">

<img src="assets/banner.svg" alt="Ankit Gumaste, RTL Design Engineer. FPGA, DSP and electronic warfare systems." width="100%" />

<br/>

[![Typing SVG](https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=20&pause=1200&color=F6B351&center=true&vCenter=true&width=620&lines=Designing+logic+that+runs+at+line+rate;RTL+in+VHDL%2C+automation+in+Tcl;From+MATLAB+model+to+bitstream)](https://git.io/typing-svg)

</div>

<br/>

<table>
<tr>
<td width="150" valign="top">
<img src="https://ankitgumaste.github.io/images/profile_pic.jpeg" alt="Ankit Gumaste" width="130" />
</td>
<td valign="top">

I'm an Electronics and Communication Engineer (B.E., 2024) working in **Digital Design and FPGA**. I design RTL architectures in VHDL and implement them on FPGA-based systems, taking a design from specification through implementation and validation.

| | |
|---|---|
| **Company** | Coreel Technologies, since Aug 2024 |
| **Domain** | Digital design, FPGA, DSP |
| **Core stack** | VHDL, Tcl, Vivado |
| **Portfolio** | [ankitgumaste.github.io](https://ankitgumaste.github.io) |

</td>
</tr>
</table>

<img src="assets/divider.svg" width="100%" alt="" />

## Experience

**RTL Design Engineer, Coreel Technologies** &nbsp;·&nbsp; Aug 2024 to present
<br/>*EW systems on RFSoC: RTL and DSP*

- **RWJ (Receiver Warning Jammer):** working on an EW receiver warning and jamming system.
- **Neural network on FPGA (RFSoC):** FPGA inference that recognises emitter and signal types: single tone, dual tone, up/down chirp, QPSK/BPSK and complex spectrum.
- **RFPS (Radar Fingerprinting System):** radar fingerprinting algorithm built in MATLAB/Octave for analysis and validation, plus several blocks implemented in RTL.
- **Configurable waveform generation:** pulsed and CW waveforms where every pulse is independently configurable (frequency, attenuation, pulse width, PRI).

```mermaid
flowchart LR
    A([Spec]) --> B[RTL in VHDL] --> C[Testbench and sim] --> D[Vivado synth and impl] --> E([Bitstream]) --> F[Validate on hardware]
    classDef edge fill:#1B2440,stroke:#F6B351,color:#F3F6FF
    classDef step fill:#1B2440,stroke:#5B8CFF,color:#F3F6FF
    class A,E edge
    class B,C,D,F step
```

<img src="assets/divider.svg" width="100%" alt="" />

## Skills

![VHDL](https://img.shields.io/badge/VHDL-5B8CFF?style=flat-square&labelColor=0F1626)
![Verilog](https://img.shields.io/badge/Verilog-5B8CFF?style=flat-square&labelColor=0F1626)
![Digital Design](https://img.shields.io/badge/Digital%20Design-5B8CFF?style=flat-square&labelColor=0F1626)
![DSP](https://img.shields.io/badge/DSP-4CC9B0?style=flat-square&labelColor=0F1626)
![FPGA](https://img.shields.io/badge/FPGA%20(Zynq%20%2F%20RFSoC)-4CC9B0?style=flat-square&labelColor=0F1626)

![Tcl](https://img.shields.io/badge/Tcl-F6B351?style=flat-square&labelColor=0F1626)
![Python](https://img.shields.io/badge/Python-F6B351?style=flat-square&logo=python&logoColor=white&labelColor=0F1626)

![Vivado](https://img.shields.io/badge/Xilinx%20Vivado-F2706B?style=flat-square&logo=xilinx&logoColor=white&labelColor=0F1626)
![MATLAB](https://img.shields.io/badge/MATLAB%20%2F%20Octave-F2706B?style=flat-square&labelColor=0F1626)
![WaveVision](https://img.shields.io/badge/WaveVision-F2706B?style=flat-square&labelColor=0F1626)

<sub>Blue: design and RTL &nbsp;·&nbsp; Teal: signal processing and silicon &nbsp;·&nbsp; Amber: scripting &nbsp;·&nbsp; Coral: tools</sub>

<img src="assets/divider.svg" width="100%" alt="" />

## Projects

| Project | What it is | Tags |
|---|---|---|
| [**AMBA AHB2APB Bridge**](https://github.com/AnkitGumaste/AHB2APB-Bridge) | Design and verification of a standard AMBA bridge | `RTL` `Bus` `Verification` |
| [**RTL to GDSII**](https://github.com/AnkitGumaste/RTL-to-GDSII) | Full RTL to GDSII flow for a Johnson counter | `ASIC flow` `Layout` |
| [**JPEG Compression (2D-DCT)**](https://github.com/AnkitGumaste/JPEG_Compression) | Image compression using the 2D discrete cosine transform | `DSP` `DCT` `Compression` |

<img src="assets/divider.svg" width="100%" alt="" />

## Education and certifications

| | | |
|---|---|---|
| **B.E. Electronics and Communication** | SDM College of Engineering and Technology, Dharwad | 2020 to 2024 · CGPA **9.49** |
| **Pre-University** | FIITJEE Junior College, Narayanguda | 2018 to 2020 · 90% |
| **Schooling** | S.R. Bommai Rotary Public School, Hubli | Class 10 · 91% |

<details>
<summary><b>Certifications</b></summary>
<br/>

- **VHDL for an FPGA Engineer with Vivado Design Suite**: Vivado design flow, VHDL fundamentals, modelling styles, FSMs, testbenches and memories.
- **VLSI Design**: introduction to VLSI, Verilog, digital design concepts and FSMs.
- **VSD, Physical Design Flow**: basics of the physical design flow.

</details>

<img src="assets/divider.svg" width="100%" alt="" />

## Publications

<details>
<summary><b>Performance Analysis of 2D-DCT based JPEG Compression Algorithm</b> &nbsp;·&nbsp; IEEE ICAISC-2023</summary>
<br/>

DCT-based image compression analysed with PSNR and MSE. At a quality factor of 50 it reached a **26.42:1 compression ratio** with **31.95 dB PSNR**.

DOI: [10.1109/ICAISC58445.2023.10199973](https://doi.org/10.1109/ICAISC58445.2023.10199973)

</details>

<details>
<summary><b>Low Power Design Techniques for 6T SRAM cell in 45nm Technology Node</b> &nbsp;·&nbsp; IJERA</summary>
<br/>

A comparison of sleep transistors, transistor stacking, forced stack and other techniques in Cadence Virtuoso. MTCMOS came out best, cutting power from **1.462 µW to 6.55 pW**, followed by Gated VDD at 20.82 pW.

</details>

## Achievements

- Graduated with a **CGPA of 9.49**.

<img src="assets/divider.svg" width="100%" alt="" />

## Contact

[![Portfolio](https://img.shields.io/badge/Portfolio-5B8CFF?style=for-the-badge&labelColor=0F1626)](https://ankitgumaste.github.io)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/ankitgumaste/)
[![Gmail](https://img.shields.io/badge/Email-EA4335?style=for-the-badge&logo=gmail&logoColor=white)](mailto:ankitgumaste@gmail.com)

<div align="right">

![Profile views](https://komarev.com/ghpvc/?username=AnkitGumaste&style=flat-square&color=5B8CFF&label=profile+views)

</div>
