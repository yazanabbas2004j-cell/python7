#!/usr/bin/env python3
import sys

parameters=sys.argv[1:]
if len(parameters) == 0:
    print("none")
for param in parameters:
    if param.find("ism",len(param) - 3)!=-1:
        continue
    else:
      print(param+"ism")

      


