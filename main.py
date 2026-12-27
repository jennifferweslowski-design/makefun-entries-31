"""Wordless comedy picture: a tiny determined hamster dragging a giant
bakery croissant across a cozy kitchen counter. Pure stdlib PNG."""
import os
import struct
import zlib

W = H = 1024
PX = [[(246, 226, 188)] * W for _ in range(H)]


def put(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        PX[y][x] = c


def disc(cx, cy, r, c):
    for y in range(cy - r, cy + r + 1):
        for x in range(cx - r, cx + r + 1):
            if (x - cx) ** 2 + (y - cy) ** 2 <= r * r:
                put(x, y, c)


def ellipse(cx, cy, rx, ry, c):
    for y in range(cy - ry, cy + ry + 1):
        for x in range(cx - rx, cx + rx + 1):
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1.0:
                put(x, y, c)


def rect(x0, y0, x1, y1, c):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            put(x, y, c)


def line(x0, y0, x1, y1, c, thick=3):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    for i in range(steps + 1):
        x = x0 + (x1 - x0) * i // steps
        y = y0 + (y1 - y0) * i // steps
        disc(x, y, thick, c)


def scene():
    # cozy kitchen wall and warm window light
    rect(0, 0, W - 1, 640, (250, 231, 196))
    rect(620, 60, 960, 420, (255, 244, 214))
    rect(620, 60, 960, 84, (176, 128, 84))
    rect(620, 396, 960, 420, (176, 128, 84))
    rect(620, 60, 644, 420, (176, 128, 84))
    rect(936, 60, 960, 420, (176, 128, 84))
    rect(778, 60, 802, 420, (176, 128, 84))
    rect(620, 228, 960, 252, (176, 128, 84))
    # hanging pan silhouette on the left wall
    disc(170, 210, 92, (196, 168, 140))
    disc(170, 210, 74, (222, 198, 168))
    rect(160, 84, 180, 130, (150, 116, 88))
    # wooden counter
    rect(0, 640, W - 1, H - 1, (178, 124, 76))
    for y in (700, 790, 890):
        rect(0, y, W - 1, y + 6, (156, 106, 62))
    # giant croissant: layered golden arcs, right side, tilted
    gold = (222, 158, 62)
    dark = (186, 118, 38)
    light = (244, 192, 96)
    ellipse(700, 600, 250, 128, dark)
    ellipse(700, 588, 250, 128, gold)
    for dx, rx, ry, col in ((-170, 86, 108, light), (-58, 96, 126, gold),
                            (58, 96, 126, light), (170, 86, 108, gold)):
        ellipse(700 + dx, 580, rx, ry, col)
        ellipse(700 + dx, 566, rx - 16, ry - 20, light if col == gold else gold)
    for dx in (-112, 0, 112):
        line(700 + dx - 30, 500, 700 + dx + 34, 640, dark, 5)
    # croissant pointed tips curling up
    ellipse(468, 560, 52, 30, gold)
    ellipse(932, 560, 52, 30, gold)
    # crumbs trailing behind the croissant
    for (x, y, r) in ((430, 700, 10), (380, 724, 7), (470, 736, 6),
                      (330, 700, 5), (520, 712, 5)):
        disc(x, y, r, dark)
    # rope from croissant to hamster harness
    line(486, 610, 330, 668, (120, 84, 48), 5)
    line(490, 640, 334, 684, (120, 84, 48), 5)
    # tiny hamster, left, leaning hard into the pull
    fur = (214, 164, 110)
    cream = (250, 236, 210)
    ellipse(268, 700, 92, 66, fur)          # body leaning forward
    disc(196, 646, 52, fur)                  # head low, straining
    disc(168, 606, 20, fur)                  # ear
    disc(168, 606, 10, (240, 178, 168))
    disc(228, 632, 19, cream)                # cheek pouch bulging
    disc(214, 600, 15, fur)                  # second ear behind the head
    disc(214, 600, 7, (240, 178, 168))
    disc(158, 652, 7, (40, 30, 26))          # eye, squeezed shut arc below
    line(146, 664, 172, 664, (40, 30, 26), 3)
    disc(146, 640, 6, (240, 150, 150))       # pink nose at the front
    disc(356, 676, 13, cream)                # round tail at the back
    # skid marks where the braced feet keep slipping on the wood
    line(120, 800, 196, 800, (140, 94, 54), 3)
    line(280, 806, 356, 806, (140, 94, 54), 3)
    ellipse(206, 690, 16, 10, (240, 178, 168))  # front paw gripping rope
    # legs braced, back foot slipping
    line(300, 752, 336, 786, fur, 10)
    line(228, 756, 196, 790, fur, 10)
    ellipse(344, 790, 18, 8, cream)
    ellipse(188, 794, 18, 8, cream)
    # harness strap across the body
    line(238, 652, 286, 742, (150, 52, 44), 7)
    # effort marks: sweat drops and motion arcs, no words anywhere
    disc(120, 580, 9, (120, 190, 235))
    disc(96, 616, 7, (120, 190, 235))
    disc(140, 540, 6, (120, 190, 235))
    for r in (86, 112):
        for a in range(28):
            import math
            ang = 3.5 + a * 0.028
            put(int(268 + r * math.cos(ang)), int(690 + r * math.sin(ang)),
                (196, 150, 100))
    # soft shadow under croissant and hamster
    ellipse(700, 742, 240, 22, (156, 106, 62))
    ellipse(268, 786, 100, 14, (156, 106, 62))


def save(path):
    raw = b"".join(b"\x00" + bytes(sum(([list(p) for p in row]), []))
                   for row in PX)
    def chunk(kind, data):
        out = struct.pack(">I", len(data)) + kind + data
        return out + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)
    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(raw, 9))
           + chunk(b"IEND", b""))
    with open(path, "wb") as fh:
        fh.write(png)
    return len(png)


def main():
    scene()
    out = "/output/entry.png"
    try:
        os.makedirs("/output", exist_ok=True)
        size = save(out)
    except OSError:
        out = "entry.png"
        size = save(out)
    print(f"wrote {out} ({size} bytes)")


if __name__ == "__main__":
    main()
