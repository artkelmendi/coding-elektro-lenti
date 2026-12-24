"""Builds every site photo in img/ from the originals in media/raw/.

Run from the project folder:  python tools/images.py
Coordinates are in units of 1/1000 of the photo width (so a 4:5 photo is 1000 x 1250).
"""
from concurrent.futures import ThreadPoolExecutor
import cv2, numpy as np
from PIL import Image

RAW, OUT = "media/raw/", "img/"
WIDTHS = {"": 1638, "-m": 960, "-s": 480}   # "" = HD version used in the viewer


def read(name):
    return cv2.imread(f"{RAW}{name}.jpg")


def save(im, out, widths=WIDTHS, q=82):
    pil = Image.fromarray(cv2.cvtColor(im, cv2.COLOR_BGR2RGB))
    for suffix, w in widths.items():
        w = min(w, pil.width)
        size = (w, round(pil.height * w / pil.width))
        pil.resize(size, Image.LANCZOS).save(f"{OUT}{out}{suffix}.webp", quality=q, method=4)


def crop(im, y0, y1, x0=0, x1=1000):
    s = im.shape[1] / 1000
    return im[round(y0 * s):round(y1 * s), round(x0 * s):round(x1 * s)]


def align(name, src, dst, width):
    """Warp a photo so the four corners of its car screen land on `dst`."""
    im = read(name)
    s, t = im.shape[1] / 1000, width / 1000
    h = cv2.getPerspectiveTransform(np.float32(src) * s, np.float32(dst) * t)
    return cv2.warpPerspective(im, h, (width, round(width * 1.25)), flags=cv2.INTER_LANCZOS4,
                               borderMode=cv2.BORDER_REPLICATE)


# Hero: the same BMW before (Seoul) and after (Podujeve)
BMW_BEFORE = [(100, 482), (884.5, 484), (954.5, 782), (33, 848)]
BMW_AFTER = [(38, 461), (926, 494), (1008, 829), (-43, 902)]
save(crop(align("5.4", BMW_BEFORE, BMW_AFTER, 1638), 162, 1162), "hero-seul", q=84)
save(crop(read("5.6"), 162, 1162), "hero-podujeve", q=84)

# One Audi, five photos: display corners, all moved onto photo 38.6
AUDI = {
    "38.3": [(246, 478), (803, 499), (806, 830), (252, 873)],
    "38.9": [(256, 472), (760, 495), (763, 794), (255, 832)],
    "38.6": [(189, 444), (826, 466), (833, 842), (199, 897)],
    "38.2": [(213, 455), (822, 470), (828, 830), (215, 888)],
    "38.8": [(200, 466), (806, 480), (814, 838), (202, 890)],
}
for i, (name, corners) in enumerate(AUDI.items(), 1):
    save(crop(align(name, corners, AUDI["38.6"], 1080), 150, 1150), f"audi-{i}")

def blur_plate(im, x0, y0, x1, y1):
    """PLATE: hides a customer's number plate."""
    s = im.shape[1] / 1000
    a, b, c, d = (round(v * s) for v in (x0, y0, x1, y1))
    mask = np.zeros(im.shape[:2], np.float32)
    cv2.rectangle(mask, (a, b), (c, d), 1, -1)
    mask = cv2.GaussianBlur(mask, (0, 0), 6 * s)[..., None]
    return (im * (1 - mask) + cv2.GaussianBlur(im, (0, 0), 16 * s) * mask).astype(np.uint8)


# Everything else: (source, output, top, bottom). The crops leave out the text printed on the posts.
TWO, THREE, COVER = (152, 1152), (212, 1160), (264, 1014)
JOBS = {
    "bentley-1": ("25.0", (268, 1018)), "bentley-2": ("25.6", TWO), "bentley-3": ("25.4", TWO), "bentley-4": ("25.8", TWO),
    "vogue-1": ("23.0", COVER), "vogue-2": ("23.5", TWO),
    "sl-1": ("24.5", TWO), "sl-2": ("24.4", TWO),
    "macan-1": ("12.6", (170, 1160)), "macan-2": ("12.7", (170, 1160)),
    "porsche-1": ("69.8", TWO), "porsche-2": ("69.9", TWO), "porsche-3": ("69.4", TWO), "porsche-4": ("69.7", TWO),
    "eclass-1": ("19.2", (150, 1150)), "eclass-2": ("19.3", (150, 1150)),
    "w205-1": ("42.1", THREE), "w205-2": ("42.6", THREE),
    "sclass-1": ("66.6", TWO), "sclass-2": ("66.2", TWO), "sclass-3": ("66.3", TWO),
    "volvo-1": ("57.5", TWO),
    "a5-1": ("13.7", (150, 1150)), "a5-2": ("13.4", (165, 1155)), "a5-3": ("13.5", (165, 1155)),
    "jaguar-1": ("51.4", TWO),
    "bmw-1": ("43.6", TWO),
    "passat-1": ("34.5", TWO), "rover-1": ("71.2", TWO),
    "gle-1": ("17.6", (165, 1155)), "gle-2": ("17.7", (165, 1155)), "gle-3": ("17.4", (165, 1155)),
    "golf-1": ("33.1", TWO),
    "video-1": ("10.1", (165, 1155)),
}
with ThreadPoolExecutor(4) as pool:
    list(pool.map(lambda j: save(crop(read(j[1][0]), *j[1][1]), j[0]), JOBS.items()))

save(blur_plate(crop(read("5.0"), *COVER), 785, 555, 930, 655), "punishtja")
