"""Make a seamless hero loop from a one-way clip: the wave sways forward and eases back.

Source time follows s = c - A*cos(theta), so playback slows to a stop at both ends of the clip
and reverses smoothly: there is no cut and no crossfade between different moments. In-between
moments are blended from the two nearest source frames, in YUV, so colours stay exactly as encoded.

    python3 tools/hero_loop.py src.yuv WIDTH HEIGHT NFRAMES PERIOD_SECONDS FPS out.mp4 CRF [FIRST_FRAME]

The README explains how to make src.yuv and the poster image.
"""
import math, subprocess, sys
from PIL import Image

src, W, H, n, period, fps, out, crf = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5]), int(sys.argv[6]), sys.argv[7], sys.argv[8]
first = int(sys.argv[9]) if len(sys.argv) > 9 else 0   # skip unsteady frames at the start of the clip
ysz, csz = W * H, (W // 2) * (H // 2)
fsz = ysz + 2 * csz
cache = {}

def frame(i):
    if i not in cache:
        if len(cache) > 6:
            cache.pop(next(iter(cache)))
        with open(src, 'rb') as f:
            f.seek(i * fsz)
            b = f.read(fsz)
        cache[i] = (Image.frombytes('L', (W, H), b[:ysz]),
                    Image.frombytes('L', (W // 2, H // 2), b[ysz:ysz + csz]),
                    Image.frombytes('L', (W // 2, H // 2), b[ysz + csz:]))
    return cache[i]

N = round(period * fps)
A = (n - 1 - first) / 2
c = first + A
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'yuv420p', '-s', f'{W}x{H}',
                        '-r', str(fps), '-i', '-', '-an', '-c:v', 'libx264', '-preset', 'slow', '-crf', crf,
                        '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out],
                       stdin=subprocess.PIPE)
for k in range(N):
    theta = 2 * math.pi * k / N + math.pi / 2      # start mid-clip, moving forward at full speed
    s = c - A * math.cos(theta)
    i = min(int(s), n - 2)
    t = s - i
    a, b = frame(i), frame(i + 1)
    planes = [Image.blend(pa, pb, t) if t > 1e-3 else pa for pa, pb in zip(a, b)]
    enc.stdin.write(b''.join(p.tobytes() for p in planes))
enc.stdin.close()
enc.wait()
print('wrote', out, N, 'frames')
