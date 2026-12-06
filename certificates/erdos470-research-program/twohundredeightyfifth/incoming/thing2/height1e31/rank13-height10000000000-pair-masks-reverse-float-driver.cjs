const {boundedPattern}=require('./rank13-pooled-height-pair-masks-reverse-float-window.cjs');
const [a,pattern,l,u,l2,u2]=process.argv.slice(2);
const res=boundedPattern(10n**31n,+a,[...pattern].map(Number),true,BigInt(u),BigInt(l),BigInt(l2),BigInt(u2),3n*10n**30n);
console.log(JSON.stringify({a:+a,p:pattern,l:+l,u:+u,l2:+l2,u2:+u2,...res}));
