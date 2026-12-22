#!/usr/bin/env python3
import sys

parameters=sys.argv[1:]
if len(parameters) !=  1:
    print("none")
else:
    word= parameters[0]
    count=0
    for char in word:
        if char == "z":
                print(char, end="")
                count+=1
if count == 0:
    print("none")

print("\n" , count)



