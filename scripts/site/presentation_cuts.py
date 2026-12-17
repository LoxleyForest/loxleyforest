#!/usr/bin/env python3
"""The cuts for the presentation route (the Chief, 2026-12-16; chief docs/routes/loxleyforest/
2026-12-16-presentation-pictures-and-structure.md). Each picture is read from its original on the workshop
(~/work/chief/media/, not in git; the picks are hard links, so nothing here writes to them), turned from Display P3
to sRGB, cut as the route says, and handed to v2img.py, which writes images/v2/<name>-800.webp and -1600.webp with no
EXIF, GPS or colour profile. Run one or all:

    python3 scripts/site/presentation_cuts.py            every cut
    python3 scripts/site/presentation_cuts.py A6 A7      only these

No picture here shows a person. Every file is new (pk-...): no file main serves is touched.
"""
import io
import os
import sys
import tempfile

import numpy as np
from PIL import Image, ImageCms, ImageEnhance, ImageFilter, ImageOps

import v2img

ROOT = v2img.ROOT
MEDIA = os.path.expanduser('~/work/chief/media')
PICKS = os.path.join(MEDIA, 'loxley-picks')
SRGB = ImageCms.createProfile('sRGB')


def load(path):
    """The original, upright, in sRGB."""
    im = Image.open(path)
    icc = im.info.get('icc_profile')
    im = ImageOps.exif_transpose(im).convert('RGB')
    if icc:
        im = ImageCms.profileToProfile(im, ImageCms.ImageCmsProfile(io.BytesIO(icc)), SRGB, outputMode='RGB')
    return im


def band(im, left=0.0, top=0.0, right=1.0, bottom=1.0):
    """A cut by fractions of the width and height."""
    w, h = im.size
    return im.crop((round(w * left), round(h * top), round(w * right), round(h * bottom)))


def write(im, name):
    """Through v2img.py: the -800 and, for a source wider than 1200, the -1600."""
    with tempfile.NamedTemporaryFile(suffix='.png', delete=False) as t:
        im.save(t.name)
    try:
        v2img.main(t.name, name)
    finally:
        os.unlink(t.name)


