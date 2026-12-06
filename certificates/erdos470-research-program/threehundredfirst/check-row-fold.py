"""Literal interval-union checks for optional, distinct prime-power rows."""


def merge(intervals):
    out=[]
    for left,right in sorted(intervals):
        if out and left <= out[-1][1]+1:
            out[-1]=(out[-1][0],max(out[-1][1],right))
        else:
            out.append((left,right))
    return out


def main():
    checked=0
    for p in (3,5,7,11,13,17,19,31):
        for g in range(1,23):
            for slack in (0,1,p-1,p,2*p+7):
                u=(p+1)*g-1+slack
                old=[(g,u)]
                for j in range(1,9):
                    shifts=[0]+[p**j*t for t in range(g,u+1)]
                    trial=merge((a+d,b+d) for a,b in old for d in shifts)
                    assert trial==[(g,u*sum(p**i for i in range(j+1)))]
                    old=trial
                    checked+=1
    print(f'{checked} exact interval unions, including width-equality cases and exponents through eight')


if __name__=='__main__':
    main()
