#!/usr/bin/env python3
import sys
parameters = sys.argv[1:] #list slicing it means start with index 1

if len(parameters) == 0:
    print("none")
else:
    print(f"parameters: {len(parameters)}")

for param in parameters:
            print(f"{param}: {len(param)}")
