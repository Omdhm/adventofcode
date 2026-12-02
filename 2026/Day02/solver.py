#Day 2: Fulminating Farmland 

import os
import collections
from dotenv import load_dotenv

load_dotenv()

path_input = os.getenv("ROOT_PATH") + "/2026/Day02/data/input.txt"
path_test = os.getenv("ROOT_PATH") + "/2026/Day02/data/test.txt"


def read_input(path):
    with open(path, "r") as file : 
        line = file.read()
    return line

program = read_input(path_input)
# dummy sol part 1
mapper = {"r":0, "o":1, "y":2, "g":3, "b":4, "v":5 }
start = 0
distance=0
for char in program:
    waypoint = mapper[char]
    diff = waypoint - start
    if diff <= 0:
        walk = diff + 6
    else:
        walk = diff
    distance+=walk
    start = waypoint

print(f"we walked {distance}")