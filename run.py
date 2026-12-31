#!/usr/bin/env python3
"""Build the Blood renderer and pipe its raw frames into FFmpeg."""
import argparse, os, pathlib, shutil, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent
FRAMES = {"starter": 96, "alpine": 120}
PASSES = {"shaded": 0, "wire": 1, "depth": 2, "id": 3}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("film", choices=FRAMES)
    ap.add_argument("--pass", dest="mode", choices=PASSES, default="shaded")
    ap.add_argument("--clean", action="store_true", help="background only")
    ap.add_argument("--first", type=int, default=0)
    ap.add_argument("--count", type=int)
    a = ap.parse_args()
    if not 0 <= a.first < FRAMES[a.film]:
        sys.exit("--first is out of range")
    count = FRAMES[a.film] - a.first if a.count is None else a.count
    if not 1 <= count <= FRAMES[a.film] - a.first:
        sys.exit("--count is out of range")
    for tool in ("blood", "ffmpeg"):
        if not shutil.which(tool):
            sys.exit(f"{tool} not found on PATH")

    exe = ROOT / "build" / ("guide.exe" if os.name == "nt" else "guide")
    exe.parent.mkdir(exist_ok=True)
    if subprocess.run(["blood", "build", "guide.main", "-o", str(exe)], cwd=ROOT).returncode:
        sys.exit("Blood build failed")

    out = ROOT / "renders" / a.film / f"{a.film}-{a.mode}.mp4"
    out.parent.mkdir(parents=True, exist_ok=True)
    render = subprocess.Popen(
        [str(exe), a.film, str(a.first), str(count), str(PASSES[a.mode]), str(int(a.clean))],
        stdout=subprocess.PIPE)
    encode = subprocess.run(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
         "-s", "1920x1080", "-r", "24", "-i", "-", "-an", "-c:v", "libx264",
         "-pix_fmt", "yuv420p", "-crf", "18", str(out)], stdin=render.stdout)
    render.stdout.close()
    if render.wait() or encode.returncode:
        sys.exit("Render failed")
    print(out)

if __name__ == "__main__":
    main()
