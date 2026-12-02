# Design notes

Status: experimental. Voltages and gains below are calculated from nominal values or taken from `docs/analysis/loop_model.py`. Nothing has been simulated in SPICE or measured, and no schematic or PCB exists yet.

## Signal path

```mermaid
flowchart LR
    IN[Input] --> A0[A0 op amp, gain 4] --> DRV[Drive pot]
    DRV --> S1[Stage 1: Q1 gain, Q2 load]
    S1 --> S2[Stage 2: Q3 gain, Q4 load]
    S2 --> F[Q5 follower] --> OUT[Output]
    F -. Rf, Cf .-> S1
```

The op amp provides clean gain. The J201 block is the second, hard-driven preamp, in the manner of the chain Bruce Botnick describes. Two J201 stages give two inversions, so feedback from the follower to Q1's source is negative. A single stage would give positive feedback.

## Circuit

![Schematic](../../assets/sunset_preamp.svg)

The schematic is drawn by `docs/circuits/draw_sunset_preamp.py`, from the values in `docs/circuits/sunset_preamp.cir`. Q1 to Q4 here are J1 to J4 in the netlist.

Four J201s (SMT), one BC847C and a single-supply op amp. The baseline supply is 9 V with a buffered 4.5 V mid-rail (Vb). A 24 V version (12 V Vb, from a boost converter as in The Desk Job) is the alternative if 9 V is too restrictive.

| Block | Parts | Notes |
|-------|-------|-------|
| Front end A0 | Op amp, non-inverting, gain 4 (12 dB) | Rf0 30 k, Rg0 10 k, Cg0 22 uF to Vb; 1 uF input capacitor, 1 M to Vb |
| Drive | 100 k pot after a 2.2 uF capacitor | Attenuates into the J201 block, which clips at about 30 mV with no feedback |
| Stage 1 | Q1 gain device, Q2 bootstrapped load | Rs1 2.2 k unbypassed; Q2 gate 470 k to Vb, 220 nF from gate to source |
| Stage 2 | Q3 gain device, Q4 bootstrapped load | Same values; coupled by 100 nF into a 1 M gate leak |
| Follower | Q5 BC847C | Base direct from Q3 drain; emitter resistor 1 k at 9 V (about 4 mA) or 2.2 k at 24 V (about 5 mA); 47 uF output capacitor |
| Feedback | Rf and 10 uF from Q5 emitter to Q1 source | 22 k plus a 1 M pot: about 20 dB at minimum, nearly open loop at maximum |
| Bandwidth | 47 to 100 pF from Q1 drain to ground | Mainly limits bandwidth |
| Block input | 100 nF, 1 M gate leak | Block output load is the amp input (100 k modelled) |

Transformers are deliberately left out of this version. See [Decisions](#decisions).

## Expected behaviour

DC, from a square-law J201 model over Idss 0.3 to 1.0 mA and Vp -0.5 to -1.4 V:

- Each stage drain sits at Vb plus a few tenths of a volt: 12.2 to 12.7 V at 24 V, and about 4.7 to 5.2 V at 9 V (estimate). Each J201 carries roughly 0.1 to 0.3 mA.
- Total supply current is about 6 mA at 24 V and about 4 to 5 mA at 9 V (estimate), excluding the op amp.
- Open-loop gain of the J201 block is about 80 to 300 (typically about 200, or 46 dB).
- Maximum output swing is about ±6 V at 24 V and about ±2 V at 9 V (estimates).

AC, from `docs/analysis/loop_model.py`, which models the J201 block at its 24 V operating point (nodal model; J201 Cgs 4 pF, Cgd 1.5 pF, rds 100 k; no op amp, transformers or wiring capacitance; not re-run for 9 V):

| Rf | Closed-loop gain at 1 kHz | Loop gain at 1 kHz | Phase margin (47 pF) |
|----|---------------------------|--------------------|----------------------|
| 24.2 k | 20 to 21 dB | 18 to 32 dB | 100 to 109 degrees |
| 122 k | 30.5 to 34 dB | 4 to 19 dB | 107 to 130 degrees |

- Phase margin is comfortable in this idealised model. Real parasitics and any transformer will reduce it, so check with a square wave.
- With no compensation capacitor the closed-loop bandwidth is above 1 MHz, which is too wide for an audio pedal. 47 to 100 pF brings the 24.2 k case to roughly 300 kHz to 1.2 MHz and the high-gain case to 70 to 320 kHz.
- Closed-loop gain varies by only about 1 to 3 dB across the J201 spread, which is the main benefit of the feedback.
- At maximum Rf and the weakest J201 corner, loop gain at 1 kHz falls to about 4 dB, so feedback is shallow there.

## Decisions

- **One J201 block, not two.** Botnick's chain is described as one preamp feeding another, with the second driven hard. The op-amp front end plays the first and the J201 block plays the second.
- **No transformers in the first version.** Possibly four were in play in the original chain, they are awkward to fit in a pedal, and the J201 stages already give soft clipping. Add one input and one output transformer only if the pedal sounds too clean. A saturating SMT inductor was considered as a substitute and dropped as hard work for probably little benefit.
- **9 V baseline.** It avoids a boost converter and its switching noise, at the cost of about 9 dB less output swing, which matters little for an overdrive stage.
- **Not included:** an "extra resistor" added when cascading the stages, recalled from memory. The Sound On Sound article does not mention one, and no source has been found.

## Known differences

The schematic was drawn by a script from the netlist values and has not been checked against a netlist export. Treat the netlist as the source if they differ.

## Open questions

- Run the netlist with proper J201 and BC847C models and compare the bias points with the figures above.
- Measure the real Idss of the J201 parts (the SMT MMBFJ201 spread is wide).
- Clipping behaviour and harmonic content, which the AC model does not cover.
- Feedback: with little or no feedback the block's gain varies by about ±5 dB between parts, so the Drive setting will not repeat exactly between builds. Settle by ear how much feedback to keep.
- Total gain: an op amp gain of 4 is a starting value, not a measured choice.
- Control set, enclosure and PCB: not yet decided.
