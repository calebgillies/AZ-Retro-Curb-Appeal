# Graphics generator

Python scripts that build the Instagram highlight covers, Story graphics and the fonts feed post as SVG, then render them to PNG.

## Requirements
- Python 3 with Pillow (only used for previews)
- `rsvg-convert` (librsvg): `brew install librsvg` / `apt install librsvg2-bin`
- Fonts installed on the system: **Poppins**, **Bitter** (stand-in). For the true brand look, install **Alfa Slab One** and **Pacifico** and swap the `H` / `R` font strings at the top of `story_graphics.py`.

## Run
```bash
python3 tools/graphics/highlight_covers.py   # → tools/graphics/build/cover-*.png
python3 tools/graphics/story_graphics.py     # → tools/graphics/build/story-*.png, feed-*.png
```
Output goes to `build/` (git-ignored). Copy finished PNGs into `assets/instagram/`.

## Inputs (`inputs/`)
- `flag.jpg`, `cactus.jpg`, `grass.jpg`, `plain.jpg`: real job photos used in the Stories
- `logo.png`: 600 px light-background logo
- `font00.png`…`font11.png`: the 12 address-font samples cropped from the booking page, in this order: DIN Next Stencil Heavy, Allerta Stencil, Black Ops One, Varsity Letter, DIN Next Stencil Light, Agincourt Com, BFC Retro Babe, Americana, Bodoni Poster, BFC Blue Sports Car, Transport, Billion Dreams

## Editing
All copy (headlines, prices, FAQ answers) lives in `story_graphics.py` in the `S["..."]` blocks. Change the text and rerun. Prices must match `data/packages.json`.
