from grid_language import divisors

def subset(weights,limit):
    mask=(1<<(limit+1))-1;bits=1
    for d in weights:bits=(bits|bits<<d)&mask
    return bits

def grid(h,p,limit):
    weights=[]
    for d in divisors(h):
        w=d
        while w<=limit:weights.append(w);w*=p
    return subset(weights,limit)
