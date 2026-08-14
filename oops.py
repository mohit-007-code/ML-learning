import argparse

parser = argparse.ArgumentParser()

parser.add_argument("--a")
parser.add_argument("--b")

args = parser.parse_args()

a = args.a
b = args.b

print(int(a)+ int(b))
