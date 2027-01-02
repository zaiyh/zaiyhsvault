"""Deeper shadows on recorded frames, nothing else: only what is darker than .36 goes down, so skin and whites stay exactly as filmed.
shadows.py <frames folder> <out folder>. Chosen over grade_frames.py 2027-01-02: even with neutral settings that one turned the hall floor pink and moved skin 8 to 12 steps in green."""
import sys; from pathlib import Path; from concurrent.futures import ThreadPoolExecutor
import cv2, numpy as np
K, TOP = .085, .36; W = np.array([.114, .587, .299], np.float32)   # cv2 order: blue, green, red
Y = np.linspace(0, 1, 4096, dtype=np.float32); T = np.clip(Y / TOP, 0, 1); GAIN = np.maximum(Y - K * (1 - T) ** 2 * (1 + 2 * T), 0) / np.maximum(Y, 1e-4)   # a table: .1 s a frame
def toe(a): f = a.astype(np.float32); y = cv2.transform(f, W[None]); return cv2.convertScaleAbs(f * GAIN[np.minimum(y * (4095 / 255), 4095).astype(np.uint16)][..., None])
g = np.repeat(np.arange(256, dtype=np.uint8)[None, :, None], 3, 2); d = np.diff(toe(g)[0, :, 0].astype(int)); assert d.min() >= 0 and (toe(g)[0, 92:, 0] == g[0, 92:, 0]).all()   # never turns a lighter tone darker than a darker one
if __name__ == "__main__":
    A, B = Path(sys.argv[1]), Path(sys.argv[2]); B.mkdir(parents=True, exist_ok=True); F = sorted(A.glob("[0-9]*.jpg"))
    def one(p): cv2.imwrite(str(B / p.name), toe(cv2.imread(str(p))), [cv2.IMWRITE_JPEG_QUALITY, 98, cv2.IMWRITE_JPEG_SAMPLING_FACTOR, cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444])
    with ThreadPoolExecutor(3) as ex: list(ex.map(one, F))
    print(len(F), "frames", B)
