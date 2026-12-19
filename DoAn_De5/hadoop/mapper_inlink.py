#!/usr/bin/env python3
import sys
for line in sys.stdin:
    line = line.strip()
    if not line or line.startswith('#'):
        continue
    parts = line.split()
    if len(parts) >= 2:
        print(f"{parts[1]}\t1")
