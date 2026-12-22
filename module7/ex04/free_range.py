#!/usr/bin/env python3
import sys

parmeter=sys.argv[1:]
if len(parmeter)!=2:
    print("none")
FirstNumber=int(parmeter[0])
SecoundNumber=int(parmeter[1])
if FirstNumber > SecoundNumber:
    print("none")
else:
    list=list(range(FirstNumber,SecoundNumber+1))
    print(list)

