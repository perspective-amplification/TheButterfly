# Scream of the Butterfly

An open-hardware guitar pedal from Perspective Amplification: a take on Robby Krieger's guitar sound on The Doors' "When the Music's Over".

Engineer Bruce Botnick [has described](https://www.soundonsound.com/techniques/classic-tracks-doors-strange-days) getting distortion on that track by feeding one console preamp into another and turning up the second stage's drive. This design explores that sound in two steps: an op-amp stage for clean gain, then a hard-driven class A J201 preamp, in the manner of a studio tube preamp, with two JFET gain stages, a low-impedance follower and adjustable negative feedback. There are no transformers in the first version.

> **Status: experimental.** Nothing here is built or measured. The netlist has not been run in SPICE, and the AC model is a hand-built small-signal approximation. See the [design notes](docs/design/README.md).
>
> **This is not a reconstruction of the Sunset Sound Studio 1 preamp.** The input and summing stages of those consoles were custom designed and have never been published. The topology follows the general tube-preamp pattern only.

## Earlier design

The BA283-based pedal that this repository previously described is now The Desk Job, in its own repository. It is a good sound in its own right but is not a close match to the tone on the recording.

## Repository layout

| Path | Contents |
|------|----------|
| `docs/circuits/` | Source files for the circuits: the [SPICE netlist](docs/circuits/sunset_preamp.cir) (untested) and the script that draws the schematic |
| `docs/analysis/` | [AC stability model](docs/analysis/loop_model.py) (Python) |
| `docs/design/` | [Design notes](docs/design/README.md) |
| `docs/reference/` | [Third-party reference documents](docs/reference/README.md) (not included) |
| `assets/` | Exported schematics, plots and photos: [schematic](assets/sunset_preamp.svg) |

## Trademarks

Sunset Sound is a trademark of its owner. This project is not affiliated with or endorsed by Sunset Sound, The Doors or Robby Krieger.

## Licence

Copyright (c) 2026 Oliver Gardiner.

This source describes Open Hardware and is licensed under the CERN-OHL-S v2. You may redistribute and modify it under the terms of the [CERN Open Hardware Licence Version 2 - Strongly Reciprocal](LICENSE).

This source is distributed WITHOUT ANY EXPRESS OR IMPLIED WARRANTY, INCLUDING OF MERCHANTABILITY, SATISFACTORY QUALITY AND FITNESS FOR A PARTICULAR PURPOSE. Please see the CERN-OHL-S v2 for applicable conditions.

Source location: https://github.com/olivergardiner/TheButterfly
