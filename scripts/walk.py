"""Makes a page to walk through a scroll volume, slice by slice.

    python walk.py VOLUME OUT --name "PHerc. 139"

VOLUME is a scroll volume in Zarr, a folder or an https address, with its smaller copies 0, 1, 2 and so on inside.
OUT gets a folder with the slices and an index.html. Run it again with another volume and the same OUT, and both are on the page.
Open the page through a small server: python -m http.server -d OUT
Over the internet a scroll is about 15 GB to read at --level 3, 2 GB at --level 4 and 0.3 GB at --level 5.
Needs: pip install zarr fsspec aiohttp requests numpy scipy pillow
"""
import argparse
import json
import re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import zarr
from PIL import Image
from scipy import ndimage

COLS, ROWS, SIDE = 8, 6, 224  # the preview: 48 slices in one picture


def scroll_box(vol, planes, air):
    """rows and columns that hold the scroll, looked up on a few planes"""
    seen = np.zeros(vol.shape[1:], bool)
    for z in planes:
        mask = ndimage.binary_opening(vol[z] > air, iterations=2)
        parts, n = ndimage.label(mask)
        if n:
            size = np.bincount(parts.ravel())
            size[0] = 0
            seen |= parts == size.argmax()
    y, x = np.nonzero(seen)
    if not len(y):
        raise SystemExit('no scroll found, try another --air')
    return [max(0, int(y.min()) - 8), int(y.max()) + 9, max(0, int(x.min()) - 8), int(x.max()) + 9]


def take_rings_off(plane, air, cy, cx):
    """rings lie round (cy, cx), the axis of the scanner. What stands out in the mean over all angles goes"""
    h, w = plane.shape
    y, x = np.ogrid[:h, :w]
    r = np.hypot(y - cy, x - cx).astype(int)
    solid = ndimage.gaussian_filter(plane, 4) > air  # smoothed, or a dark ring hides its own voxels from the mean
    n = np.bincount(r[solid], minlength=r.max() + 1)
    mean = np.bincount(r[solid], plane[solid], minlength=len(n)) / np.maximum(n, 1)
    extra = mean - ndimage.median_filter(mean, 13)
    extra[(n < 60) | (abs(extra) < 120 / np.sqrt(np.maximum(n, 1)))] = 0
    return np.where(solid, plane - np.clip(extra, -70, 70)[r], plane)


