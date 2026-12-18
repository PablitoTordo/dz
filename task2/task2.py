import sys
from fractions import Fraction

def to_fr(num):
    return Fraction(num)

def read_file (file_name: str, lst: list, lmt: int, least: int):
    with open(file_name, "r", encoding="utf-8") as f:
        k = 0
        for line in f:
            if lmt == 0:
                print("Нужно указать от 1 до 100 точек и ровно один эллипс")
                sys.exit(1)
            pair = line.strip().split()
            for i in pair:
                if abs(Fraction(i)) > 10**38:
                    print("Координаты должны лежать в диапазоне +- 10**38")
                    sys.exit(1)
            lst.append(pair)
            lmt -= 1
            k += 1
    if k < least:
        print("Нужно указать от 1 до 100 точек и ровно один эллипс")
        sys.exit(1)
    return lst

def pt2ell_position(center,radius,point):
    k = (to_fr(center[0]) - to_fr(point[0]))**2 / to_fr(radius[0])**2 + (to_fr(center[1]) - to_fr(point[1]))**2 / to_fr(radius[1])**2
    if k == 1:
        print(0)
    elif k < 1:
        print(1)
    else:
        print(2)

ell = []
pts = []

read_file(sys.argv[1], ell, 2, 2)
read_file(sys.argv[2], pts, 100, 1)

for point in pts:
    pt2ell_position(ell[0],ell[1],point)