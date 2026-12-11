#!/usr/bin/env python3
import sys

last_year = None
max_temp = -sys.maxsize
min_temp = sys.maxsize
sum_temp = 0
count = 0

for line in sys.stdin:
    year, temp_str = line.strip().split("\t")
    temp = int(temp_str)
    if last_year is not None and last_year != year:
        avg_temp = int(round(sum_temp / count))
        print("%s\t%d\t%d\t%03d" % (last_year, max_temp, min_temp, avg_temp))
        last_year = year
        max_temp = temp
        min_temp = temp
        sum_temp = temp
        count = 1
    else:
        last_year = year
        max_temp = max(max_temp, temp)
        min_temp = min(min_temp, temp)
        sum_temp += temp
        count += 1

if last_year is not None:
    avg_temp = int(round(sum_temp / count))
    print("%s\t%d\t%d\t%03d" % (last_year, max_temp, min_temp, avg_temp))
