import argparse

parser = argparse.ArgumentParser()

parser.add_argument('file1', type=str)
parser.add_argument('file2', type=str)

args = parser.parse_args()

with open(args.file1, 'r', encoding='utf8') as file:
    center = list(map(int, file.readline().split()))
    radiuses = list(map(int, file.readline().split()))

with open(args.file2, 'r', encoding='utf8') as file:
    coords = []
    for line in file:
        coords.append(list(map(int, line.split())))

class Elipse:
    def __init__(self, center, radiuses):
        self.a, self.b = radiuses
        c = (self.a**2 - self.b**2)**0.5
        self.f1 = center[0] + c, center[1]
        self.f2 = center[0] - c, center[1]

    def check_state(self, x, y):
        dist_f1 = ((x - self.f1[0])**2 + (y - self.f1[1])**2)**0.5
        dist_f2 = ((x - self.f2[0])**2 + (y - self.f2[1])**2)**0.5
        sum_dist = dist_f1 + dist_f2

        if sum_dist == self.a * 2:
            return 0
        elif sum_dist < self.a * 2:
            return 1
        else:
            return 2

elipse = Elipse(center, radiuses)

for x, y in coords:
    print(elipse.check_state(x, y))