def heal(im, box, blue=0.62, grow=11, floor=70):
    """Paint out a thin pale thing (a white cord) inside box (left, top, right, bottom, in pixels): every pixel there
    that is pale against the wood is filled from the wood around it, ring by ring from the edge in, then given the
    grain's own fine noise back so the patch does not read smooth."""
    a = np.asarray(im).astype(np.float32)
    l, t, r, b = box
    reg = a[t:b, l:r]
    # Pale against the wood: on the red-brown bed and the oak floor blue is far under red; on the cord, even in its
    # own shadow, it is not.
    mask = (reg[..., 2] > blue * reg[..., 0]) & (reg[..., 0] > floor)
    m = Image.fromarray((mask * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(2 * grow + 1))
    mask = np.asarray(m) > 0
    mask[0, :] = mask[-1, :] = False
    mask[:, 0] = mask[:, -1] = False
    out, todo = reg.copy(), mask.copy()
    while todo.any():
        known = ~todo
        acc = np.zeros_like(out)
        cnt = np.zeros(todo.shape, np.float32)
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                if not (dy or dx):
                    continue
                k = np.roll(np.roll(known, dy, 0), dx, 1)
                acc += np.roll(np.roll(out, dy, 0), dx, 1) * k[..., None]
                cnt += k
        ring = todo & (cnt > 0)
        out[ring] = acc[ring] / cnt[ring][..., None]
        todo &= ~ring
    soft = np.asarray(Image.fromarray(out.clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(3))).astype(np.float32)
    out[mask] = soft[mask]
    clean = reg[~mask]
    grain = float(np.std(clean - np.asarray(Image.fromarray(reg.astype(np.uint8)).filter(ImageFilter.GaussianBlur(2))).astype(np.float32)[~mask]))
    rng = np.random.default_rng(7)
    out[mask] += rng.normal(0, grain * 0.8, (int(mask.sum()), 1))
    a[t:b, l:r] = out
    return Image.fromarray(a.clip(0, 255).astype(np.uint8)), int(mask.sum())


def a1():
    """A1 the /elopements hero, 16:9 as shot; A2 its share card, 1200 x 630 from the centre band (focus 55% 55%)."""
    im = load(os.path.join(PICKS, '2-ad-landing-hero', '01-fall-dusk-on-the-bridge-DJI_20261103071327_0077_D.jpg'))
    write(im, 'pk-dusk-bridge')
    w, h = im.size
    bh = round(w * 630 / 1200)
    top = round((h - bh) * 0.55)
    share = im.crop((0, top, w, top + bh)).resize((1200, 630), Image.LANCZOS)
    p = os.path.join(ROOT, 'images', 'v2', 'pk-dusk-bridge-share.jpg')
    share.save(p, quality=84, optimize=True, progressive=True)
    print('wrote', os.path.relpath(p, ROOT), share.size, os.path.getsize(p) // 1024, 'KB')


def a3():
    """A3 the Rope Bridge card: the whole upright frame, the greens lifted slightly."""
    im = load(os.path.join(PICKS, '1-google-profile-six', '02-summer-down-the-whole-bridge-4W6A8022-HDR.jpg'))
    im = ImageEnhance.Color(ImageEnhance.Brightness(im).enhance(1.06)).enhance(1.08)
    write(im, 'pk-bridge-summer')


def a4():
    """A4 the Fire Circle card: 7 percent off the left edge, for the plate on the rock."""
    im = load(os.path.join(PICKS, '8-best-of', '04-fall-fire-circle-two-chairs-5P3A3732.jpg'))
    write(band(im, left=0.07), 'pk-fire-circle-chairs')


def a5():
    """A5 the Sky Deck card: the whole upright frame."""
    write(load(os.path.join(PICKS, '8-best-of', '09-summer-sky-deck-blue-hour-4W6A8070.jpg')), 'pk-sky-deck-blue-hour')


def a6():
    """A6 the room: 4:5, full height, from 34 to 87.4 percent of the width; the cord at the bed's right foot painted out."""
    im = load(os.path.join(PICKS, '8-best-of', '05-summer-room-by-day-4W6A7877.jpg'))
    im, n = heal(im, (5760, 3400, 6110, 3880))
    print('a6: healed', n, 'pixels at the bed foot')
    write(band(im, left=0.34, right=0.874), 'pk-room-day')


def a7():
    """A7 the treehouse at dusk: a 16:9 band (30 to 62 percent of the height) for a desk, a 4:3 band (24 to 66) for a phone."""
    im = load(os.path.join(PICKS, '4-whole-path', 'first-evening', '03-summer-dusk-glowing-peaks-dji_fly_20260708_205810_0028_1784574899577_photo.jpg'))
    write(band(im, top=0.30, bottom=0.62), 'pk-dusk-peaks')
    write(band(im, top=0.24, bottom=0.66), 'pk-dusk-peaks-phone')


def a8():
    """A8 the lit, empty bridge beside the bottom form: the whole upright frame."""
    write(load(os.path.join(PICKS, '4-whole-path', 'vows', '04-summer-lit-empty-bridge-4W6A8074.jpg')), 'pk-lit-bridge')


def c1():
    """C1 the last planks onto the deck (4W6A8016-HDR, chosen over its twin 8012): the whole upright frame."""
    write(load(os.path.join(PICKS, '8-best-of', '11-summer-last-planks-onto-deck-4W6A8016-HDR.jpg')), 'pk-last-planks')


def c2():
    """C2 the Fire Circle in the afternoon (5P3A3727): the route's band, 52 to 96 percent of the height, but from 25
    percent of the width, not the full width. The route asks for the hatchet and the plate on the left rock to be
    cloned out; there is no cloning tool on this box and the two lie across rock, leaves and gravel, which the small
    fill used for the room's cord would smear. Cutting the left quarter takes the rock, the hatchet and the plate out
    whole and keeps both chairs and the fire. If an editor clones the original by hand, set left back to 0."""
    im = load(os.path.join(PICKS, '3-your-day', '01-fall-fire-circle-afternoon-5P3A3727.jpg'))
    write(band(im, left=0.25, top=0.52, bottom=0.96), 'pk-fire-circle-afternoon')


def d1():
    """D1 the Dahlonega hero (DJI_0041): the bridge crossing the holler to the treehouse, landscape as shot."""
    write(load(os.path.join(PICKS, '1-google-profile-six', '01-fall-drone-bridge-to-treehouse-DJI_20261103060557_0041_D.jpg')), 'pk-holler-bridge')


def d2():
    """D2 (and F3) the room at 4:3: full height, from the left edge to 88 percent of the width, which drops the power
    strip; the cord at the bed's foot painted out as in A6."""
    im = load(os.path.join(PICKS, '1-google-profile-six', '03-summer-room-by-day-4W6A7877.jpg'))
    im, n = heal(im, (5760, 3400, 6110, 3880))
    print('d2: healed', n, 'pixels at the bed foot')
    write(band(im, right=0.88), 'pk-room-day-wide')


def d3():
    """D3 the Eloping from Atlanta hero (DJI_0063, Romantic Atlanta fall): the treehouse glowing at dusk at the end of
    the lit bridge. No person in the frame."""
    write(load(os.path.join(MEDIA, 'romantic-atlanta-fall-2026', 'originals', 'photos', 'DJI_20261103070846_0063_D.jpg')), 'pk-dusk-treehouse')


def d4():
    """D4 the bridge block (DJI_0040): a 4:3 band of the tall frame, from 30 percent of the height."""
    im = load(os.path.join(PICKS, '8-best-of', '01-fall-tall-drone-reveal-DJI_20261103060548_0040_D.jpg'))
    w, h = im.size
    write(im.crop((0, round(h * 0.30), w, round(h * 0.30) + round(w * 3 / 4))), 'pk-holler-reveal')


def e3():
    """E3 the bridge at eye level by day (5P3A3706): the whole upright frame."""
    write(load(os.path.join(PICKS, '8-best-of', '07-fall-bridge-at-eye-level-5P3A3706.jpg')), 'pk-bridge-eye-level')


def h_above():
    """The gallery's "From above" lead (DJI_0055): the two canvas peaks among fall leaves, 16:9 as shot. Also on branch
    atlanta-hero, where it takes the place of the drone frame of people on the deck."""
    write(load(os.path.join(PICKS, '8-best-of', '12-fall-peaks-from-above-DJI_20261103061244_0055_D.jpg')), 'pk-peaks-from-above')


def f23():
    """F23 the TreeMail box (images/treemail-box.webp, Mick's own, 1080 x 1620): the -800 only."""
    write(load(os.path.join(ROOT, 'images', 'treemail-box.webp')), 'pk-treemail-box')


def f19():
    """F19 the pizza over the holler (images/pizza/pizza-over-the-holler.webp, Mick's own, 1050 x 1400): 3:2, full width,
    34 to 84 percent of the height. The source is under 1200 wide, so the -800 only, until his phone original comes."""
    write(band(load(os.path.join(ROOT, 'images', 'pizza', 'pizza-over-the-holler.webp')), top=0.34, bottom=0.84), 'pk-pizza-holler')


def f16():
    """F16 /our-story, the pair under "Then the real work began" (DJI_0040, the tall drone reveal): 2:3, from above the
    canvas peaks to below the bridge's foot."""
    im = load(os.path.join(PICKS, '8-best-of', '01-fall-tall-drone-reveal-DJI_20261103060548_0040_D.jpg'))
    w, h = im.size
    top = round(h * 0.10)
    write(im.crop((0, top, w, top + round(w * 3 / 2))), 'pk-holler-tall')


def f17():
    """F17 /our-story, the last call's background (DJI_0071, Romantic Atlanta fall, the sharper twin of the Atlanta
    hero's frame): 16:9 as shot. No person in the frame."""
    write(load(os.path.join(MEDIA, 'romantic-atlanta-fall-2026', 'originals', 'photos', 'DJI_20261103071026_0071_D.jpg')), 'pk-dusk-treehouse-wide')


CLONES = os.path.join(MEDIA, 'picture-clones-2026-12-16')   # the Chief's editor's cleaned originals (2026-12-16), each looked at by the Critic


def f1():
    """F1 /gift's hero: the Dawn Table on the deck, the tea-light cloned out by the Chief's editor; full width, from 20
    percent of the height down (the page's frame cuts it 4:5)."""
    write(band(load(os.path.join(CLONES, '08-fall-dawn-table-tall-4W6A0084-clean.jpg')), top=0.20), 'pk-dawn-table-tall')


def f22():
    """F22 /experiences, "Beyond the stay": the Dawn Table on the deck, the tea-light cloned out by the Chief's editor;
    3:4, full width, from 11 percent of the height down."""
    write(band(load(os.path.join(CLONES, '06-fall-dawn-table-on-deck-5P3A3642-clean.jpg')), top=0.11), 'pk-dawn-table-deck')


def room_wide():
    """The wide room with the cord and the power strip cloned out by the Chief's editor: its two site files, copied in
    under a new name so the file main serves (ra-room-wide) is not touched. Used wherever ra-room-wide shows."""
    import shutil
    for w in (800, 1600):
        shutil.copyfile(os.path.join(CLONES, f'ra-room-wide-{w}.webp'), os.path.join(ROOT, 'images', 'v2', f'pk-room-wide-{w}.webp'))
        print('copied', f'images/v2/pk-room-wide-{w}.webp')


def h_deck_day():
    """The gallery's Sky Deck room: the two chairs by day (4W6A7890), the whole frame."""
    write(load(os.path.join(PICKS, '8-best-of', '08-summer-sky-deck-chairs-day-4W6A7890.jpg')), 'pk-sky-deck-day')


def h_high():
    """The gallery's "From above" room: the high drone frame over the holler (DJI_0036), the whole frame."""
    write(load(os.path.join(PICKS, '8-best-of', '10-fall-high-drone-over-holler-DJI_20261103060343_0036_D.jpg')), 'pk-high-over-holler')


CUTS = {'A1': a1, 'A3': a3, 'A4': a4, 'A5': a5, 'A6': a6, 'A7': a7, 'A8': a8, 'C1': c1, 'C2': c2, 'D1': d1, 'D2': d2, 'D3': d3, 'D4': d4, 'E3': e3, 'F1': f1, 'F22': f22, 'ROOM': room_wide, 'F16': f16, 'F17': f17, 'F19': f19, 'F23': f23, 'HA': h_above, 'HD': h_deck_day, 'HH': h_high}

if __name__ == '__main__':
    for key in (sys.argv[1:] or list(CUTS)):
        print('--', key)
        CUTS[key]()
