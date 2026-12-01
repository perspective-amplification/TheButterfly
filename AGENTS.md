# Agent guide

Scream of the Butterfly is one pedal in a range of open-hardware guitar pedals from Perspective Amplification. This repository holds the design and content for this pedal only; overall web content belongs to a separate project.

## Layout

- `Butterfly.eprj2` - EasyEDA Pro project. Pedal schematic sheets: Input Output, Effect, PSU, EQ. A separate BA283 schematic and board are in the same file.
- `Legend.dxf` - enclosure legend
- `docs/circuits/` - documentation schematic sources
- `docs/design/` - design notes in Markdown
- `docs/reference/` - index of third-party documents
- `assets/` - exported images (SVG, PNG)

## Rules

- Treat `*.eprj2`, `*.schematic` and `*.dxf` as design sources. Do not edit them unless explicitly asked; `.eprj2` files are SQLite databases, so open them read-only.
- Do not hand-edit exported schematic SVGs. Change the source in `docs/circuits/` and re-export to `assets/` under the same base name.
- Do not invent component values, measurements or behaviour. Check the design files, and say when something is unverified.
- Quote PCB references. The BA283 reuse blocks are renumbered on the pedal board (see the table in `docs/design/README.md`).
- Documentation schematics, once drawn, are maintained separately from the PCB project. Compare them before quoting values, and record mismatches under "Known differences" in `docs/design/README.md`.
- Do not commit third-party datasheets, manuals or service documents. Keep them ignored and list them in `docs/reference/README.md`.
- Use relative links, and keep images in `assets/`.
- Write in British English.
- The licence is CERN-OHL-S v2. Keep `LICENSE` unmodified and preserve copyright notices. Check the licence of any third-party material before adding it.
- Commit or push only when asked.
