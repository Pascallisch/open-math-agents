"""Exact rational bounds for the seven-prime mixed-exponent window and the all-rank mean test."""
from fractions import Fraction as F
from pathlib import Path
import json
def row(W,mult):
    k=7;n=7*271878144;R=W+6
    # Sum(v_i^2) with v_i = x_i + singleton, preliminary |sum(v)|<=37.
    crude_ss=7*(R+1)**2
    crude_abs=crude_ss+7*(R+1)+119
    crude_err=F(14*R**3+14*R**2+28*R+650,n)
    assert crude_abs+crude_err<9*n
    mean_bound=37**2
    ss=F(mean_bound+12*(W+1)**2,7)
    xx=ss+14*(R+1)+7
    err=F(2*R+2,n)*xx+F(28*R+650,n)
    first_bound=ss+37+119+err
    assert first_bound<mult*n
    # At the true mean the integer V=sum(v²)−140−t≥48. Compare the affine error bound there.
    adaptive_at_48=F((2*R+6)*(2*48+308)+678,n)
    assert adaptive_at_48<48 and F(2*(2*R+6),n)<1
    # Check simple conservative log remainder constants uniformly for |x_i| <= R.
    assert F(n,n-R)<2
    assert F(n*(3*n+2*R),2*(n-R)**2)<2
    assert F(2*n*(3*n*n+3*n*R+R*R),3*(n-R)**3)<4
    constant=F(14*n**4,(n-R)**3*(n-R-1))+F(7**4,4)+F(n**4,(n-R)**7)
    assert constant<650
    return dict(width=W,multiple=mult,crude_margin=str(9*n-crude_abs-crude_err),refined_margin=str(mult*n-first_bound),error_at_48=str(adaptive_at_48))
def universal():
    A=271878144;k=7;n=k*A;W=32975
    left=F((W+1)**2,4*A)
    right=F((n-W-1)**3,n*(n+k+W)*(n+k+W+1))
    assert left<right
    assert F(n+k+W+1,n-W-1)<F(1001,1000)
    assert F(55,8)>F(1001,1000)**3
    return dict(width=W,low= str(left),high=str(right),margin=str(right-left))
if __name__=='__main__':
    out=dict(rows=[row(33317,1),row(47117,2)],all_rank=universal())
    Path(__file__).with_name('seven-center-variance.json').write_text(json.dumps(out,separators=(',',':'))+'\n');print(out)
