// Node 18+; rational constants in the four-block 1155 saturation certificate.
const f=(n,d=1)=>[BigInt(n),BigInt(d)];
const m=([a,b],[c,d])=>[a*c,b*d], a=([x,y],[z,w])=>[x*w+z*y,y*w];
const div=(x,[z,w])=>m(x,[w,z]), pow=([x,y],k)=>[x**BigInt(k),y**BigInt(k)];
const lt=([x,y],[z,w])=>x*w<z*y;
const check=(x,y)=>{if(!lt(x,y))throw Error('bound');return Number(x[0])/Number(x[1]);};
const u=f(201,100), q=f(178,100), qNear=f(137,100), b=f(99,100), d=f(198,100), t=f(8,100), slack=f(1,100), cap=f(6);
const area=(Q,T,e,k)=>a(m(m(m(Q,pow(T,e)),u),div(f(3),pow(b,k+1))),slack);
const sat=(Q,te)=>a(m(m(Q,u),a(div(m(t,f(3)),pow(b,6)),te)),slack);
check(m(f(2),pow(f(1101,1100),4)),u);
check(pow(f(121,100),3),q);check(pow(f(111,100),3),qNear);
check(div(m(f(221,100),q),m(pow(b,15),pow(f(1155),11))),slack);
console.log({
  e1:check(area(q,t,1,5),cap),e2:check(area(q,t,2,7),cap),
  e2_smaller_t:check(a(m(m(q,u),div(f(3,2),pow(b,7))),slack),cap),
  e3_low:check(a(m(m(q,u),div(f(3*64,1155),pow(b,8))),slack),cap),
  e3_middle:check(a(m(m(qNear,u),div(f(9,5),pow(b,8))),slack),cap),
  e3_high:check(sat(qNear,f(5,3)),cap),
  e_ge4:check(sat(q,div(f(1),pow(d,4))),cap),
});
