# TOMOS: a look inside eight closed Herculaneum scrolls

[![Eight scrolls, each with a quarter taken out](figures/poster.jpg)](https://andreashad04.github.io/tomos/)

**[Walk through them here](https://andreashad04.github.io/tomos/)**, from end to end and without installing anything.

Of PHerc. 115, 802, 803, 804, 842, 1212, 1455 and 1542 the team has only put the raw X-ray pictures online. I rebuilt the volumes at 7.9 µm with [scrollrebuild](https://github.com/passhatk/scrollrebuild) by passhatk and cut each scroll every half millimetre. That makes 2,016 slices. Forrest has rebuilt 115, 803, 842, 1455 and 1542 as well, his volumes at full size are in [his folder](https://dl.ash2txt.org/community-uploads/forrest/volcomp/). Of 802, 804 and 1212 I know no other pictures of the inside.

On the page all of them run at the same scale. Click one to see it large. The address keeps your place, so you can send a slice to somebody.

| Scroll | Height | Widest | Slices |
|---|---|---|---|
| [PHerc. 115](https://andreashad04.github.io/tomos/#0115) | 10.7 cm | 6.5 cm | 212 |
| [PHerc. 802](https://andreashad04.github.io/tomos/#0802) | 15.9 cm | 6.5 cm | 315 |
| [PHerc. 803](https://andreashad04.github.io/tomos/#0803) | 14.8 cm | 6.6 cm | 292 |
| [PHerc. 804](https://andreashad04.github.io/tomos/#0804) | 15.4 cm | 6.7 cm | 304 |
| [PHerc. 842](https://andreashad04.github.io/tomos/#0842) | 8.5 cm | 5.2 cm | 168 |
| [PHerc. 1212](https://andreashad04.github.io/tomos/#1212) | 16.8 cm | 5.1 cm | 332 |
| [PHerc. 1455](https://andreashad04.github.io/tomos/#1455) | 11.4 cm | 6.2 cm | 226 |
| [PHerc. 1542](https://andreashad04.github.io/tomos/#1542) | 8.4 cm | 6.3 cm | 167 |

## What I saw

- **PHerc. 115:** the turns lie round the core in circles in the first 2 cm and again from about 7.5 cm on. Between them the roll is squashed along its length, so the sheets are folded over and lie across the scroll in packs, with cracks between them. Around 5 cm you look straight onto the weave of the papyrus. A white vein, much denser than papyrus, runs through the lower end between 8 and 10 cm.
- **PHerc. 802:** between 3 and 5 cm the turns lie round the core in circles. From about 5 to 12 cm the roll is pushed together along its length, so the sheets stand in waves and folds right across it, and in many slices you look straight onto the weave of the papyrus. On one side the outer turns still run along the scroll in straight lines.
- **PHerc. 803:** the first four slices show only the holder. Between about 2 and 8 cm the core lies off the middle in small circles, and the sheets round it run in long bends. A crack goes down through the roll from about 1.5 to 6 cm. Further down the sheets lie across the roll in waves and folds, so you often look straight onto the weave of the papyrus. White lumps, much denser than papyrus, sit at the edge, the biggest between 7 and 8 cm is about 2.5 cm long. The roll goes on a little below the last slice.
- **PHerc. 804:** the roll is pushed together along its length from one end to the other. The sheets lie across it in waves and folds, so in most slices you look straight onto the weave of the papyrus. Cracks run right through at about 4 and 7 cm. White lumps, much denser than papyrus, sit in the folds and at the edge, the biggest at about 11 cm.
- **PHerc. 842:** round at one end and pressed to a wedge at the other. From about 3.5 cm on a crack cuts through the sheets on one side, all the way to the end. Round the core the sheets lie loose, with open gaps between them.
- **PHerc. 1212:** a long roll, crushed from all sides. Between 6 and 10 cm the cross-section is a star, and the core has folded into loops instead of circles. White lumps, denser than papyrus, sit on the outside in several places.
- **PHerc. 1455:** the turns lie in circles only in the first 3 cm. Below that the roll is pressed into one dense mass, folded over several times, with cracks running right across. Big white lumps, much denser than papyrus, sit in the folds between 4 and 8 cm.
- **PHerc. 1542:** in the upper half the sheets are pressed into one dense mass. From about 5 cm down they lie round the core in clean circles. A bright body about 2 cm long sits in the core, hollow at its lower end.

## Where it falls short

- It's a look and not a finished reconstruction.
- A slice is a mean over 8 voxels (63 µm), the large view over 4 (32 µm). That shows sheets, gaps and cracks, but no ink.
- The roll touches the edge of my volume in places (PHerc. 115 on 95 of 212 slices, PHerc. 802 on 76 of 315 slices, PHerc. 803 on 158 of 292 slices, PHerc. 804 on 151 of 304 slices, PHerc. 1455 on 14 of 226 slices, PHerc. 1542 on 35 of 167 slices), so a millimetre or two may be missing there.
- Faint rings from the scanner are left in places. In the densest parts the sheets run into each other.
- In the picture above the grey on the cut is the scan. The outside only has its shape from the scan, its colour is made up.
- The volumes themselves are not part of this release.

## The same for any scroll

One command makes such a page for any scroll volume, from the data server or from your own disk:

```
pip install zarr fsspec aiohttp requests numpy scipy pillow
python scripts/walk.py https://vesuvius-challenge-open-data.s3.amazonaws.com/PHerc0139/volumes/20250728140407-9.362um-1.2m-113keV-masked.zarr walk --name "PHerc. 139" --um 9.362 --level 5
python -m http.server -d walk
```

Level 5 reads .3 GB and is a quick look. Level 3 has the size of the slices here.

## More

- [NOTES.md](NOTES.md) tells how the slices were made and lists the planes of each scroll.
- The scrolls I unrolled so far are in [VOLUTA](https://andreashad04.github.io/voluta/).

Scripts are MIT, everything else is CC BY-NC 4.0 like the scans it comes from. Thanks to the Vesuvius Challenge for the X-ray pictures and to passhatk for scrollrebuild.
