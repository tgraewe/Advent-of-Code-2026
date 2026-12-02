"""
--- Part One ---
https://www.geeksforgeeks.org/python/python-most_common-function/
https://www.geeksforgeeks.org/python/how-to-read-text-file-into-list-in-python/
https://stackoverflow.com/questions/70979109/multiply-a-list-of-tuples-by-a-constant
"""
import math
from collections import Counter

with open('input', 'r') as file:
    line = [int(line.strip()) for line in file]

counter = Counter(line)

res = counter.most_common(3)
print('\ncontraptions, gizmos, and apparatuses\n=====================================\n', res)

output = math.prod(t[0] for t in res)
print('\noutput:', output)

"""
--- Part Two ---
https://docs.python.org/3/library/collections.html
"""

res = counter.most_common()[-3:]
print('\nthingamabobs, thingamajigs, and screws\n=====================================\n', res)

output = math.prod(t[0] for t in res)
print('\noutput:', output)


