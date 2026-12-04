"""V3.8 demo：三个主体、两个一样的球、一道要两个人才能压碎的玻璃。

左：场景；右：每个通道记下了什么，以及那条唯一的价值观（+2 / −1）。
"""
from __future__ import annotations

import math
import os
import subprocess

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from world_v2 import Agent, Source, World2, render_rgb

W, H = 1200, 640
FPS = 8
SECONDS = 8
BG = (18, 18, 20)
FG = (238, 238, 242)
DIM = (140, 140, 150)


def font(sz):
    for p in ("/usr/share/fonts/dejavu/DejaVuSans.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        if os.path.exists(p):
            return ImageFont.truetype(p, sz)
    return ImageFont.load_default()


def main() -> None:
    w = World2()
    w.plain = True
    w.leaves = []
    w.solids = [(np.array([-0.9, 1.0, 0.8]), 0.30),
                (np.array([0.9, 1.0, 0.8]), 0.30),
                (np.array([0.9, 1.0, -0.2]), 0.55)]
    w.solid_colors = {0: (210, 70, 60), 1: (210, 70, 60), 2: (120, 180, 220)}
    a = Agent((0.0, -3.2))
    a.yaw = 0.0
    os.makedirs("frames38", exist_ok=True)
    fb, fm, fs = font(26), font(17), font(13)
    for i in range(SECONDS * FPS):
        t = i / FPS
        s = 0.45 * math.sin(2 * math.pi * t / 4.0)
        w.solids[0][0][:] = np.array([-0.9 + 0.5 * s, 1.0, 0.8])
        w.solids[1][0][:] = np.array([0.9 - 0.5 * s, 1.0, 0.8])
        rgb = render_rgb(w, (float(a.pos[0]), float(a.pos[1])), a.yaw, 0.0,
                         320, 240, 0.9)
        img = Image.frombytes("RGB", (320, 240), rgb).resize((560, 420),
                                                             Image.NEAREST)
        canvas = Image.new("RGB", (W, H), BG)
        canvas.paste(img, (30, 120))
        d = ImageDraw.Draw(canvas)
        d.text((30, 24), "SparkAgent V3.8  ·  same kind, different individual",
               font=fb, fill=FG)
        d.text((30, 62), "three agents, two identical spheres, one glass that "
                         "needs two", font=fs, fill=DIM)
        y = 140
        d.text((640, y), "vision", font=fm, fill=FG); y += 28
        d.text((650, y), "appearance: both spheres are the same", font=fs, fill=DIM); y += 22
        d.text((650, y), "trajectory: they pass through each other", font=fs, fill=DIM); y += 34
        d.text((640, y), "hearing", font=fm, fill=FG); y += 28
        d.text((650, y), "one voice per agent; each learns the others'", font=fs, fill=DIM); y += 34
        d.text((640, y), "touch", font=fm, fill=FG); y += 28
        d.text((650, y), "the glass yields only to two at once", font=fs, fill=DIM); y += 34
        d.text((640, y), "value", font=fm, fill=FG); y += 28
        d.text((650, y), "closing a gap +2   ·   a contradiction -1", font=fs, fill=DIM); y += 34
        d.text((640, y), "conclusion", font=fm, fill=FG); y += 28
        d.text((650, y), "same kind, different individual", font=fs,
               fill=(120, 200, 140))
        canvas.save(f"frames38/{i:04d}.png")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS),
                    "-i", "frames38/%04d.png", "-c:v", "libx264",
                    "-pix_fmt", "yuv420p", "-crf", "20", "demo_v38.mp4"],
                   check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS),
                    "-i", "frames38/%04d.png", "-vf",
                    "fps=8,scale=760:-1:flags=lanczos,split[a][b];[a]palettegen[p];[b][p]paletteuse",
                    "demo_v38.gif"], check=True)
    print("mp4", os.path.getsize("demo_v38.mp4") // 1024, "KB")


if __name__ == "__main__":
    main()
