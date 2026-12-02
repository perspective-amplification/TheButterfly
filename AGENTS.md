# Agent guide

Scream of the Butterfly is one pedal in a range of open-hardware guitar pedals from Perspective Amplification. This repository holds the design and content for this pedal only; overall web content belongs to a separate project.

The BA283-based design this repository previously held is now The Desk Job, in its own repository. This repository now covers the Sunset-style transformer-coupled JFET design.

## Layout

- `docs/circuits/` - circuit sources: the SPICE netlist and `draw_sunset_preamp.py`, which generates `assets/sunset_preamp.svg`
- `docs/analysis/` - Python AC stability model
- `docs/design/` - design notes in Markdown
- `docs/reference/` - index of third-party documents
- `assets/` - exported images (SVG, PNG)
- `Butterfly.eprj2`, `Legend.dxf` - still the files from the earlier design (now The Desk Job), to be replaced with this pedal's board and legend. Until they are, they do not describe this pedal: do not use them as a source of values.

## Rules

- Treat `*.eprj2`, `*.schematic` and `*.dxf` as design sources. Do not edit them unless explicitly asked; `.eprj2` files are SQLite databases, so open them read-only.
- Do not hand-edit exported schematic SVGs. Change the source in `docs/circuits/` and re-export to `assets/` under the same base name.
- Do not invent component values, measurements or behaviour. Check the design files, and say when something is unverified. As of December 2026 the netlist has not been run in SPICE and nothing has been built; update this line when that changes.
- Do not describe this circuit as a reconstruction of the Sunset Sound preamp: the original design is unpublished.
- Compare any documentation schematic with the netlist before quoting values, and record mismatches under "Known differences" in `docs/design/README.md`.
- Do not commit third-party datasheets, manuals or service documents. Keep them ignored and list them in `docs/reference/README.md`.
- Use relative links, and keep images in `assets/`.
- Write in British English.
- The licence is CERN-OHL-S v2. Keep `LICENSE` unmodified and preserve copyright notices. Check the licence of any third-party material before adding it.
- Commit or push only when asked.
