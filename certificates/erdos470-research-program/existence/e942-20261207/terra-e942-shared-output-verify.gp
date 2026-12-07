c=read("terra-e942-shared-output-primecert.gp.txt");
if(c[1][1]!=85221620652477540735679734830485444081,error("certificate input mismatch"));
if(!primecertisvalid(c),error("certificate invalid"));
print("large factor ECPP certificate valid and matches input");
