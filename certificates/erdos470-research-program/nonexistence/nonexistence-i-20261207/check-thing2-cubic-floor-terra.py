"""Small exact arithmetic check; not a replay of Thing 2's polynomial certificate."""
assert 384*192299**5>385*192199**5
assert 384*269199**7>385*269099**7
assert 384*153849**4>385*153749**4
assert 196608*53604**3*100**5<1155*192199**5
assert 196608*2862252**3*256*100**7<1155*269099**7
assert 196608*3201**3*100**4<1155*153749**4
for a,b in [(53604,53628),(2862252,2862276)]:
 assert a%36 in (0,24) and b%36 in (0,24)
 assert not any(i%36 in (0,24) for i in range(a+1,b))
assert 3204%36==0 and not any(i%36 in (0,24) for i in (3202,3203))
print('PASS: exact AM–GM thresholds and mod-36 floor arithmetic')
