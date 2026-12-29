import time
import cv2
import numpy as np

DOT = 5          
PETALS = 5      
PUPIL = 0.32     
SPIN = 0.14      
GREY = 225       

W, H = 680, 500
COLS, ROWS = W // DOT, H // DOT
EYE_W, EYE_H = 1.08, 0.44
IRIS_R = 0.46
IRIS_SCALE = 0.50


def petal(phi):
    c = np.abs(np.cos(PETALS * phi / 2))
    return 0.14 + 0.74 * np.power(c, 0.75) - 0.17 * np.power(c, 18)


ys, xs = np.mgrid[0:ROWS, 0:COLS].astype(np.float32)
scale = ROWS / 2.0
x = (xs - (COLS - 1) / 2.0) / scale
y = (ys - (ROWS - 1) / 2.0) / scale


arc_r = (EYE_W * EYE_W + EYE_H * EYE_H) / (2.0 * EYE_H)
cy = arc_r - EYE_H
sd = np.maximum(np.hypot(x, y + cy) - arc_r, np.hypot(x, y - cy) - arc_r)
in_eye = sd < 0.0


border = 0.06
halo_d = np.maximum(sd - border, 0.0)
r2 = (x / 1.36) * (x / 1.36) + (y / 0.98) * (y / 0.98)
env = np.clip(1.0 - np.power(r2, 1.8), 0.0, 1.0)
halo = np.where(sd > border, np.exp(-np.power(halo_d / 0.30, 1.35)) * 0.68 * env, 0.0)


dy, dx = np.mgrid[0:DOT, 0:DOT].astype(np.float32) - (DOT - 1) / 2.0
cell_dist = np.hypot(dx, dy)
max_r = DOT * 0.44

mouse = [0.0, 0.0]


def on_mouse(event, mx, my, flags, param):
    if event == cv2.EVENT_MOUSEMOVE:
        mouse[0] = (mx / W - 0.5) * 0.20
        mouse[1] = (my / H - 0.5) * 0.09


cv2.namedWindow("eye")
cv2.setMouseCallback("eye", on_mouse)
t0 = time.perf_counter()

while True:
    t = time.perf_counter() - t0
    lum = halo.copy()

    
    lum[in_eye] = 0.96

    ix = x - mouse[0]
    iy = y - mouse[1]
    dist = np.hypot(ix, iy)
    r = dist / IRIS_SCALE
    phi = np.arctan2(iy, ix) + t * SPIN

    in_iris = in_eye & (dist < IRIS_R)
    lum[in_iris] = 0.0  

    
    in_petal = in_iris & (r >= PUPIL) & (r <= petal(phi))
    c_petal = np.abs(np.cos(PETALS * phi / 2))
    shade = 0.42 + 0.24 * c_petal - 0.12 * (r - PUPIL)
    lum[in_petal] = shade[in_petal]


    glint = in_eye & (np.hypot(ix + 0.14, iy + 0.15) < 0.068)
    lum[glint] = 1.0

   
    lum = np.clip(lum, 0.0, 1.0)
    radius = np.where(lum > 0.02, np.sqrt(lum) * max_r, -1.0)
    alpha = np.clip(
        radius[:, None, :, None] - cell_dist[None, :, None, :] + 0.5, 0.0, 1.0
    )
    frame = (alpha.reshape(ROWS * DOT, COLS * DOT) * GREY).astype(np.uint8)

    cv2.imshow("eye", frame)
    key = cv2.waitKey(16) & 0xFF
    if key in (27, ord("q")) or cv2.getWindowProperty("eye", cv2.WND_PROP_VISIBLE) < 1:
        break

cv2.destroyAllWindows()