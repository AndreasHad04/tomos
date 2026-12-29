# Notes

## Which scrolls

| Scroll | First plane | Last plane | Height |
|---|---|---|---|
| PHerc. 115 | 768 | 14,335 | 10.7 cm |
| PHerc. 802 | 1,152 | 21,311 | 15.9 cm |
| PHerc. 803 | 512 | 19,199 | 14.8 cm |
| PHerc. 804 | 512 | 19,967 | 15.4 cm |
| PHerc. 842 | 256 | 11,007 | 8.5 cm |
| PHerc. 1212 | 1,536 | 22,783 | 16.8 cm |
| PHerc. 1455 | 896 | 15,359 | 11.4 cm |
| PHerc. 1542 | 1,536 | 12,223 | 8.4 cm |

Plane 0 is the first plane of my own volume. The team will make official volumes of these scrolls one day, and their planes will have other numbers.

## How the slices were made

1. **Volume.** The X-ray pictures of each scroll were turned into a volume of 7.91 µm a voxel with [scrollrebuild](https://github.com/passhatk/scrollrebuild), 8 bits a voxel.
2. **Small copies.** Means over 8 x 8 x 8 voxels (63 µm) and over 4 x 4 x 4 voxels (32 µm).
3. **Slices.** One every 64 planes, that is 0.51 mm. The small one is a mean over 8 planes, the large one over 4.
4. **Rings.** Rings round the axis of the scanner come from the detector and not from the scroll. For each radius the mean over all angles was compared with its neighbours, and what stood out was taken off.
5. **Grey.** Each scroll has one range of grey for all its slices, so a dark slice is really darker than its neighbours.
6. **Solid bodies.** Everything thinner than 5 mm that isn't connected to the roll was left out, so the case is gone. One end is cut flat and a quarter is taken out.

`scripts/walk.py` does steps 2 to 5 for any scroll volume in Zarr that has its smaller copies inside.

## Files

- `docs/ID/s/NNNN.webp` are the slices at 63 µm a pixel. The same at 32 µm lie in [tomos-large](https://github.com/AndreasHad04/tomos-large) as `ID/NNNN.avif`, a site can only hold 1 GB.
- `docs/ID/long0.webp` and `long90.webp` are two cuts along the scroll, a quarter turn apart.
- `docs/ID/facts.json` has the planes, the size and the range of grey.

## Licence and credits

Scripts: MIT. Pictures and film: CC BY-NC 4.0, because they come from the scans of the Vesuvius Challenge.
X-ray pictures: Vesuvius Challenge and EduceLab. Reconstruction: [scrollrebuild](https://github.com/passhatk/scrollrebuild) by passhatk.

This work was supported by computing time awarded on the Aphroditi infrastructure of the High Performance Computing and AI Facility of The Cyprus Institute under project ID 423.
