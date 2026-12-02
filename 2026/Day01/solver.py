import os
import collections
from dotenv import load_dotenv

load_dotenv()

path_input = os.getenv("ROOT_PATH") + "/2026/Day01/data/input.txt"
path_test = os.getenv("ROOT_PATH") + "/2026/Day01/data/test.txt"


def read_input(path):
    ids_list = []
    with open(path, "r") as file : 
        line = file.readline()
        while line:
            ids_list.append(int(line))
            line = file.readline()
    return ids_list

# Dummy solution part 1

ids = read_input(path_input)
c = collections.Counter(ids)
res = c.most_common()[0][0]*c.most_common()[1][0]*c.most_common()[2][0]

# Dummy solution part 2

ids = read_input(path_input)
c = collections.Counter(ids)
res = c.most_common()[len(c)-3][0]*c.most_common()[len(c)-2][0]*c.most_common()[len(c)-1][0]
