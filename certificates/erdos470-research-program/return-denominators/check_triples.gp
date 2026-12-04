E=ellinit([1,0,-1,0,0]);
ck(b,s)=if(!b,error(s));
ck(E.disc==-28 && E.j==-15625/28,"model invariants");
r=ellrank(E);t=elltors(E);ck(r[1]==0 && r[2]==0 && t[1]==6,"rank and torsion");
print("rank bounds ",[r[1],r[2]]," torsion ",t[1]," discriminant ",E.disc);
