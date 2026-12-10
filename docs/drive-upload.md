# Upload to Google Drive

- Output folder: **Vedalex Shorts** (`13OTd8VJpqSB_dV7T3FsXyJKwsIPxTiQ0`), one subfolder per date (`2026-12-10`).
  It sits inside Preety's main folder `1LNdIhKr3hRjTWNoWR7xcAOAg_IRzhQ_w`. Only use her two allowed folders; never touch other Drive files.
- File name: `Vedalex_<ProductName>_Short.mp4`.
- Upload with the Google Drive connector: copy the file to `/home/user`, then `create_file` with a sha256 file reference, parent = date folder.
- The connector rejects files over ~7.5 MB. `make_short.py` warns; set `"crf": 22` in the config and re-run (quality loss is small).
- Product PNGs (transparent bottles/packs) are in Drive folder `1LVpGqx_jEJ_AzKYRLrJVAcdql3RgDc_n` (e.g. `Mind Power Syrup.png`). Some box PNGs are over the 10 MB download limit; use the bottle PNG or a Drive thumbnail.
