import argparse

parser = argparse.ArgumentParser()

parser.add_argument('file', type=str)

args = parser.parse_args()

with open(args.file, 'r', encoding='utf8') as file:
    massive = list(map(int, file.read().split()))

avarage = round(sum(massive) / len(massive))

diff = 0
for m in massive:
    diff += abs(m - avarage)

if diff > 20:
    print('20 ходов недостаточно для приведения всех элементов массива к одному числу')
else:
    print(diff)
