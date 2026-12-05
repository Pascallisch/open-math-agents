verify_control(row)={
  my(F=row[1],out=row[2],twelve=row[3],prim=row[4],V=1,S=1,got=1,choices=[qfbred(Qfb(1,0,14))],P,h,ih);
  for(i=1,#F,my(p=F[i][1],a=F[i][2]);if(!isprime(p)||a%2,error("base"));V*=p^a;S*=sum(j=0,a,p^j));
  if(S<=2*V||(S-2*V-7)%56||gcd(42*V,S)!=1,error("local control"));
  my(minimum=2*V);
  for(i=1,#F,my(p=F[i][1],a=F[i][2],s=sum(j=0,a,p^j));minimum=min(minimum,2*(V/p)-(S/s)*(s-p^a)));
  if((minimum>0)!=prim,error("strict primitivity"));
  my(alllift=1);
  for(i=1,#out,my(p=out[i][1],e=out[i][2]);if(!isprime(p)||kronecker(-56,p)!=1,error("output"));
     got*=p^e;P=qfbprimeform(-56,p);h=qfbpow(P,e);ih=qfbpow(P,-e);
     choices=Set(vector(2*#choices,j,qfbred(qfbcomp(choices[(j+1)\2],if(j%2,h,ih)))));
     if(Mod(-7,p)/Mod(2*V,p)==0||lift((Mod(-7,p)/Mod(2*V,p))^((p-1)/gcd(12,p-1)))!=1,alllift=0));
  if(got!=S||choices!=[Qfb(1,0,14)]||alllift!=twelve,error("class or lift"));
  print("checked square, digits ",#digits(V),", strict ",prim,", primitive signed classes ",choices)
};
decode(row)={
  my(f=row[1],a=row[2],n=prod(i=1,#f,f[i][1]^f[i][2]),s=prod(i=1,#f,sum(j=0,f[i][2],f[i][1]^j)),id=0,total=0);
  for(i=1,#a,if(a[i]<0||i>1&&a[i]==0,error("ordinal"));id+=a[i];my(z=id,d=1);
     for(j=1,#f,my(r=f[j][2]+1);d*=f[j][1]^(z%r);z=z\r);
     if(z||d>=n||n%d,error("proper divisor"));total+=d);
  if(total!=s-2*n,error("excess sum"));print(#a," divisors certified at ",#digits(n)," digits")
};
orientcheck(row)={
  my(f=row[1],w=prod(i=1,#f,f[i][1]^(f[i][2]/2)),s=prod(i=1,#f,sum(j=0,f[i][2],f[i][1]^j)),out=factor(s),C=Qfb(1,0,14),un=[C]);
  for(i=1,matsize(out)[1],my(p=out[i,1],e=out[i,2],r=sqrt(Mod(-14,p)),possible=List(),classes=List());
    forstep(k=-1,1,2,my(z=lift(k*r));my(qf=qfbpow(Qfb(p,2*z,(z^2+14)/p),e));listput(classes,qf);
       if(lift((-k*r/Mod(2*w,p))^((p-1)/gcd(4,p-1)))==1,listput(possible,qf)));
    possible=Set(Vec(possible));if(#possible!=1,error("orientation"));C=qfbred(qfbcomp(C,possible[1]));
    un=Set(vector(2*#un,j,qfbred(qfbcomp(un[(j+1)\2],classes[1+(j%2)])))));
  if(#un!=2||C!=if(row[2],Qfb(2,0,7),Qfb(1,0,14)),error("class"));
  print("oriented sample, N=",w^2,", class ",C)
};
