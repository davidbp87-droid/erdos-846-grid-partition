#!/bin/sh
set -e
cd "$(dirname "$0")"
nice -n 10 python3 code/solve846.py
nice -n 10 python3 code/verify846.py
cc -O2 -o /tmp/alt846 code/alt846.c
nice -n 10 /tmp/alt846 5 2
nice -n 10 /tmp/alt846 6 3
