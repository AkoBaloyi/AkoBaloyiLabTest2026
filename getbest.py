#!/usr/bin/env python3

import sys

def getCols(f):
    ''' Finding the columns that contain the marks and student numbers '''
    headings = f.readline().strip().split(",")
    # fixed: It had i=1 which never changed, now using enumerate so we get the actual index
    for i, head in enumerate(headings):
        if head == "Student Number": num_col = i
        elif head == "Mark": mark_col = i
    return (num_col, mark_col)

def findTop(f, num_col, mark_col):
    ''' finds the top student in the class '''
    best = best_idx = 0
    for line in f:
        data = line.strip().split(",")
        mark = int(data[mark_col])
        if mark > best:
            best = mark
            best_idx = data[num_col]  # fixed: It was missing this line so best_idx was always 0
    return best_idx, best

if __name__ == "__main__":
    f = open(sys.argv[1])
    num_col, mark_col = getCols(f)
    best_idx, best = findTop(f, num_col, mark_col)
    print("The top student was student %s with %d" % (best_idx, best))
