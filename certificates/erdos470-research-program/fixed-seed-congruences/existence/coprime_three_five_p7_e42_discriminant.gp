x='x;Q=16*x^4+4*x^3-71*x^2+60*x+72;D=poldisc(Q);if(D!=-2^8*3^4*7^5*2539||!isprime(2539),error("discriminant"));print([D,factor(abs(D)),isprime(2539)]);
