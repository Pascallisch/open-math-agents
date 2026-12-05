read("seeds.gp");
foreach([105,315,945,1155,1365,1785,1995,40005,665813,906465],c, seedrun(c,3,6); for(i=1,#sols,print("   SOL ",sols[i])));
quit
