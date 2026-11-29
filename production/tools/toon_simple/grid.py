#!/usr/bin/env python3
"""Gridded enlarged crop for reading landmarks by eye. usage: grid.py IMG x0 y0 x1 y1 SCALE OUT [STEP]"""
import sys, cv2
im = cv2.imread(sys.argv[1]); x0, y0, x1, y1, k = map(int, sys.argv[2:7]); out = sys.argv[7]
st = int(sys.argv[8]) if len(sys.argv) > 8 else 10
c = cv2.resize(im[y0:y1, x0:x1], None, fx=k, fy=k, interpolation=cv2.INTER_NEAREST)
for x in range((x0 // st + 1) * st, x1, st):
    big = x % (st * 5) == 0
    cv2.line(c, ((x - x0) * k, 0), ((x - x0) * k, c.shape[0]), (255, 0, 255) if big else (180, 180, 180), 1)
    if big: cv2.putText(c, str(x), ((x - x0) * k + 2, 12), 0, 0.4, (255, 0, 255), 1)
for y in range((y0 // st + 1) * st, y1, st):
    big = y % (st * 5) == 0
    cv2.line(c, (0, (y - y0) * k), (c.shape[1], (y - y0) * k), (255, 0, 255) if big else (180, 180, 180), 1)
    if big: cv2.putText(c, str(y), (2, (y - y0) * k - 2), 0, 0.4, (255, 0, 255), 1)
cv2.imwrite(out, c)
