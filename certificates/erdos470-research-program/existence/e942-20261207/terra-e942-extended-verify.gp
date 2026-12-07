c=read("terra-e942-extended-primecert.gp.txt");
if(c[1][1]!=79812499744854174470217209551250626224599563141,error("certificate input mismatch"));
if(!primecertisvalid(c),error("certificate invalid"));
print("terminal ECPP certificate valid and matches input");
