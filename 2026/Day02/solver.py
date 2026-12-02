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

program = read_input(path_test)


