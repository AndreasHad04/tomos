# TOMOS: eight closed Herculaneum scrolls, slice by slice

[![Eight scrolls, each with a quarter taken out](figures/poster.jpg)](https://andreashad04.github.io/tomos/)

**[Walk through them here](https://andreashad04.github.io/tomos/)**

The same as a film: [4K](https://github.com/AndreasHad04/tomos/releases/download/v1.0/tomos_4k.mp4) and [HD](https://github.com/AndreasHad04/tomos/releases/download/v1.0/tomos_1080p.mp4).

Of PHerc. 115, 802, 803, 804, 842, 1212, 1455 and 1542 the team has only put the raw X-ray pictures online. I rebuilt the volumes at 7.9 µm with [scrollrebuild](https://github.com/passhatk/scrollrebuild) by passhatk and cut each scroll every half millimetre. That makes 2,016 slices. passhatk's [own page](https://passhatk.github.io/scrollrebuild/) has slices of the same eight, and there you can rebuild any spot at full resolution: the link under a large slice opens the same spot there. Forrest has rebuilt all of them as well, his volumes at full size are in [his folder](https://dl.ash2txt.org/community-uploads/forrest/volcomp/).

On the page they all run at the same scale. Click one to see it large. The address keeps your place, so you can send a slice to somebody.

It's good for picking a scroll, or a part of one, before anybody spends days on unrolling it: you see at once where the sheets run in clean circles and where the roll is one dense mass.

| Scroll | Height | Width | Slices |
|---|---|---|---|
| [PHerc. 115](https://andreashad04.github.io/tomos/#0115) | 10.7 cm | 6.5 cm | 212 |
| [PHerc. 802](https://andreashad04.github.io/tomos/#0802) | 15.9 cm | 6.5 cm | 315 |
| [PHerc. 803](https://andreashad04.github.io/tomos/#0803) | 14.8 cm | 6.6 cm | 292 |
| [PHerc. 804](https://andreashad04.github.io/tomos/#0804) | 15.4 cm | 6.7 cm | 304 |
| [PHerc. 842](https://andreashad04.github.io/tomos/#0842) | 8.5 cm | 5.2 cm | 168 |
| [PHerc. 1212](https://andreashad04.github.io/tomos/#1212) | 16.8 cm | 5.1 cm | 332 |
| [PHerc. 1455](https://andreashad04.github.io/tomos/#1455) | 11.4 cm | 6.2 cm | 226 |
| [PHerc. 1542](https://andreashad04.github.io/tomos/#1542) | 8.5 cm | 6.3 cm | 167 |

## Places to start

- [PHerc. 1542, 7.3 cm](https://andreashad04.github.io/tomos/#1542/145): clean circles round the core, with a bright body in it
- [PHerc. 1212, 7.9 cm](https://andreashad04.github.io/tomos/#1212/158): crushed to a star
- [PHerc. 115, 5.0 cm](https://andreashad04.github.io/tomos/#0115/99): the sheets lie across the roll here, so you look straight onto the weave of the papyrus
- [PHerc. 115, 9.1 cm](https://andreashad04.github.io/tomos/#0115/180): a white vein, much denser than papyrus
- [PHerc. 802, 8.0 cm](https://andreashad04.github.io/tomos/#0802/160): the sheets stand in waves and folds right across the roll
- [PHerc. 842, 7.5 cm](https://andreashad04.github.io/tomos/#0842/150): pressed to a wedge
- [PHerc. 803, 7.5 cm](https://andreashad04.github.io/tomos/#0803/150): white lumps at the edge, and the weave of the papyrus again
- [PHerc. 804, 11.2 cm](https://andreashad04.github.io/tomos/#0804/222): the sheets lie across the roll, the biggest white lump sits at the edge
- [PHerc. 1455, 5.9 cm](https://andreashad04.github.io/tomos/#1455/118): one dense mass with a crack through it

What each scroll looks like along its height stands in [NOTES.md](NOTES.md).

## Where it falls short

- None of the eight is a finished reconstruction.
- A slice is a mean over 8 voxels (63 µm), the large view over 4 (32 µm). That shows sheets, gaps and cracks. I saw no ink on them.
- On about 630 of the slices the roll touches the edge of my volume, so a millimetre or two may be missing there: PHerc. 115 on about 95 of 212 slices, PHerc. 802 on about 75 of 315 slices, PHerc. 803 on about 210 of 292 slices, PHerc. 804 on about 205 of 304 slices, PHerc. 1455 on about 15 of 226 slices, PHerc. 1542 on about 35 of 167 slices.
- Of 24 slices picked at random, 5 touch the edge of my volume, 1 is cut off in a straight line and 1 shows only the holder. The straight cuts are the first four slices of PHerc. 1455, the last two of PHerc. 115 and 1212 and the last three of PHerc. 802.
- PHerc. 842 goes on where my volume ends, its last slice still shows the whole roll. On the other seven the last slice shows a last piece of papyrus.
- Faint rings from the scanner are left in a few places. In the densest parts the sheets run into each other.
- In the picture above the grey on the cut is the scan. The outside only has its shape from the scan, its colour is made up.
- The volumes themselves are not part of this release.

## The same for other scrolls

One command makes such a page for other scroll volumes too (Zarr with its smaller copies inside), from the data server or from your own disk:

```
pip install zarr fsspec aiohttp requests numpy scipy pillow
python scripts/walk.py https://vesuvius-challenge-open-data.s3.amazonaws.com/PHerc0139/volumes/20250728140407-9.362um-1.2m-113keV-masked.zarr walk --name "PHerc. 139" --um 9.362 --level 5
python -m http.server -d walk
```

Level 5 reads .3 GB and is a quick look. Level 3 has the size of the slices here. Add `--rings` to take rings of the scanner off. The marks at the edge and the link to passhatk's page are only on my page.

## More

- [NOTES.md](NOTES.md) tells how the slices were made and lists the planes of each scroll.
- The scrolls I unrolled so far are in [VOLUTA](https://andreashad04.github.io/voluta/).

Scripts are MIT, everything else is CC BY-NC 4.0 like the scans it comes from. Thanks to the Vesuvius Challenge for the X-ray pictures and to passhatk for scrollrebuild.
