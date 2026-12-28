"""The raw frame (9b, 20a-20d) and its center view (9b), exported from the capture for display only.

    python raw_frame.py <capture .tiff> <output folder>

No filtering: a display window, a gamma, and a bicubic enlargement of the center view. The capture is
not saturated (one pixel at its maximum); the older window (84, 6064, gamma 0.5) clipped the beads
and lifted the noise.
"""
import sys

import cv2
import numpy as np
from PIL import Image

LO, HI, GAMMA = 200, 10000, .6

def disp(x): return (255*np.clip((x-LO)/(HI-LO), 0, 1)**GAMMA).round().astype('uint8')

if __name__ == '__main__':
    a = cv2.imdecode(np.fromfile(sys.argv[1], 'uint8'), -1).astype(float)
    frame, view = a[886:3806, 1263:4183], a[2146:2546, 2523:2923]
    Image.fromarray(disp(frame.reshape(1460, 2, 1460, 2).mean((1, 3)))).save(sys.argv[2]+'/raw-frame.png', optimize=True)
    Image.fromarray(disp(view)).resize((1200, 1200), 3).save(sys.argv[2]+'/raw-view-center-cell.png', optimize=True)
