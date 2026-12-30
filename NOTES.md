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
| PHerc. 1542 | 1,536 | 12,223 | 8.5 cm |

The width in the README is the longer side of the smallest box around the roll in a slice. Only 2 in 100 slices are wider. Where the roll touches the edge of my volume it can be a millimetre or two wider than told.

Four scrolls are cut off in a straight line at an end, by the mask of the volume: the first four slices of PHerc. 1455, the last two of PHerc. 115 and 1212 and the last three of PHerc. 802.

Plane 0 is the first plane of my own volume. The team will make official volumes of these scrolls one day, and their planes will have other numbers.

## What each scroll looks like

- **PHerc. 115:** the turns lie round the core in circles in the first 2 cm and again from about 7.5 cm on. Between them the sheets are folded over and lie across the scroll in packs, with cracks between them. Around 5 cm you look straight onto the weave of the papyrus. A white vein, much denser than papyrus, runs through the lower end between 8 and 10 cm.
- **PHerc. 802:** between 3 and 5 cm the turns lie round the core in circles. From about 5 to 12 cm the sheets stand in waves and folds right across the roll, and in many slices you look straight onto the weave of the papyrus. On one side the outer turns still run along the scroll in straight lines.
- **PHerc. 803:** the first four slices show only the holder. Between about 2 and 8 cm the core lies off the middle in small circles, and the sheets round it run in long bends. A crack goes down through the roll from about 1.5 to 6 cm. Further down the sheets lie across the roll in waves and folds, so you often look straight onto the weave of the papyrus. White lumps, much denser than papyrus, sit at the edge, the biggest between 7 and 8 cm is about 2.5 cm long. The roll goes on a little below the last slice.
- **PHerc. 804:** from one end to the other the sheets lie across the roll in waves and folds, so in most slices you look straight onto the weave of the papyrus. Long cracks run through it at about 5 cm and again at about 7.5 cm. White lumps, much denser than papyrus, sit in the folds and at the edge, the biggest at about 11 cm.
- **PHerc. 842:** round at one end and pressed to a wedge at the other. From about 3.5 cm on a crack cuts through the sheets on one side, all the way to the end. Round the core the sheets lie loose, with open gaps between them. The last slice still shows the whole roll, the scroll goes on where my volume ends.
- **PHerc. 1212:** a long roll, crushed from all sides. Between 6 and 10 cm the cross-section is a star, and the core has folded into loops instead of circles. White lumps, denser than papyrus, sit on the outside in several places.
- **PHerc. 1455:** the turns lie in circles only in the first 3 cm. Below that the roll is pressed into one dense mass, folded over several times, with cracks running right across. Big white lumps, much denser than papyrus, sit in the folds between 4 and 9 cm.
- **PHerc. 1542:** in the upper half the sheets are pressed into one dense mass. From about 5 cm down they lie round the core in clean circles. A bright body about 2.4 cm long sits in the core, hollow at its lower end.

## How the slices were made

1. **Volume.** The X-ray pictures of each scroll were turned into a volume of 7.91 µm a voxel with [scrollrebuild](https://github.com/passhatk/scrollrebuild), 8 bits a voxel.
2. **Small copies.** Means over 8 x 8 x 8 voxels (63 µm) and over 4 x 4 x 4 voxels (32 µm).
3. **Slices.** One every 64 planes, that is 0.51 mm. The small one is a mean over 8 planes, the large one over 4.
4. **Rings.** Rings round the axis of the scanner come from the detector and not from the scroll. For each radius the mean over all angles was compared with its neighbours, and what stood out was taken off.
5. **Grey.** Each scroll has one range of grey for all its slices, so a dark slice is really darker than its neighbours.
6. **Solid bodies.** Everything thinner than 5 mm that isn't connected to the roll was left out, so the case is gone. One end is cut flat and a quarter is taken out.

`scripts/walk.py` does steps 3 and 5 for any scroll volume in Zarr that has its smaller copies inside (step 2), and step 4 with `--rings`.

## Files

- `docs/ID/s/NNNN.webp` are the slices at 63 µm a pixel. The same at 32 µm lie in [tomos-large](https://github.com/AndreasHad04/tomos-large) as `ID/NNNN.avif`, a site can only hold 1 GB. The page counts slices from 1 and the files from 0, so `#1542/145` is `1542/s/0144.webp`.
- `docs/ID/long0.webp` and `long90.webp` are two cuts along the scroll, a quarter turn apart.
- `docs/ID/facts.json` has the planes, the size and the range of grey.

## Licence and credits

Scripts: MIT. Pictures and film: CC BY-NC 4.0, because they come from the scans of the Vesuvius Challenge.
X-ray pictures: Vesuvius Challenge and EduceLab. Reconstruction: [scrollrebuild](https://github.com/passhatk/scrollrebuild) by passhatk.

This work was supported by computing time awarded on the Aphroditi infrastructure of the High Performance Computing and AI Facility of The Cyprus Institute under project ID 423.
