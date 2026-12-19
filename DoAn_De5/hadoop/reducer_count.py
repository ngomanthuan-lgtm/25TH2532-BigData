#!/usr/bin/env python3
import sys
cur, cnt = None, 0
for line in sys.stdin:
    parts = line.strip().split('\t', 1)
    if len(parts) < 2: continue
    node, c = parts[0], int(parts[1])
    if cur == node: cnt += c
    else:
        if cur is not None: print(f"{cur}\t{cnt}")
        cur, cnt = node, c
if cur is not None: print(f"{cur}\t{cnt}")
