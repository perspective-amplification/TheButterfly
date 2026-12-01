# Scream of the Butterfly

An open-hardware guitar pedal from Perspective Amplification: a take on Robby Krieger's guitar sound on The Doors' "When the Music's Over". Two cascaded discrete gain stages adapted from the Neve BA283 amplifier board are followed by a bass, treble and level section.

Engineer Bruce Botnick [has described](https://www.soundonsound.com/techniques/classic-tracks-doors-strange-days) getting distortion on that track by feeding one console preamp into another and turning up the second stage's drive. The pair of stages here, with a ganged Drive control, follows that idea in solid-state form.

> **Status: work in progress.** Documentation schematics are still to be drawn.
>
> **Check before building:** C83 is under-rated in the current design. See [Open issues](docs/design/README.md#open-issues).

## Controls

Names describe function and may not match the enclosure legend.

| Control | PCB ref | Function |
|---------|---------|----------|
| Drive   | VR6 (dual) | Level into both gain stages |
| Mode    | SW1 (2-pole, 4-way) | Selects transformer or op-amp input path, and full or reduced supply voltage |
| Bass    | VR2 | Low-frequency cut and boost |
| Treble  | VR4 | High-frequency cut and boost |
| Level   | VR5 | Output level |
| Supply trim | R89 (on board) | Sets the reduced supply voltage |
| Jumpers | H1, H2 (on board) | Add capacitance to the treble (H1) and bass (H2) networks |

## Repository layout

| Path | Contents |
|------|----------|
| `Butterfly.eprj2` | EasyEDA Pro project: the pedal board and a standalone BA283 board |
| `Legend.dxf` | Enclosure legend artwork |
| `docs/circuits/` | Source files for the documentation schematics (to come) |
| `docs/design/` | [Design notes](docs/design/README.md) |
| `docs/reference/` | [Third-party reference documents](docs/reference/README.md) (not included) |
| `assets/` | Exported schematics, plots and photos (to come) |

## Trademarks

Neve is a trademark of its owner. This project is not affiliated with or endorsed by AMS Neve, The Doors or Robby Krieger.

## Licence

Copyright (c) 2026 Oliver Gardiner.

This source describes Open Hardware and is licensed under the CERN-OHL-S v2. You may redistribute and modify it under the terms of the [CERN Open Hardware Licence Version 2 - Strongly Reciprocal](LICENSE).

This source is distributed WITHOUT ANY EXPRESS OR IMPLIED WARRANTY, INCLUDING OF MERCHANTABILITY, SATISFACTORY QUALITY AND FITNESS FOR A PARTICULAR PURPOSE. Please see the CERN-OHL-S v2 for applicable conditions.

Source location: https://github.com/olivergardiner/TheButterfly
