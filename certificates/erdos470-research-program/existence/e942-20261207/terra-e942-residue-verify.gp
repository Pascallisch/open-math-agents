c=read("terra-e942-residue-primecerts.gp.txt");
if(c[1][1][1]!=660412571291861246234149545746483876076091,error("first input mismatch"));
if(c[2][1][1]!=1008452444380068234862487495977403538455347,error("second input mismatch"));
if(!primecertisvalid(c[1]) || !primecertisvalid(c[2]),error("invalid certificate"));
print("both terminal ECPP certificates valid and match inputs");
