\\ Independent arbitrary-height search. The first pending base with a small enough
\\ exponent is assigned, and all earlier pending bases are raised above the same bound.
sp(p,e)=(p^(e+1)-1)/(p-1);
inc(p)=if(p==3&&A3>0,A3,if(p==5&&A5>0,A5,2));
allow(p,e)={
  my(h,d,r);
  if(!LOCAL,return(1));
  if(mapisdefined(AC,[p,e],&r),return(r));
  h=sp(p,e);r=1;
  for(i=1,#BAD,if(h%BAD[i]==0,r=0;break));
  if(r,while((d=gcd(h,HI))>1,h/=d);while(h%2==0,h/=2);r=gcd(h,XX)==1 && kronecker(KERNEL*HI,h)==1);
  mapput(AC,[p,e],r);r;
};
record(v)={
  my(n=prod(i=1,#v,v[i][1]^v[i][2]),s=prod(i=1,#v,sp(v[i][1],v[i][2])),d=XX*n-KK*s);
  if(d<LO||d>HI,error("bad returned deficiency"));
  listput(HITS,[d,vecsort(v)]);
};
one(c,sc,chosen,p,e)={
  my(d=XX*c-KK*sc,t=d*p-XX*c,maxsum,y=(p^e-1)/(p-1),n);
  if(t==0,error("nonfresh block"));
  if(LO==HI,
    if((HI-d)%t || (n=(HI-d)/t)<=0,return());
    n=1+(p-1)*n;my(g=valuation(n,p));
    if(g>=e && (g-e)%inc(p)==0 && p^g==n,record(concat(chosen,[[p,g]])));return());
  maxsum=if(t>0,(HI-d)\t,(d-LO)\(-t));
  while(y<=maxsum,if(d+t*y>=LO && d+t*y<=HI,record(concat(chosen,[[p,e]])));
    e+=inc(p);y=p^inc(p)*y+(p^inc(p)-1)/(p-1));
};
go(c,sc,chosen,z,r,last)={
  my(n=#z,f,P,u,v,J,cm,sm,d,lb,ub,mid,key,pos,p,e,cut,B,low,hi,others,zz,t,y);
  NODES++;
  if(!n&&!r,if(LO<=XX*c-KK*sc && XX*c-KK*sc<=HI,record(chosen));return());
  if(n==1&&!r,one(c,sc,chosen,z[1][1],z[1][2]);return());
  f=prod(i=1,n,z[i][1]-1);P=prod(i=1,n,z[i][1]);u=KK*sc*P;v=XX*c*f;J=v-u;
  if(!J,error("zero saturated gap"));
  cm=c*prod(i=1,n,z[i][1]^z[i][2]);sm=sc*prod(i=1,n,sp(z[i][1],z[i][2]));d=XX*cm-KK*sm;
  if(d<=0,
    if(HI<0,
      if(!d,error("zero finite prefix"));
      if(r && (last+1)^(2*r)<=LO/d,
        forprime(q=last+1,sqrtnint(LO\d,2*r),if(XX%q && (KK%q || HI\q>(LO-1)\q),
          go(c,sc,chosen,concat(z,[[q,2]]),r-1,q))));
      if(!r && d>=LO,
        p=z[n][1];e=z[n][2];key=e;others=vecextract(z,2^(n-1)-1);
        while((-d)*p^(e-key)<=-LO,
          if(allow(p,e),go(c*p^e,sc*sp(p,e),concat(chosen,[[p,e]]),others,0,last));e+=inc(p))));
    return());
  if(J>0&&r,
    if(HI<0,
      if(last+1<=r,error("invalid signed fresh bound"));
      lb=max(last+1,ceil((KK*sm+LO)/d));ub=(r*v-1)\J,
      lb=max(last+1,XX*cm\d);low=r*v\J; hi=(r*v+HI)\J+1;
      while(hi>low+1,mid=(low+hi)\2;
        if((J*mid-r*v)*mid^(2*r-1)*(cm/c)<HI*f,low=mid,hi=mid));ub=low);
    if(r==1 && !n && d>HI,ub=min(ub,XX*cm\d));
    if(r==1 && n && J*(cm/c)>HI*f,ub=min(ub,(v-1)\J));
    if(ub<lb,return());
    if(r==1&&n&&ub-lb>13,
      \\ Split an individual exponent when an interval for the final base is wide.
      pos=1;key=z[1][1]^(z[1][2]+1);
      for(i=2,n,t=z[i][1]^(z[i][2]+1);if(t<key,pos=i;key=t));
      p=z[pos][1];e=z[pos][2];others=vecextract(z,2^n-1-2^(pos-1));
      if(allow(p,e),go(c*p^e,sc*sp(p,e),concat(chosen,[[p,e]]),others,r,last));
      zz=z;zz[pos]=[p,e+inc(p)];go(c,sc,chosen,zz,r,last);return());
    forprime(q=lb,ub,if(XX%q==0 || (KK%q==0 && HI\q==(LO-1)\q),next);
      if(r==1&&!n,one(c,sc,chosen,q,2);next);
      e=2;while(e<12&&!allow(q,e),e+=2);
      go(c,sc,chosen,concat(z,[[q,e]]),r-1,q));return());
  if(!n,return());
  if(J>0,
    if(r,error("unhandled fresh base"));
    if(HI<0,return());
    p=z[n][1];e=z[n][2];others=vecextract(z,2^(n-1)-1);B=cm/(c*p^e);
    while(J*p^e*B<=HI*f,
      if(allow(p,e),go(c*p^e,sc*sp(p,e),concat(chosen,[[p,e]]),others,0,last));e+=inc(p));return());
  cut=if(HI<0,t=vecmin(vector(n,i,z[i][1]));(n*u-LO*t*(t-1))\(-J),(n*u-1)\(-J));zz=z;
  for(i=1,n,
    p=zz[i][1];e=zz[i][2];others=vecextract(zz,2^n-1-2^(i-1));
    while(p^(e+1)<=cut,
      if(allow(p,e),go(c*p^e,sc*sp(p,e),concat(chosen,[[p,e]]),others,r,last));e+=inc(p));
    zz[i]=[p,e]);
};
solve_case(params)={
  my(r,z=[],last=2);A3=0;A5=0;
  [XX,KK,KERNEL,LO,HI,r,LOCAL]=params[1..7];AC=Map();HITS=List();NODES=0;
  if(#params==8,last=params[8]);
  if(#params==11,z=[[3,params[8]],[5,params[10]]];A3=params[9];A5=params[11];last=5);
  BAD=List();if(LOCAL,forprime(p=3,397,if(HI%p && (XX%p==0||kronecker(KERNEL*HI,p)!=1),listput(BAD,p))));
  go(1,1,[],z,r,last);
  if(#Set(HITS)!=#HITS,error("duplicate factorization"));
  print([params,NODES,vecsort(Vec(HITS))]);
};
for(i=1,#CASES,solve_case(CASES[i]));
