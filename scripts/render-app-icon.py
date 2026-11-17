#!/usr/bin/env python3
import sys
from PIL import Image, ImageDraw


def scaled_box(values, scale):
    return tuple(round(value * scale) for value in values)


def render(size, output):
    scale = size / 512
    image = Image.new("RGB", (size, size), "#17253a")
    draw = ImageDraw.Draw(image)

    draw.rounded_rectangle(
        scaled_box((106, 62, 406, 450), scale),
        radius=round(38 * scale),
        outline="#fffdf8",
        width=max(5, round(14 * scale)),
    )
    draw.rounded_rectangle(scaled_box((158, 132, 230, 380), scale), radius=round(28 * scale), fill="#edc86f")
    draw.rounded_rectangle(scaled_box((212, 132, 360, 206), scale), radius=round(28 * scale), fill="#e56f65")
    draw.rounded_rectangle(scaled_box((212, 222, 324, 292), scale), radius=round(28 * scale), fill="#72b7a7")
    draw.ellipse(scaled_box((296, 318, 364, 386), scale), fill="#fffdf8")
    image.save(output, "PNG", optimize=True)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("Användning: python3 scripts/render-app-icon.py <storlek> <utfil.png>")
    render(int(sys.argv[1]), sys.argv[2])