def save(plane, lo, hi, path, quality):
    grey = np.clip((plane - lo) / (hi - lo), 0, 1) ** 0.9 * 255
    img = Image.fromarray(grey.astype(np.uint8))
    img.save(path, quality=quality, method=4)
    return img


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('volume')
    p.add_argument('out', type=Path)
    p.add_argument('--name', required=True, help='what the page calls it')
    p.add_argument('--um', type=float, default=7.91, help='voxel size of copy 0 in micrometres')
    p.add_argument('--level', type=int, default=3, help='copy for the small slices, 3 is 8 times smaller. The large ones come from the copy before it')
    p.add_argument('--mm', type=float, default=0.5, help='distance between two slices')
    p.add_argument('--air', type=float, default=None, help='grey value under which there is only air')
    p.add_argument('--rings', action='store_true', help='take rings of the scanner off')
    p.add_argument('--threads', type=int, default=8)
    a = p.parse_args()

    root = a.volume.rstrip('/')
    small, large = (zarr.open_array(f'{root}/{n}', mode='r') for n in (a.level, a.level - 1))
    print(f'reading {small.nbytes / 1e9:.1f} GB, then {large.nbytes / 1e9:.1f} GB piece by piece', flush=True)
    small = small[:]
    um = a.um * 2 ** a.level
    step = max(1, round(a.mm * 1000 / um))
    key = re.sub(r'\W+', '', a.name).lower()
    here = a.out / key
    for d in ('s', 'b'):
        (here / d).mkdir(parents=True, exist_ok=True)

    look = np.linspace(small.shape[0] * 0.05, small.shape[0] * 0.95, 13).astype(int)
    some = np.concatenate([small[z][::4, ::4].ravel() for z in look]).astype(np.float32)
    some = some[some > 0]
    air = a.air if a.air is not None else np.percentile(some, 60) / 2
    box = scroll_box(small, look, air)
    lo, hi = np.percentile(some[some > air], [1, 99.7])

    y0, y1, x0, x1 = box
    cy, cx = (small.shape[1] - 1) / 2, (small.shape[2] - 1) / 2  # the axis of the scanner is the middle of the volume
    block = max(step, large.chunks[0] // 2 // step * step)  # planes read at once, one row of cubes of the larger copy
    end = small.shape[0] // step * step
    keep, long, tiles = [], [], []

    def one(job):
        n, s, b = job
        if a.rings:
            s = take_rings_off(s, air, cy - y0, cx - x0)
            b = take_rings_off(b, air, 2 * (cy - y0) + 0.5, 2 * (cx - x0) + 0.5)
        save(b, lo, hi, here / 'b' / f'{n:04d}.webp', 66)
        return save(s, lo, hi, here / 's' / f'{n:04d}.webp', 60)

    with ThreadPoolExecutor(a.threads) as pool:
        for top in range(0, end, block):
            bottom = min(top + block, end)
            s = small[top:bottom, y0:y1, x0:x1]
            if (s > air).mean() < 0.002:
                continue
            b = large[2 * top:2 * bottom, 2 * y0:2 * y1, 2 * x0:2 * x1]
            jobs = []
            for z in range(0, bottom - top, step):
                mean = s[z:z + step].astype(np.float32).mean(0)
                if (mean > air).mean() >= 0.002:
                    jobs.append((len(keep), mean, b[2 * z:2 * z + 2].astype(np.float32).mean(0)))
                    keep.append(top + z)
            for img in pool.map(one, jobs):
                long.append(np.asarray(img)[img.height // 2])
                img.thumbnail((SIDE, SIDE))
                tiles.append(img)
            print(f'\r{len(keep)} slices, {100 * bottom // end}%', end='', flush=True)
    print()
    if not keep:
        raise SystemExit('every slice is empty')

    # the cut along the roll that stands beside the slices, every slice as thick as it really is
    Image.fromarray(np.repeat(np.stack(long), step, axis=0)).save(here / 'long.webp', quality=70)
    sheet = Image.new('L', (COLS * SIDE, ROWS * SIDE))
    for k in range(COLS * ROWS):
        t = tiles[round(k * (len(tiles) - 1) / (COLS * ROWS - 1))]
        x, y = k % COLS * SIDE, k // COLS * SIDE
        sheet.paste(t, (x + (SIDE - t.width) // 2, y + (SIDE - t.height) // 2))
    sheet.save(here / 'tile.webp', quality=70)

    facts = dict(id=key, name=a.name, n=len(keep), step=round(step * um / 1000, 3), height=f'{(keep[-1] - keep[0] + step) * um / 1e4:.1f}',
                 wide=f'{max(box[1] - box[0], box[3] - box[2]) * um / 1e4:.1f}', w=box[3] - box[2], h=box[1] - box[0], px=round(um, 2),
                 z0=keep[0] * 2 ** a.level, more='')
    (here / 'walk.json').write_text(json.dumps(facts))
    every = [json.loads(f.read_text()) for f in sorted(a.out.glob('*/walk.json'))]
    page = (Path(__file__).parent / 'walk.html').read_text()
    page = page.replace('{{data}}', json.dumps(every).replace('</', '<\\/')).replace('{{cols}}', str(COLS)).replace('{{rows}}', str(ROWS))
    (a.out / 'index.html').write_text(page)
    print(f'{a.name}: {len(keep)} slices, {facts["height"]} cm high. {len(every)} on the page {a.out / "index.html"}')


if __name__ == '__main__':
    main()
