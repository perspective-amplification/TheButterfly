# Design notes

Taken from the pedal board data in `Butterfly.eprj2` on 30 November 2026. References are PCB references. Voltages and gains are calculated from nominal values; nothing here has been simulated or measured.

## Signal path

```mermaid
flowchart LR
    IN[Input] --> BUF[U6 buffer]
    BUF --> TX[X1 transformer]
    BUF --> OPA[U35B gain of 4]
    TX --> SEL{SW1}
    OPA --> SEL
    SEL --> D1[Drive VR6 gang 1] --> A[BA283 stage 1]
    A --> D2[Drive VR6 gang 2] --> B[BA283 stage 2]
    B --> EQ[Bass and treble] --> LVL[Level and buffer] --> OUT[Output]
```

## Input

- C52 (1 uF) couples the input, with R4 (1 M) to ground on the connector side. R1 (1 M) biases the buffer to Vref.
- R3 and C51 (33 k, 220 pF) filter high frequencies, with a corner of about 22 kHz.
- Both halves of U6 (NE5532) are connected as parallel unity-gain buffers, combined through R84 and R85 (47 R).

## Transformer and op-amp paths

SW1 chooses what feeds the Drive control:

- **Transformer:** C76 (2.2 uF) drives X1 (Vigortronix VTX-101-002). The primaries are in parallel and the secondaries in series, a nominal step-up of 1:4 (about 12 dB).
- **Op-amp:** U35B (TL072) takes the signal from the buffer input node, with a gain of 4 set by R108 and R109 (30 k, 10 k). C84 (2.2 uF) couples its output.

The two paths therefore have the same nominal gain, so the comparison is mainly one of character.

## Gain stages

Each stage is a three-transistor (BC847C) circuit built as a reuse block from the project's BA283 schematic.

- VR6 is a dual pot. One gang sits ahead of each stage, with R86 and R61 (2.2 k) between the bottom of each gang and ground.
- R18 (15 k, stage 1) and R19 (18 k, stage 2) connect each block's FB port to its input port.
- C6 (stage 2 output) feeds the tone section, with R104 (1 M) to ground.

### Reference mapping

References below are for the BA283 schematic and the matching part in each block on the pedal board.

| BA283 schematic | Stage 1 | Stage 2 |
|-----------------|---------|---------|
| Q5, Q6, Q7 | Q5, Q6, Q7 | Q1, Q2, Q3 |
| C34 to C39 | C34 to C39 | C1 to C6 |
| C40 to C43 | C40 to C43 | C7 to C10 |
| R59, R60 | R59, R60 | R6, R7 |
| R61, R62 | R2, R62 | R8, R9 |
| R64, R65, R66 | R64, R65, R66 | R10, R11, R12 |
| R67, R68, R69 | R67, R68, R69 | R15, R16, R17 |
| R70 | R5 | R20 |
| R71, R72 | R71, R72 | R21, R22 |

R61 on the pedal board is the 2.2 k Drive resistor, not the BA283 schematic's 3.3 k R61.

## Tone and output

- C82 (47 nF) and R97 (100 k) feed U33B, a unity-gain inverting stage.
- U28B (NE5532) is an active bass and treble control. VR2 (bass) works with R92-R94 (22 k) and C77 (22 nF); VR4 (treble) with R95, R96 (10 k) and C78 (2.2 nF).
- A link on H1 adds C80 (2.2 nF) across C78. A link on H2 adds C81 (22 nF) across C77. Each lowers the frequencies at which that control acts.
- VR5 (level) feeds U28A, a unity-gain buffer. C53 (1 uF) and R14 (100 R) couple the output, with R13 (1 M) to ground.

## Switching

U26 is a five-pin header: 1 effect input, 2 and 4 ground, 3 LED return, 5 effect output. The LED (U11) is fed from 9 V through R46 (5.1 k).

## Power supply

- DC1 supplies the +9V net. U31 (10 uH), U34 (AP3012 boost converter), D2 (1N5819) and U32 (10 uH, output filter) generate the main rail, labelled +24V.
- R101 (220 R) with C17 (470 uF) and C63 (100 nF) filters the supply to the gain stages.
- R99 and R100 (12 k) halve the main rail; U33A buffers this as Vref.

### Supply voltage selection

The second pole of SW1 changes the lower leg of the feedback divider. With R91 = 220 k, R103 = 1 M, R102 = 12 k, R89 = 20 k trimmer and a 1.25 V reference ([AP3012 data](https://diodes.com/part/view/AP3012)):

| Setting | Main rail |
|---------|-----------|
| Full | about 24.4 V |
| Reduced, R89 at maximum | about 10.1 V |

R89 sets the reduced voltage anywhere between these. Vref follows at half the rail. The AP3012 is rated for inputs up to 16 V, so the pedal is not suitable for an 18 V supply.

### SW1 positions

Inferred from contact numbering, assuming position n joins contacts n and n+4. Confirm against the switch datasheet or with a meter.

| Position | Input path | Supply |
|----------|------------|--------|
| 1 | Op-amp | Full |
| 2 | Op-amp | Reduced |
| 3 | Transformer | Full |
| 4 | Transformer | Reduced |

## Open issues

- **C83 voltage rating:** C83 (CL10A226MQ8NRNC, 22 uF, [6.3 V](https://jlcpcb.com/partdetail/CL10A226MQ8NRNC/C59461)) is across R100, which carries half the main rail: about 12 V at full supply. Fit a part rated at 25 V or more, checking capacitance under DC bias.
- **Unused op-amp:** U35A has both inputs at Vref and its output unconnected, leaving it open loop. Linking pin 1 to pin 2 would make it a stable follower.
- **Drive pot value:** the VR6 instance is marked B50K, but its library device says B100K. Confirm which is intended.
- **Reverse polarity:** no protection was found between DC1 and the +9V net.

## Known differences

No documentation schematic exists yet.

## To confirm

- Pot values for VR2, VR4 and VR5 (the library device says B100K).
- Control names against `Legend.dxf`.
- Schematic sheets against the PCB: these notes follow the PCB net data, and a full net-by-net comparison has not been made.
