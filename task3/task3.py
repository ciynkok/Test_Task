import argparse
import json

parser = argparse.ArgumentParser()

parser.add_argument('values', type=str)
parser.add_argument('tests', type=str)
parser.add_argument('report', type=str)

args = parser.parse_args()

with open(args.values, 'r', encoding='utf8') as file:
    values = json.load(file)

with open(args.tests, 'r', encoding='utf8') as file:
    tests = json.load(file)

hash_map = {}
for val in values['values']:
    hash_map[val['id']] = val['value']


class Tests:
    def __init__(self, tests, values):
        self.tests = tests
        self.values = values
        self.solve(self.tests['tests'])
        
    def solve(self, tests):
        for test in tests:
            if 'value' in test:
                test['value'] = self.values[test['id']]
            if 'values' in test:
                self.solve(test['values'])
    
    def write_report(self, path):
        with open(path, 'w', encoding='utf8') as file:
            json.dump(self.tests, file)


Tests(tests, hash_map).write_report(args.report)
