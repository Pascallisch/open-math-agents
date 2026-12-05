"""Rational replay of 38 window saturation upgrade, conditional on finite sieve/window lemma."""
from fractions import Fraction as F
from pathlib import Path
import json
D=Path(__file__).resolve().parent;W=D;data=json.loads((W/'windows.json').read_text());table={int(x):int(y) for x,y in (line.split() for line in (W/'denominators.txt').read_text().splitlines())}
def logs(x,n=18):
 z=(x-1)/(x+1);lower=sum((2*z**(2*i+1)/F(2*i+1) for i in range(n)),F(0));return lower,lower+2*z**(2*n+1)/(F(2*n+1)*(1-z*z))
def ceil(x):return -(-x.numerator//x.denominator)
# Upper log-index gain when squares are replaced by arbitrary exponents 2 mod 6.
regular=F(1331,1330)*(F(1,11**3)+F(1,12*11**2));assert regular==F(23,15960)
singleton=F(1,283**2-1);penalty=regular+singleton
small=F(1245937,1000000);budget=logs(2/small)[0];log2upper=logs(F(2))[1];unit=10**15;cumulative=0;out=[]
for j,row in enumerate(data[:38],1):
 X=10**7*2**(j-1);r=row['radius'];G=table[r];assert G==row['denominator_floor'] and r<X and int(row['upper'])==2*X
 raw=F(280*unit*unit,G)*(log2upper/F(3396)+F(1+r*r,X));cumulative+=ceil(raw);assert cumulative==row['cumulative_ceil']
 gap=budget-F(cumulative,unit)-F(1,2*10**7)-penalty
 out.append({'window':j,'start':X,'end':2*X,'radius':r,'denominator_floor':G,'cumulative_ceil':cumulative,'remaining_log_gap_lower_decimal':float(gap)})
firstgap=budget-F(out[0]['cumulative_ceil'],unit)-F(1,2*10**7)-penalty
four=F(7,6)*F(11,10)*F(13,12)*F(17,16);assert four==F(17017,11520)
fourupper=logs(four)[1];margin=firstgap-fourupper-F(1000000,20000000);assert margin>0
last=data[37];X=int(last['upper']);gap=budget-F(last['cumulative_ceil'],unit)-F(1,2*10**7)-penalty;assert gap>0
forced=(gap*X).numerator//(gap*X).denominator+1;assert forced>13000000000000000
print(json.dumps({'conditional_dependencies':['finite regular square-index <1245937/1000000 through 10^7','dyadic window upper bounds and exact denominator table'], 'regular_saturation_penalty':str(regular),'singleton_saturation_penalty':str(singleton),'four_exception_product_upper':str(four),'four_exception_log_upper_decimal':float(fourupper),'first_window_gap_lower_decimal':float(firstgap),'first_window_four_exception_margin_after_million_tail_decimal':float(margin),'last_window_X':X,'last_window_gap_lower_decimal':float(gap),'forced_regular_bases_after_X':forced,'window_replay':out},indent=2))
