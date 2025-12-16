import re
from PIL import Image

pixels = [
    (int(x), int(y), int(z, 16))
    for x, y, z in re.findall(r"(\d+),(\d+)\]\((\d{6})", open("input.txt").read())
]

w, h = max(x for x, *_ in pixels) + 1, max(y for _, y, _ in pixels) + 1
img = Image.new("L", (w, h), 255)
for x, y, c in pixels:
    img.putpixel((x, y), c)
img.save("output.png")
