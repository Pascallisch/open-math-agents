"""Classify the distinct odd fourth primes below 1000 at the initial index bound."""
from pathlib import Path
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from direct import Verifier,isprime

survivors=[]
count=0
for lam in range(5,1000,2):
    if not isprime(lam) or lam in (13,19):continue
    count+=1
    test=Verifier((2,3,13,19,lam),{},1_000_000,1)
    if test.cap>2 and any(True for _ in test.split()):
        survivors.append(lam)
assert count==164 and len(survivors)==23
assert survivors==json.loads(Path(__file__).with_name('small.json').read_text())
print('eligible fourth primes',count,'first-stage survivors',survivors)
