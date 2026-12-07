R840={31,271,451,691};R13={1,6,8,9,11,12}
res=[r for r in range(10920) if r%840 in R840 and r%13 in R13]
assert len(res)==24
print('modulus=10920 residue_count=',len(res),'residues=',res)
for name,lo,hi in [('trap',691748969624274,4198426323395916923607387600051),('rank14',719366954525680,321882673747560580737016179801)]:
 count=sum((hi-r)//10920-(lo-1-r)//10920 for r in res)
 print(f'{name} exact_residue_slots_before_primality={count}')
