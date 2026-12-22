#!/usr/bin/env python3
import sys
import re

if len(sys.argv) != 2:
    print("none")
else:
    answer = input("What was the parameter? ")
    matches = re.findall(re.escape(sys.argv[1]), answer)

    if matches:
        print("Good job!")
    else:
        print("Nope, sorry...")
