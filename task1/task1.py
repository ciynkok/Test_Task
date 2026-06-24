import argparse

parser = argparse.ArgumentParser()

parser.add_argument('n1', type=int)
parser.add_argument('m1', type=int)
parser.add_argument('n2', type=int)
parser.add_argument('m2', type=int)

args = parser.parse_args()


class Massive:
    def __init__(self, n):
        self.n = n
    
    def get_num(self, index):
        return (index % self.n) + 1


def solve(n, m):
    mass = Massive(n)
    idx_num = 0
    while True:
        num = mass.get_num(idx_num)
        if idx_num != 0 and num == 1:
            break
        print(num, end='')
        idx_num += m - 1


solve(args.n1, args.m1)
solve(args.n2, args.m2)
