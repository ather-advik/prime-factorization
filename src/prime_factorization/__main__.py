import argparse, json
from . import solve
p=argparse.ArgumentParser(description='Factor a positive integer by trial division with multiplicities.')
p.add_argument("payload",help="JSON object of function inputs")
a=p.parse_args()
print(json.dumps(solve(**json.loads(a.payload)),indent=2))
